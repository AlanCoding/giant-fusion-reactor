"""Independent analytic and numerical checks for the reduced equilibrium model."""
import math
import unittest
import numpy as np
from scipy.constants import k, G, sigma, m_p
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import zeta
from scipy.constants import h
from radial.model import (Equilibrium, Parameters, Microphysics, log_reactivity,
                          adiabatic_properties, KEV, SIGMA_T, A_RAD)
from feasibility import pp_rate


class RadialTests(unittest.TestCase):
    def test_nuclear_quadrature_matches_existing_independent_integral(self):
        for kt in (.5, 1., 1.3, 2.):
            actual = math.exp(log_reactivity(kt*KEV/k))
            self.assertAlmostEqual(actual/pp_rate(kt*KEV)[0], 1., places=8)
        self.assertTrue(math.isfinite(log_reactivity(3000)))
        with self.assertRaises(ValueError): log_reactivity(3*KEV/k)

    def test_rate_interpolation(self):
        micro = Microphysics()
        for t in np.geomspace(5000, 2*KEV/k, 31):
            for reaction in ('pp', 'he3he3'):
                self.assertLess(abs(float(micro.log_rate(t,reaction))-log_reactivity(t,reaction)), 2e-4)

    def test_rosseland_limits_and_frequency_resolution(self):
        n,t=1e10,1e7
        _,_,chi,_ = Microphysics().transport(n,t)
        self.assertAlmostEqual(chi/(n*SIGMA_T), 1., places=8)
        n=1e40  # Mathematical absorption-dominated limit, not a physical plasma.
        _,_,chi,_ = Microphysics().transport(n,t)
        # Exact integral for the adopted monochromatic gff=1 coefficient.
        coefficient=(100*3.7e8*1e-12*(h/k)**3*(4*math.pi**4/15)
                     /(2520*(zeta(6)+zeta(7))))
        self.assertLess(abs(chi/(coefficient*n*n*t**-3.5)-1), 1e-6)
        for n in (1e20,1e28,1e32):
            a=Microphysics(quadrature_nodes=64).transport(n,t)[2]
            b=Microphysics(quadrature_nodes=128).transport(n,t)[2]
            self.assertLess(abs(a/b-1), 2e-4)

    def test_adiabatic_limits(self):
        self.assertAlmostEqual(adiabatic_properties(1)[0], .4)
        self.assertAlmostEqual(adiabatic_properties(1)[1], 5/3)
        self.assertAlmostEqual(adiabatic_properties(0)[0], .25)
        self.assertAlmostEqual(adiabatic_properties(0)[1], 4/3)

    def test_uniform_heating_constant_conductivity_sphere(self):
        class ConstantTransport(Equilibrium):
            conductivity = 1e14
            def local(self,x,y):
                z=super().local(x,y)
                z['q']=self.qc
                z['gradient']=z['flux']/self.conductivity
                return z
        eq=ConstantTransport(Parameters(1e30,1,gravity=False)).solve()
        self.assertEqual(eq.status,'photosphere_match')
        z=eq.profile()
        radius=z['radius'][-1]
        expected_temperature=eq.tc-eq.qc*z['radius']**2/(6*eq.conductivity)
        self.assertLess(np.max(np.abs(z['t']-expected_temperature))/eq.tc,2e-5)
        limit=math.sqrt(6*eq.conductivity*eq.tc/eq.qc)
        expected=brentq(lambda r:sigma*(eq.tc-eq.qc*r*r/(6*eq.conductivity))**4-eq.qc*r/3,0,limit)
        self.assertLess(abs(radius/expected-1),2e-5)
        self.assertLess(abs(z['luminosity'][-1]/(4*math.pi*radius**3*eq.qc/3)-1),2e-7)

    def test_ideal_convective_star_against_lane_emden(self):
        # Independent n=3/2 polytrope: the nearly gas-only, fully convective limit.
        def lane_emden(x,y):
            return [y[1], -2*y[1]/x-max(y[0],0)**1.5]
        def surface(x,y): return y[0]
        surface.terminal=True;surface.direction=-1
        start=1e-6
        sol=solve_ivp(lane_emden,(start,5),[1-start*start/6,-start/3],events=surface,
                      rtol=1e-10,atol=1e-12,max_step=.02)
        xi=sol.t[-1]; massfactor=-xi*xi*sol.y[1,-1]
        self.assertLess(abs(xi/3.653753736-1),1e-8)
        eq=Equilibrium(Parameters(1e32,1,convection='efficient')).solve()
        z=eq.profile()
        length=math.sqrt(2.5*eq.pgc/(4*math.pi*G*eq.rhoc**2))
        self.assertLess(abs(z['radius'][-1]/(length*xi)-1),.005)
        self.assertLess(abs(z['mass'][-1]/(4*math.pi*eq.rhoc*length**3*massfactor)-1),.005)

    def test_energy_mass_and_hydrostatic_integrals(self):
        eq=Equilibrium(Parameters(4.5e31,2,convection='efficient')).solve()
        s=eq.summarize(points=2401)
        self.assertLess(s['independent_luminosity_relative_error'],1e-5)
        self.assertLess(s['independent_mass_relative_error'],1e-5)
        self.assertLess(abs(s['surface_balance_ratio']-1),1e-8)
        z=eq.profile(points=2401)
        head=np.trapezoid(G*z['mass']*z['rho']/z['radius']**2,x=z['radius'])
        self.assertLess(abs(head/(eq.pc-z['pressure'][-1])-1),1e-5)
        self.assertIn('surface_reprocessing_layer_unresolved',s['flags'])
        self.assertFalse(s['passes_implemented_checks'])

    def test_stiff_radiative_edge_and_numerical_refinement(self):
        a=Equilibrium(Parameters(1e32,1)).solve()
        b=Equilibrium(Parameters(1e32,1,rtol=2e-9,max_log_step=.025,start_log_radius=-16)).solve()
        sa,sb=a.summarize(),b.summarize()
        self.assertIsNotNone(a.outer_solution)
        self.assertLess(abs(sa['surface_balance_ratio']-1),1e-8)
        for key in ('radius_m','luminosity_W','mass_kg'):
            self.assertLess(abs(sa[key]/sb[key]-1),5e-5)
        self.assertIn('convectively_unstable',sa['flags'])
        self.assertIn('electron_degeneracy',sa['flags'])

    def test_no_gravity_means_constant_total_pressure(self):
        eq=Equilibrium(Parameters(1e32,1,gravity=False)).solve()
        z=eq.profile()
        self.assertLess(np.max(np.abs(z['pressure']/eq.pc-1)),2e-6)

    def test_helium3_clock_and_energy_counting(self):
        # dn3/dt = rpp - <sv>33 n3^2 => normalized x'=1-x^2.
        time=math.atanh(math.sqrt(.9))
        sol=solve_ivp(lambda t,y:[1-y[0]**2],(0,time),[0],rtol=1e-10,atol=1e-12)
        self.assertAlmostEqual(sol.y[0,-1]**2,.9,places=8)
        eq=Equilibrium(Parameters(1e31,1))
        pp=math.exp(log_reactivity(KEV/k))
        self.assertAlmostEqual(eq.qc/(1e62*pp*26.20e6*1.602176634e-19/4),1.,places=6)
        with self.assertRaises(ValueError): Parameters(1e31,3)
        with self.assertRaises(ValueError): Parameters(1e31,1,gravity=False,convection='efficient')


if __name__=='__main__': unittest.main()
