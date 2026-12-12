# What the Magnetic Picket Fence Can and Cannot Do

[← Study overview](../README.md) · [Publication draft](../publication/blog-draft.md) · [Reproduce the figures](../analysis/fence/README.md)

The useful feature is **local field penetration**: the magnetic cell pitch can
set the depth of the strong-field region even when the plasma sphere is enormous.
The difficult feature is **open loss channels**. A thin magnetic layer and a
long particle-confinement time are different requirements.

## A calculated local geometry

To make the field drawing reproducible, consider an infinite row of straight
conductors parallel to z, at x = j a, y = 0. Their currents alternate +I and −I.
The plasma occupies y < 0. This is a local planar line-cusp model, not a proposed
wiring plan for the whole sphere. Current returns, conductor supports, plasma
currents and the sphere's curvature are omitted.

With ξ = x/a, η = y/a and B₀ = μ₀I/(2a), summing the Biot–Savart fields gives

\[
\frac{B_x}{B_0}=\Im\{\csc[\pi(\xi+i\eta)]\},\qquad
\frac{B_y}{B_0}=\Re\{\csc[\pi(\xi+i\eta)]\},\qquad B_z=0.
\]

Adjacent-wire pitch is a; the full current pattern repeats after 2a. Away from
the wires, the field falls approximately as 2B₀ exp(−π|y|/a), giving a penetration
length a/π. The code checks the closed form against an independent sum over
20,001 wires and checks divergence and curl away from conductors.

![Computed field lines around alternating currents, with an open channel between wires and an exponential field-decay plot.](../publication/figures/09-picket-fence-field.png)

*The wire symbols give current direction. Field lines show direction, not particle
paths; their drawn spacing is not a quantitative measure of magnetic pressure.*

An illustrative a = 1 m and B₀ = 30 T requires **47.7 mega-amperes per ideal
straight wire**. The corresponding magnetic-pressure scale is **358 MPa**.
These are geometry calculations, not conductor specifications. Reducing pitch
reduces I at fixed B₀, but increases the number of conductors and changes the
orbit-to-pitch ratio. Finite conductor radius and force paths also matter.

## Reflection is an orbit problem

The magnetic force q v × B changes velocity direction and does no work. Near a
strong, slowly varying field, a magnetized particle can approximately conserve
its magnetic moment, μ = m v⊥²/(2B), and mirror as B increases. That argument
requires a gyroradius small compared with the field-gradient length and slow
field variation over a gyroperiod. It is unreliable in the nearly field-free
core and near nonadiabatic transitions.

The illustration therefore integrates full three-dimensional Lorentz orbits,
without imposing a guiding-center or magnetic-moment approximation. A symmetric
Boris rotation preserves speed to roundoff for E = 0. Independent tests check
the uniform-field orbit and convergence, as well as the conserved canonical
momentum along the wires in this translationally invariant field.

![Calculated particle paths projected across the fence, including a reflected orbit and escaping channel orbit, beside their displacement along the conductors.](../publication/figures/10-picket-fence-orbits.png)

*The three paths are selected examples. The red path starts exactly on a symmetry
channel, with velocity parallel to B, and escapes without turning. The gold
case uses the same speed and geometry but 20 times weaker magnetic field.*

The orbit parameter is ρ₀/a = m v₀/(|q|B₀a), defined with the launch speed rather
than the changing perpendicular speed. The returning and channel examples use
ρ₀/a = 0.05; the weak-field example uses 1. At 1 keV and 30 T, the characteristic
thermal proton gyroradius is instead about **0.152 mm**, and the electron value
is **3.55 μm**. Thus the plotted orbits are deliberately visible dimensionless
examples, not trajectories assigned to one of the radial reactor candidates.

“Returned to interior” means one encounter ended in reflection. It does not mean
permanent confinement. The exact channel path demonstrates an escape mechanism,
not its measure in a thermal distribution. A thermal loss estimate needs an
ensemble with an explicitly weighted incident distribution, repeated encounters,
collisions, electrostatic fields and self-consistent plasma response.

## Line cusps, point cusps, and the cost of scale

In this local model, the opening extends along z: it is a line channel. Discrete
coils on a sphere can instead create point cusps, mixed topologies, and additional
nulls. Those fields must be computed in three dimensions; revolving this drawing
or relabeling its openings does not establish a point-cusp design.

For bookkeeping only, suppose an effective loss width is w and cell pitch is a.
One long slot per pitch gives an open fraction f ≈ w/a. One circular aperture
of diameter w per cell area a² gives f ≈ πw²/(4a²). Shape factors, multiplicities
and plasma expansion can change these expressions. They are **not competing
physical predictions of w**.

![Geometric open-area fractions for line and point openings, with the number of fixed-pitch cells growing as reactor radius squared.](../publication/figures/11-picket-fence-loss-geometry.png)

At fixed pitch and loss width, the open fraction stays constant as the sphere
grows; the number of cells increases approximately as 4πR²/a². For example,
R = 451,000 km and a = 1 m imply about **2.56 × 10¹⁸ cells**. If the local
escaping particle flux is Γ and the core is uniform, a conditional inventory
estimate is τN = nR/(3fΓ). For the ideal one-sided Maxwellian flux
Γ = n v̄/4, this becomes 4R/(3fv̄). This is a geometrical scaling, not an ambipolar
cusp-confinement law or an estimate for the stratified radial solutions.

The [Sporer analysis](https://doi.org/10.1017/S0022377826101937) treats losses
through an open-field layer and distinguishes the layer width from the parallel
escape time. It discusses ion-orbit-scale widths and possible ambipolar narrowing.
Its D–T examples cannot supply the proton-chain energy balance directly.
For this project, both the loss aperture and escape dynamics remain unknown.

## What the vacuum pictures omit

A high-beta plasma can reshape the vacuum field through diamagnetic currents.
That can sharpen the magnetic boundary but also changes force balance, orbit
access and instability. The [Park et al. electron-confinement experiment](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.5.021024)
does not establish thermal-proton confinement in this proposed geometry.

Electrons and protons do not independently stream through the same passive
holes: charge separation generates ambipolar potentials. Neutral atoms are not
magnetically reflected. Photons likewise require material opacity or engineered
absorption; the magnetic fence does not close the radiative energy budget.

To turn these illustrations into a confinement calculation, specify a finite
three-dimensional coil tile and its return currents, then solve the plasma-modified
field and sheath with a physically weighted particle ensemble. Report wall
interception, parallel escape, energy loss and confinement time separately.
The surface temperature, density and pressure must come from a validated thermal
profile. None of the current radial candidates yet supplies that boundary state.
