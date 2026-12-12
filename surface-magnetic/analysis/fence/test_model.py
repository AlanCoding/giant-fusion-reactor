import unittest
import numpy as np
from model import field, boris_step, orbit


class FenceTests(unittest.TestCase):
    def test_maxwell_equations_and_periodicity(self):
        p=np.array([.23,-.41,0.]);dx=1e-5
        bx=(field(p+[dx,0,0])-field(p-[dx,0,0]))/(2*dx)
        by=(field(p+[0,dx,0])-field(p-[0,dx,0]))/(2*dx)
        self.assertLess(abs(bx[0]+by[1]),2e-8)
        self.assertLess(abs(bx[1]-by[0]),2e-8)
        np.testing.assert_allclose(field(p+[1,0,0]),-field(p),atol=1e-14)
        np.testing.assert_allclose(field(p+[2,0,0]),field(p),atol=1e-14)

    def test_field_against_independent_wire_sum(self):
        p=np.array([.23,-.41,0.]);wires=np.arange(-10000,10001)
        rx=p[0]-wires;ry=p[1];sign=np.where(wires%2==0,1.,-1.)
        direct=np.array([np.sum(-ry*sign/(rx*rx+ry*ry)),np.sum(rx*sign/(rx*rx+ry*ry)),0])/np.pi
        np.testing.assert_allclose(field(p),direct,atol=2e-9)

    def test_uniform_field_orbit_and_convergence(self):
        errors=[]
        for dt in [.02,.01]:
            p=np.zeros(3);v=np.array([1.,0.,0.])
            for _ in range(round(1/dt)):
                p,v=boris_step(p,v,dt,1.,lambda _:np.array([0.,0.,1.]))
            self.assertAlmostEqual(np.dot(v,v),1.,places=13)
            errors.append(np.linalg.norm(v-[np.cos(1),-np.sin(1),0]))
            np.testing.assert_allclose(p,[np.sin(1),np.cos(1)-1,0],atol=4e-5)
        self.assertGreater(errors[0]/errors[1],3.9)

    def test_orbits_energy_canonical_momentum_and_escape(self):
        a=orbit(.12,.05);b=orbit(.5,.05)
        self.assertEqual(a['outcome'],'returned_to_interior')
        self.assertEqual(b['outcome'],'escaped_through_fence')
        self.assertLess(a['maximum_relative_energy_error'],1e-12)
        pos=a['position'];az=-np.log(np.abs(np.tan(np.pi*(pos[:,0]+1j*pos[:,1])/2)))/np.pi
        invariant=a['velocity'][:,2]+az/.05
        self.assertLess(np.ptp(invariant),2e-4)
        fine=orbit(.12,.05,dt=.0005)
        self.assertEqual(fine['outcome'],a['outcome'])
        self.assertLess(np.linalg.norm(fine['position'][-1]-a['position'][-1]),.002)


if __name__=='__main__':unittest.main()
