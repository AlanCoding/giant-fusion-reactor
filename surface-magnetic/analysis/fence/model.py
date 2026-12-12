"""Vacuum periodic picket fence and collisionless test-particle trajectories.

Adjacent infinitely long wires have pitch a and alternating +/- I along z.
Coordinates are divided by a, time by a/v0, and B by B0=mu0 I/(2a).
This is a local line-cusp illustration, NOT a self-consistent high-beta plasma.
"""
import numpy as np


def field(position):
    p = np.asarray(position)
    z = np.pi*(p[..., 0]+1j*p[..., 1])
    s = 1/np.sin(z)
    return np.stack([s.imag, s.real, np.zeros_like(s.real)], axis=-1)


def wire_distance(position):
    p = np.asarray(position)
    return np.hypot(p[..., 0]-np.round(p[..., 0]), p[..., 1])


def boris_step(position, velocity, dt, charge_to_mass, field_function=field):
    """Symmetric drift/rotation/drift; E=0, exact discrete speed conservation."""
    half = position+.5*dt*velocity
    t = .5*dt*charge_to_mass*field_function(half)
    s = 2*t/(1+np.dot(t, t))
    prime = velocity+np.cross(velocity, t)
    new_v = velocity+np.cross(prime, s)
    return half+.5*dt*new_v, new_v


def orbit(x0, rho_over_pitch=.05, velocity=(0., 1., 0.), dt=.001,
          duration=12., wire_radius=.05):
    pos = np.array([x0, -.8, 0.]); vel = np.asarray(velocity, float)
    vel /= np.linalg.norm(vel)
    states = [pos.copy()]; velocities = [vel.copy()]
    outcome = 'still_inside_at_time_limit'
    for _ in range(round(duration/dt)):
        pos, vel = boris_step(pos, vel, dt, 1/rho_over_pitch)
        states.append(pos.copy()); velocities.append(vel.copy())
        if wire_distance(pos) <= wire_radius:
            outcome = 'conductor_impact'; break
        if pos[1] > .3:
            outcome = 'escaped_through_fence'; break
        if pos[1] < -.81 and vel[1] < 0:
            outcome = 'returned_to_interior'; break
    states = np.array(states); velocities = np.array(velocities)
    return dict(x0=x0,rho_over_pitch=rho_over_pitch,outcome=outcome,
                duration=(len(states)-1)*dt,dt=dt,position=states,velocity=velocities,
                maximum_relative_energy_error=float(np.max(np.abs(np.sum(velocities**2,axis=1)-1))))
