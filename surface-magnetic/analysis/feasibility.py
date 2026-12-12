"""Restricted low-temperature screen; SI internally, never a reactor optimizer.

Equations and validity: ../research/feasibility.md. SF III low-energy S-factor,
NRL bremsstrahlung, and a monochromatic free-free opacity diagnostic.
"""
from pathlib import Path
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.constants import k, e, m_p, m_e, c, h, alpha, mu_0, epsilon_0, G, sigma

KEV = 1e3 * e
MEV = 1e6 * e
SIGMA_T = 6.6524587051e-29
A_RAD = 4 * sigma / c
S0 = 4.09e-25 * MEV * 1e-28  # MeV barn -> J m2
EG = 2 * (m_p / 2) * c**2 * (math.pi * alpha)**2
Q_CHAIN = 26.20 * MEV  # rounded deposited pp-I chain energy, neutrinos excluded
ROOT = Path(__file__).resolve().parents[1]


def pp_rate(kT, epsrel=1e-9):
    """Return <sigma v> [m3/s], using a second-order low-energy expansion.

    Restricted to 0.5 <= kT/keV <= 2. Higher temperatures need evaluated data.
    """
    if not 0.5 <= kT / KEV <= 2.0:
        raise ValueError('Screen valid only for kT = 0.5–2 keV')
    def integrand(x):
        energy_mev = x * kT / MEV
        s_ratio = 1 + 10.83 * energy_mev + 0.5 * 313.72 * energy_mev**2
        return s_ratio * math.exp(-x - math.sqrt(EG / (kT * x))) if x > 0 else 0.
    integral = quad(integrand, 0, 200, epsabs=0, epsrel=epsrel)[0]
    tail = quad(integrand, 30 * KEV / kT, 200, epsabs=0, epsrel=epsrel)[0]
    rate = math.sqrt(8 / (math.pi * (m_p / 2))) * S0 / math.sqrt(kT) * integral
    return rate, tail / integral


def free_free_absorption(n, kT, photon_x=1):
    """alpha_nu [m^-1], h nu = photon_x kT; hydrogen, Gaunt factor = 1.

    Published cgs coefficient 3.7e8, density in cm^-3, T in K, nu in Hz.
    """
    temperature = kT / k
    frequency = photon_x * kT / h
    return 100 * 3.7e8 * temperature**-0.5 * (n / 1e6)**2 * frequency**-3 * (-math.expm1(-photon_x))


def state(n, kT):
    rate, tail = pp_rate(kT)
    p = 2 * n * kT
    b = math.sqrt(2 * mu_0 * p)
    rho = n * m_p
    heating = n**2 * rate * Q_CHAIN / 4  # two identical pp initiations per pp-I completion
    brem = 1.69e-38 * n**2 * math.sqrt(kT / e)
    absorption = free_free_absorption(n, kT)
    scatter = n * SIGMA_T
    # Uniform-density gravitational central pressure equals gas pressure.
    r_gravity = math.sqrt(3 * p / (2 * math.pi * G * rho**2))
    debye = math.sqrt(epsilon_0 * kT / (n * e**2))  # electron Debye convention
    coupling = e**2 / (4 * math.pi * epsilon_0 * (3/(4*math.pi*n))**(1/3) * kT)
    degeneracy = n * (h / math.sqrt(2 * math.pi * m_e * kT))**3 / 2
    log_lambda = math.log(debye / max(e**2/(4*math.pi*epsilon_0*kT), h/(2*math.pi*math.sqrt(2*m_p*kT))))
    ion_tau = 2.09e7 * (kT/e)**1.5 / ((n/1e6) * log_lambda)
    return dict(n_m3=n, kT_keV=kT/KEV, pressure_Pa=p, boundary_B_T=b,
                pp_rate_m3_s=rate, rate_fraction_above_30keV=tail,
                ppI_heating_W_m3=heating, thin_brem_W_m3=brem,
                brem_to_heating=brem/heating,
                pp_initiation_time_years=1/(n*rate)/(365.25*86400),
                matter_heating_time_years=3*n*kT/heating/(365.25*86400),
                proton_gyroradius_m=math.sqrt(2*m_p*kT)/(e*b),
                electron_debye_m=debye, ion_coulomb_log=log_lambda,
                ion_collision_path_m=ion_tau*math.sqrt(2*kT/m_p),
                electron_coupling=coupling, electron_degeneracy=degeneracy,
                electron_relativistic_theta=kT/(m_e*c**2),
                scattering_depth_one_R_m=1/scatter,
                absorption_depth_one_R_m=1/absorption,
                effective_depth_one_R_m=1/math.sqrt(3*absorption*(absorption+scatter)),
                gravity_pressure_R_m=r_gravity,
                LTE_radiation_pressure_Pa=A_RAD*(kT/k)**4/3,
                LTE_radiation_to_gas_pressure=A_RAD*(kT/k)**4/(3*p))


def check():
    a, b = state(1e20, KEV), state(1e26, KEV)
    assert math.isclose(b['boundary_B_T']/a['boundary_B_T'], 1e3)
    assert math.isclose(b['brem_to_heating'], a['brem_to_heating'])
    assert math.isclose(a['scattering_depth_one_R_m']/b['scattering_depth_one_R_m'], 1e6)
    assert math.isclose(a['absorption_depth_one_R_m']/b['absorption_depth_one_R_m'], 1e12)
    for kt in [0.5, 1, 1.3, 2]:
        coarse = pp_rate(kt*KEV, 1e-7)[0]
        fine, tail = pp_rate(kt*KEV, 1e-11)
        assert abs(coarse/fine-1) < 1e-7
        assert tail < 0.002
    # Independent leading saddle-point/Gamow approximation at 1 keV.
    kt = KEV
    e0 = (EG*kt**2/4)**(1/3)
    approx = math.sqrt(8/(math.pi*m_p/2)) * S0/kt**1.5 * math.sqrt(4*math.pi*e0*kt/3)*math.exp(-3*e0/kt)
    assert 0.8 < approx/pp_rate(kt)[0] < 1.2
    assert a['electron_coupling'] < .01 and a['electron_degeneracy'] < .01
    assert b['electron_coupling'] < .01 and b['electron_degeneracy'] < .01
    try:
        pp_rate(10*KEV)
    except ValueError:
        pass
    else:
        raise AssertionError('Out-of-range rate was accepted')


if __name__ == '__main__':
    check()
    output = dict(model='low-energy-screen-v1', status='No viable minimum radius established',
                  assumptions='Pure H; equal temperatures; unscreened pp; conditional equilibrium pp-I heating; no reactor transport solution',
                  cases=[state(n, KEV) for n in [1e20, 1e26]],
                  temperature_screen=[state(1e20,float(t)*KEV) for t in np.geomspace(.5,2,25)])
    (ROOT/'analysis/reference-results.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(output['cases'], indent=2))
    print('Checks passed: quadrature, saddle-point comparison, units/scalings, regime guards.')
