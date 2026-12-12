from pathlib import Path
from types import SimpleNamespace
import unittest
import math
import numpy as np
from scipy.constants import k,m_p,G,sigma,c
from microphysics import HydrogenEOS,Opacity,ARAD
from model import atmosphere,NonidealEquilibrium,Parameters,match_surface


class NonidealTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.eos=HydrogenEOS();cls.op=Opacity()

    def test_eos_inverse_and_independent_density_table(self):
        rows=np.loadtxt(Path(__file__).parent/'generated/data/TABLE_H_Trho_v1')
        # Independent published Trho values, well away from invalid table corners.
        for t,r in [(6.,0.),(7.,1.),(5.,0.),(4.,-3.)]:
            row=rows[np.argmin((rows[:,0]-t)**2+(rows[:,2]-r)**2)]
            p=10**row[1]*1e9;rho=10**row[2]*1000;temp=10**row[0]
            got=self.eos.state(temp,p)['rho']
            self.assertLess(abs(got/rho-1),.015)
            self.assertLess(abs(self.eos.pressure(got,temp)/p-1),1e-8)

    def test_ideal_limit_and_nonideal_pressure(self):
        t=1e7;rho=1000.;p=self.eos.pressure(rho,t)
        self.assertLess(abs(p/(2*rho/m_p*k*t)-1),.03)
        dense=self.eos.pressure(1e7,1e7)
        self.assertGreater(dense/(2*1e7/m_p*k*1e7),2.)

    def test_entropy_derivative_radiation_added_once(self):
        t=1e7;pm=1e15;z=self.eos.state(t,pm);step=1e-4
        # Along the predicted total-entropy adiabat, entropy should be stationary.
        dlogpm=(z['pressure']/pm-4*z['pr']/pm*z['nad'])*step
        plus=self.eos.state(t*math.exp(z['nad']*step),pm*math.exp(dlogpm))
        minus=self.eos.state(t*math.exp(-z['nad']*step),pm*math.exp(-dlogpm))
        self.assertLess(abs((plus['entropy']-minus['entropy'])/(2*step*z['entropy'])),.015)
        self.assertAlmostEqual(z['pressure'],pm+ARAD*t**4/3)

    def test_domains_and_opacity_units(self):
        self.assertFalse(self.eos.state(500.,1e20)['eos_valid'])
        self.assertFalse(self.eos.state(1e9,1e10)['eos_valid'])
        self.assertIsNone(self.op.lookup(1e8,1e4))
        self.assertIsNone(self.op.lookup(1.,3000.))
        # Hot, dilute hydrogen approaches Thomson 0.04 m^2/kg.
        kap=self.op.lookup(1e-3,1e6)
        self.assertTrue(.035<kap<.045,kap)
        self.assertIn('X=1.0000',self.op.header)

    def test_gray_atmosphere_analytic_temperature_pressure_depth(self):
        kap=.1;rho=1.;flux=1e8;g=100.;tb=10.
        class EOS:
            def state(self,t,pm):
                return dict(rho=rho,pressure=pm+ARAD*t**4/3,nad=.4,eos_valid=True)
        class EQ:
            eos=EOS();p=SimpleNamespace(gravity=True,conduction=False,convection='radiative')
            def transport(self,r,t):return 16*sigma*t**3/(3*kap*r),0.,kap*r,10.,True
        radius=1e7;temp=(3*flux/(4*sigma)*(tb+2/3))**.25
        base=dict(radius=radius,mass=g*radius**2/G,luminosity=4*math.pi*radius**2*flux,t=temp,pg=1e6)
        a=atmosphere(EQ(),base,tau_base=tb,rtol=2e-9)
        tau=np.array(a['tau']);expected=3*flux/(4*sigma)*(tau+2/3)
        np.testing.assert_allclose(np.array(a['temperature_K'])**4,expected,rtol=2e-7)
        expected_p=1e6+(g/kap-flux/c)*(tau-tb)
        np.testing.assert_allclose(a['material_pressure_Pa'],expected_p,rtol=2e-9)
        self.assertLess(abs(a['residual']),2e-7)
        self.assertAlmostEqual(a['thickness_over_radius'],tb/(kap*rho*radius),places=12)

    def test_surface_rejects_unconverted_convective_heat(self):
        eq=NonidealEquilibrium(Parameters(1e32,1,convection='efficient',conduction=False,rtol=2e-6),self.eos,self.op).solve()
        result=match_surface(eq)
        self.assertTrue(result['matched'])
        self.assertFalse(result['passes_implemented_checks'])
        self.assertIn('nonradiative_flux_at_emitting_surface',result['flags'])
        self.assertGreater(result['atmosphere']['surface_nonradiative_fraction'],.99)
        self.assertLess(abs(result['atmosphere']['residual']),1e-5)

    def test_independent_mass_and_luminosity_integrals(self):
        eq=NonidealEquilibrium(Parameters(1e32,1,convection='efficient',conduction=False,rtol=2e-7),self.eos,self.op).solve()
        z=eq.profile(points=2401);r=z['radius']
        for field,integrand,central in [('mass','rho',eq.rhoc),('luminosity','q',eq.qc)]:
            independent=np.trapezoid(4*np.pi*r*r*z[integrand],r)+4*np.pi*r[0]**3*central/3
            self.assertLess(abs(independent/z[field][-1]-1),2e-4)


if __name__=='__main__':unittest.main()
