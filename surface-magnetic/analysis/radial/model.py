"""Optimistic 1-D hydrostatic/thermal equilibria, with explicit closure diagnostics.

This is an ideal, fully ionized hydrogen + LTE photon-gas model. Continuing a
solution outside those assumptions locates *formal* roots, never qualified
reactors. See ../../research/radial-equilibrium.md for equations and boundaries.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from functools import lru_cache
import math
import numpy as np
from scipy.constants import k, e, h, c, m_p, m_e, epsilon_0, mu_0, G, sigma, alpha
from scipy.integrate import quad, solve_ivp, cumulative_trapezoid
from scipy.interpolate import PchipInterpolator
from numpy.polynomial.legendre import leggauss

KEV = 1000 * e
MEV = 1e6 * e
A_RAD = 4 * sigma / c
SIGMA_T = 6.6524587051e-29
YEAR = 365.25 * 86400
M_SUN = 1.9884e30
Q_PP_EQ = 13.10 * MEV  # per initiating pp, conditional complete pp-I chain
Q_PP_PROMPT = 6.67 * MEV  # pp + immediate D(p,gamma)3He, no 3He burn credit


def log_reactivity(temperature_K: float, reaction: str = 'pp') -> float:
    """Maxwellian S-factor integral; energy normalized to the Gamow peak.

    Low-temperature extension of the existing screen, not a high-T extension.
    Integrand is rescaled to avoid underflow in cold envelopes. SF III inputs.
    """
    if not 999.999999 <= temperature_K <= 2.00001 * KEV / k:
        raise ValueError('Nuclear input restricted to 1000 K <= T <= 2 keV/k')
    if reaction == 'pp':
        reduced_mass, zz, s0 = m_p / 2, 1, 4.09e-25
        coeff = (1., 10.83, 0.5 * 313.72)
    elif reaction == 'he3he3':
        reduced_mass, zz, s0 = 1.5 * m_p, 4, 5.21
        coeff = (1., -4.90 / 5.21, 11.21 / 5.21)
    else:
        raise ValueError(reaction)
    kt = k * temperature_K
    eg = 2 * reduced_mass * c**2 * (math.pi * zz * alpha)**2
    e0 = (eg * kt**2 / 4)**(1/3)
    tau = 3 * e0 / kt
    def integrand(u):
        energy = u * e0
        emev = energy / MEV
        polynomial = coeff[0] + coeff[1] * emev + coeff[2] * emev**2
        return polynomial * math.exp(-energy/kt - math.sqrt(eg/energy) + tau)
    integral = quad(integrand, 0.001, 30., epsabs=1e-12, epsrel=1e-10)[0]
    return math.log(math.sqrt(8 / (math.pi * reduced_mass)) * s0 * MEV * 1e-28
                    * e0 / kt**1.5 * integral) - tau


@lru_cache(maxsize=1)
def rate_tables():
    logt = np.linspace(math.log(1000), math.log(2 * KEV/k), 450)
    return {reaction: PchipInterpolator(logt, [log_reactivity(math.exp(t), reaction)
                                              for t in logt], extrapolate=False)
            for reaction in ('pp', 'he3he3')}


def adiabatic_properties(beta):
    """Ideal monatomic gas + radiation: nabla_ad and Gamma_1."""
    gamma3_minus1 = (4 - 3*beta) / (12 - 10.5*beta)
    gamma1 = beta + (4 - 3*beta) * gamma3_minus1
    return gamma3_minus1 / gamma1, gamma1


def ff_absorption(n, temperature_K, photon_x):
    """SI absorption per length, dimensionless h nu/kT, monochromatic gff=1."""
    t = temperature_K
    return (100 * 3.7e8 * t**-0.5 * (n/1e6)**2 * (k*t/h)**-3
            * np.asarray(photon_x)**-3 * (-np.expm1(-np.asarray(photon_x))))


class Microphysics:
    def __init__(self, opacity_factor=1., quadrature_nodes=64):
        if opacity_factor <= 0:
            raise ValueError('opacity_factor must be positive')
        z, weights = leggauss(quadrature_nodes)
        self.x = (z+1)*30
        self.w = weights*30 * self.x**4 * np.exp(-self.x) / (-np.expm1(-self.x))**2
        self.norm = self.w.sum()
        self.opacity_factor = opacity_factor
        self.rates = rate_tables()

    def log_rate(self, t, reaction='pp'):
        # ODE trial evaluations may briefly step below the terminal temperature.
        return self.rates[reaction](np.log(np.clip(t, 1000., 2*KEV/k)))

    def transport(self, n, t):
        absorption = ff_absorption(n, t, self.x)
        # Rosseland mean of the *sum* of monochromatic extinction coefficients.
        extinction = self.opacity_factor * (n*SIGMA_T + absorption)
        rosseland = self.norm / np.dot(self.w, 1/extinction)
        krad = 16*sigma*t**3 / (3*rosseland)
        debye = math.sqrt(epsilon_0*k*t/(n*e**2))
        bmin = max(e**2/(4*math.pi*epsilon_0*k*t), h/(2*math.pi*math.sqrt(2*m_e*k*t)))
        log_lambda = math.log(debye/bmin)
        # Floor only permits formal continuation; low ln Lambda is flagged.
        kcond = 1.84e-10*t**2.5 / max(log_lambda, 2.)
        return krad, kcond, rosseland, log_lambda


@dataclass(frozen=True)
class Parameters:
    central_n_m3: float
    central_kT_keV: float
    gravity: bool = True
    convection: str = 'radiative'  # 'efficient' is an optimistic adiabatic limit
    conduction: bool = True
    heating: str = 'equilibrium_ppI'  # or 'prompt_to_he3'
    opacity_factor: float = 1.
    max_radius_m: float = 1e17
    minimum_temperature_K: float = 3000.
    rtol: float = 2e-7
    max_log_step: float = 0.06
    start_log_radius: float = -14.

    def __post_init__(self):
        if self.central_n_m3 <= 0 or not .5 <= self.central_kT_keV <= 2:
            raise ValueError('Require n > 0 and central kT in [0.5, 2] keV')
        if self.convection not in ('radiative', 'efficient'):
            raise ValueError('Unknown convection closure')
        if self.heating not in ('equilibrium_ppI', 'prompt_to_he3'):
            raise ValueError('Unknown heating closure')
        if self.convection == 'efficient' and not self.gravity:
            raise ValueError('Adiabatic convection closure requires gravity')
        if self.minimum_temperature_K < 1000 or self.opacity_factor <= 0:
            raise ValueError('Invalid temperature floor or opacity factor')


class Equilibrium:
    def __init__(self, p: Parameters):
        self.p = p
        self.micro = Microphysics(p.opacity_factor)
        self.tc = p.central_kT_keV*KEV/k
        self.pgc = 2*p.central_n_m3*k*self.tc
        self.pc = self.pgc + A_RAD*self.tc**4/3
        self.rhoc = p.central_n_m3*m_p
        self.credit = Q_PP_EQ if p.heating == 'equilibrium_ppI' else Q_PP_PROMPT
        self.qc = .5*p.central_n_m3**2*math.exp(float(self.micro.log_rate(self.tc)))*self.credit
        kr, kc, _, _ = self.micro.transport(p.central_n_m3, self.tc)
        thermal_length = math.sqrt((kr + (kc if p.conduction else 0))*self.tc/self.qc)
        gravity_length = math.sqrt(self.pc/(4*math.pi*G*self.rhoc**2))
        self.scale = min(thermal_length, gravity_length) if p.gravity else thermal_length
        self.solution = None
        self.outer_solution = None
        self.status = 'not_run'

    def local(self, x, y):
        # Logs preserve positivity. Clamps protect trial stages, not accepted states.
        t = self.tc*math.exp(float(np.clip(y[0], -40, 30)))
        pg = self.pgc*math.exp(float(np.clip(y[1], -100, 100)))
        n = pg/(2*k*t)
        rho = n*m_p
        radius = self.scale*math.exp(x)
        pressure = pg + A_RAD*t**4/3
        q = .5*n*n*math.exp(float(self.micro.log_rate(t)))*self.credit
        flux = self.qc*radius*max(y[3], 0.)
        krad, kcond, extinction, log_lambda = self.micro.transport(n, t)
        if not self.p.conduction:
            kcond = 0.
        fsat = .3*n*k*t*math.sqrt(2*k*t/m_e)
        gradient = flux/(krad+kcond)
        saturated = kcond*gradient > fsat
        if saturated:
            gradient = (flux-fsat)/krad
        dpressure_dlogr = -4*math.pi*G*rho*self.rhoc*radius**2*y[2] if self.p.gravity else 0.
        nad, gamma1 = adiabatic_properties(pg/pressure)
        ad_gradient = -nad*t/pressure*dpressure_dlogr/radius
        unstable = self.p.gravity and gradient > ad_gradient*(1+1e-6)
        if self.p.convection == 'efficient':
            gradient = min(gradient, ad_gradient)
        fcond = min(kcond*gradient, fsat)
        frad = krad*gradient
        fconv = max(flux-frad-fcond, 0.) if self.p.convection == 'efficient' else 0.
        return dict(t=t, pg=pg, n=n, rho=rho, radius=radius, pressure=pressure,
                    q=q, flux=flux, gradient=gradient, dp=dpressure_dlogr,
                    frad=frad, fcond=fcond, fconv=fconv, extinction=extinction,
                    coulomb_log=log_lambda, unstable=unstable, saturated=saturated,
                    sound_speed=math.sqrt(gamma1*pressure/rho))

    def rhs(self, x, y):
        z = self.local(x, y)
        dt = -z['radius']*z['gradient']
        dpg = z['dp'] - 4*A_RAD*z['t']**3/3*dt
        return [dt/z['t'], dpg/z['pg'], z['rho']/self.rhoc-3*y[2],
                z['q']/self.qc-3*y[3]]

    def solve(self):
        def photosphere(x, y):
            f = max(self.qc*self.scale*math.exp(x)*y[3], 1e-300)
            return math.log(f/(sigma*self.tc**4))-4*y[0]
        def cold(x, y):
            return y[0]-math.log(self.p.minimum_temperature_K/self.tc)
        def dilute(x, y):
            return y[1]+40
        def steep(x, y):
            return -self.rhs(x, y)[0]-100.
        for ev in (photosphere, cold, dilute, steep):
            ev.terminal = True
        photosphere.direction, cold.direction, dilute.direction, steep.direction = 1, -1, -1, 1
        end = math.log(self.p.max_radius_m/self.scale)
        if end <= self.p.start_log_radius:
            raise ValueError('Maximum radius is below the central start radius')
        self.solution = solve_ivp(self.rhs, (self.p.start_log_radius, end),
                                  [0., 0., 1/3, 1/3], events=[photosphere, cold, dilute, steep],
                                  rtol=self.p.rtol, atol=self.p.rtol*1e-3,
                                  max_step=self.p.max_log_step, dense_output=True)
        self.status = 'radius_cap' if self.solution.success else 'integration_failed'
        for label, events in zip(('photosphere_match', 'temperature_floor', 'gas_pressure_floor'),
                                 self.solution.t_events[:3]):
            if len(events):
                self.status = label
        if len(self.solution.t_events[3]):
            # A thin cold edge can be smaller than floating-point resolution in r.
            # Change independent coordinate to u = -ln(T/Tc); r is now a variable.
            # This resolves the thermal boundary residual without claiming to resolve
            # an absolute sub-ulp radial shell thickness.
            start = self.solution.y[:, -1]
            u0 = -start[0]
            def outer_rhs(u, v):
                f = self.rhs(v[0], np.r_[-u, v[1:]])
                dxdu = -1/f[0]
                return [dxdu, f[1]*dxdu, f[2]*dxdu, f[3]*dxdu]
            def outer_photo(u, v):
                return photosphere(v[0], np.r_[-u, v[1:]])
            def outer_dilute(u, v):
                return v[1]+40
            def outer_cap(u, v):
                return end-v[0]
            for ev in (outer_photo, outer_dilute, outer_cap):
                ev.terminal = True
            outer_photo.direction = 1
            outer_dilute.direction = outer_cap.direction = -1
            self.outer_solution = solve_ivp(
                outer_rhs, (u0, math.log(self.tc/self.p.minimum_temperature_K)),
                np.r_[self.solution.t[-1], start[1:]],
                events=[outer_photo, outer_dilute, outer_cap],
                rtol=self.p.rtol, atol=self.p.rtol*1e-3,
                max_step=self.p.max_log_step, dense_output=True)
            self.status = 'temperature_floor' if self.outer_solution.success else 'integration_failed'
            for label, events in zip(('photosphere_match', 'gas_pressure_floor', 'radius_cap'),
                                     self.outer_solution.t_events):
                if len(events): self.status = label
        return self

    def profile(self, points=1201):
        if self.solution is None:
            raise RuntimeError('Run solve first')
        end = self.solution.t[-1]
        linear_r = np.linspace(math.exp(self.p.start_log_radius), math.exp(end), points)
        xs = np.unique(np.r_[np.log(linear_r), self.solution.t])
        ys = self.solution.sol(xs)
        if self.outer_solution is not None:
            us = np.unique(np.r_[np.linspace(self.outer_solution.t[0], self.outer_solution.t[-1], points//2),
                                  self.outer_solution.t])[1:]
            vs = self.outer_solution.sol(us)
            xs = np.r_[xs, vs[0]]
            ys = np.c_[ys, np.vstack([-us, vs[1:]])]
        loc = [self.local(float(x), y) for x, y in zip(xs, ys.T)]
        out = {key: np.array([z[key] for z in loc]) for key in loc[0]}
        out['mass'] = 4*math.pi*self.rhoc*out['radius']**3*ys[2]
        out['luminosity'] = 4*math.pi*self.qc*out['radius']**3*ys[3]
        return out

    def summarize(self, points=1201):
        z = self.profile(points)
        r, t, n = z['radius'], z['t'], z['n']
        radius, luminosity, mass = float(r[-1]), float(z['luminosity'][-1]), float(z['mass'][-1])
        volume_weight = 4*math.pi*r*r
        # Independent integral check, including the tiny regular central ball.
        integrated_l = np.trapezoid(volume_weight*z['q'], x=r)+4*math.pi*r[0]**3*self.qc/3
        integrated_m = np.trapezoid(volume_weight*z['rho'], x=r)+4*math.pi*r[0]**3*self.rhoc/3
        umatter = np.trapezoid(volume_weight*3*n*k*t, x=r)
        urad = np.trapezoid(volume_weight*A_RAD*t**4, x=r)
        degeneracy = n*(h/np.sqrt(2*math.pi*m_e*k*t))**3/2
        coupling = e**2/(4*math.pi*epsilon_0*(3/(4*math.pi*n))**(1/3)*k*t)
        radiation_inertia = A_RAD*t**4/(z['rho']*c*c)
        compactness = 2*G*z['mass']/(r*c*c)
        # Atomic Saha estimate is only a warning, especially in dense/strongly coupled gas.
        saha_per_n = (2*math.pi*m_e*k*t/h**2)**1.5*np.exp(-13.5984*e/(k*t))/n
        ionization = 2/(1+np.sqrt(1+4/np.maximum(saha_per_n, 1e-300)))
        burn = z['luminosity'] <= .9*luminosity
        burn[0] = True
        # Local-peak effective optical depth; not a multigroup transport calculation.
        aabs = ff_absorption(n, t, 3.)*self.p.opacity_factor
        aeff = np.sqrt(3*aabs*(aabs+self.p.opacity_factor*n*SIGMA_T))
        taueff = -cumulative_trapezoid(aeff[::-1], r[::-1], initial=0)[::-1]
        tau = -cumulative_trapezoid(z['extinction'][::-1], r[::-1], initial=0)[::-1]
        entropy_drop_unstable = np.asarray(z['unstable'], bool)
        conv_mach_proxy = z['fconv']/(z['rho']*z['sound_speed']**3)
        actual_gradient_optical_depth = z['extinction']*t/np.maximum(z['gradient'], 1e-300)
        gravitational_head = np.trapezoid(G*z['mass']*z['rho']/r**2, x=r)
        # 3He build-up with fixed n,T: n3 = n3eq tanh(t sqrt(rpp <sv>33)).
        lpp = self.micro.log_rate(t)
        l33 = self.micro.log_rate(t, 'he3he3')
        he3_fraction = np.exp(np.clip(.5*(lpp-l33-math.log(2)), -700, 700))
        log_growth_seconds = -.5*(np.log(.5*n*n)+lpp+l33)
        buildup90_years = np.arctanh(math.sqrt(.9))*np.exp(np.clip(log_growth_seconds,-700,700))/YEAR
        flags = []
        if self.status != 'photosphere_match': flags.append('no_free_radiation_boundary_match')
        if float(degeneracy.max()) > .1: flags.append('electron_degeneracy')
        if float(coupling.max()) > .1: flags.append('nonweak_coupling')
        if float(ionization.min()) < .99: flags.append('ionization_or_dense_matter_EOS')
        if float(radiation_inertia.max()) > .01: flags.append('radiation_inertia_not_Newtonian')
        if float(compactness.max()) > .01: flags.append('relativistic_gravity')
        if float(taueff[burn].min()) < 10: flags.append('burn_region_LTE_unverified')
        if float(actual_gradient_optical_depth[burn].min()) < 10: flags.append('burn_region_diffusion_invalid')
        if self.p.conduction and float(z['coulomb_log'].min()) < 3: flags.append('classical_conduction_invalid')
        if self.p.convection == 'radiative' and entropy_drop_unstable.any(): flags.append('convectively_unstable')
        if float(conv_mach_proxy.max()) > .1: flags.append('efficient_convection_capacity_unverified')
        if not self.p.gravity and gravitational_head/self.pc > .1: flags.append('omitted_gravity_is_important')
        if float(he3_fraction[burn].max()) > .01: flags.append('equilibrium_He3_not_trace')
        surface_ratio = luminosity/(4*math.pi*radius**2*sigma*t[-1]**4)
        lerr = abs(float(integrated_l/luminosity-1))
        merr = abs(float(integrated_m/mass-1))
        if max(lerr,merr) > .003: flags.append('profile_quadrature_needs_refinement')
        if self.status == 'photosphere_match' and abs(surface_ratio-1) > 1e-5: flags.append('surface_residual')
        if self.status == 'photosphere_match' and (z['fcond'][-1]+z['fconv'][-1])/max(z['flux'][-1],1e-300) > .1:
            flags.append('surface_reprocessing_layer_unresolved')
        material_ok = (degeneracy<=.1)&(coupling<=.1)&(radiation_inertia<=.01)
        first_bad = np.flatnonzero(~material_ok)
        valid_edge = max(int(first_bad[0])-1,0) if len(first_bad) else len(r)-1
        return dict(parameters=asdict(self.p), status=self.status, passes_implemented_checks=not flags,
                    flags=flags, radius_m=radius, luminosity_W=luminosity, mass_kg=mass,
                    surface_temperature_K=float(t[-1]), surface_n_m3=float(n[-1]),
                    surface_flux_W_m2=luminosity/(4*math.pi*radius**2),
                    surface_gas_pressure_Pa=float(z['pg'][-1]),
                    boundary_gas_field_T=math.sqrt(2*mu_0*z['pg'][-1]),
                    boundary_total_pressure_field_proxy_T=math.sqrt(2*mu_0*z['pressure'][-1]),
                    central_pressure_Pa=self.pc, gravity_pressure_fraction=float(gravitational_head/self.pc),
                    central_radiation_pressure_fraction=A_RAD*self.tc**4/(3*self.pc),
                    maximum_electron_degeneracy=float(degeneracy.max()),
                    central_electron_degeneracy=float(degeneracy[0]),
                    burn90_maximum_degeneracy=float(degeneracy[burn].max()),
                    maximum_coupling=float(coupling.max()), minimum_Saha_ionization=float(ionization.min()),
                    burn90_minimum_Saha_ionization=float(ionization[burn].min()),
                    maximum_radiation_inertia_ratio=float(radiation_inertia.max()),
                    maximum_compactness=float(compactness.max()),
                    core_effective_depth=float(taueff[0]), burn90_minimum_effective_depth=float(taueff[burn].min()),
                    core_Rosseland_depth=float(tau[0]),
                    maximum_convection_capacity_ratio=float(conv_mach_proxy.max()),
                    maximum_convection_flux_fraction=float(np.max(z['fconv']/np.maximum(z['flux'],1e-300))),
                    any_convective_instability=bool(entropy_drop_unstable.any()),
                    surface_conductive_flux_fraction=float(z['fcond'][-1]/max(z['flux'][-1],1e-300)),
                    matter_energy_J=float(umatter), radiation_energy_J=float(urad),
                    energy_replacement_years=float((umatter+urad)/luminosity/YEAR),
                    central_He3_equilibrium_fraction=float(he3_fraction[0]),
                    central_He3_buildup90_years=float(buildup90_years[0]),
                    burn90_maximum_He3_buildup90_years=float(buildup90_years[burn].max()),
                    first_classical_limit_radius_fraction=float(r[valid_edge]/radius),
                    luminosity_fraction_inside_classical_limits=float(z['luminosity'][valid_edge]/luminosity) if valid_edge else 0.,
                    surface_balance_ratio=float(surface_ratio), independent_luminosity_relative_error=lerr,
                    independent_mass_relative_error=merr,
                    solver_message=self.solution.message)
