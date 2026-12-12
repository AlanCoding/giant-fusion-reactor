# Could a Magnetic Picket Fence Sustain an Artificial Hydrogen Star?

*Unpublished draft for the [Giant Fusion series](https://medium.com/@alanse/list/giant-fusion-b3102b191f7f) · Updated 11 December 2026*

This series is about civilian fusion power plants built in microgravity, where
we can consider machines far larger than anything we would build on Earth.
The goal is electricity, not propulsion, and a terawatt or more is acceptable.

I began by asking several AIs how such a plant might work. I compared their
answers and refined them, mostly toward a long-tube magnetic reactor. That
[first design study](https://alanse.medium.com/design-of-1-twe-fusion-power-plant-1ed9cea853d8)
was never finished. Large size appeared to resolve much of the confinement
problem, but did not establish an advantage over other energy sources.

Next I asked a different question: could we burn ordinary hydrogen as the main
fuel? I ruled out the long tube and similar designs at the outset. That was my
decision. The obstacle was optically thin radiative cooling: hard radiation,
including bremsstrahlung X-rays, escapes the plasma and prevents self-sustaining
ignition in the proton-burning conditions I was considering.

I instead explored [fusion-driven implosions](https://alanse.medium.com/is-power-from-pure-proton-fusion-possible-1986bc28c013),
with reaction products recovered and reprocessed between stages. This became
the Roman design: a controlled carbon–nitrogen–oxygen fuel cycle intended to
produce a net surplus of neutrons for making deuterium from ordinary hydrogen.
Its prospects are very dim. The fuel ball may need a radius above 500 km, and
I cannot demonstrate that even that would work. The
[implosion follow-up](https://alanse.medium.com/my-disposition-on-implosion-hydrogen-fusion-bb4991df74a8)
describes why the compression calculations did not establish a working reactor.

This is the third attempt: magnetic picket-fence confinement. The idea already
exists in the fusion literature; it is not mine. Many small magnetic elements
surround a large plasma, leaving most of its interior nearly free of magnetic
field. I want to find out whether this can provide a better route to both a
giant power plant and ordinary-hydrogen fuel.

The hope is to confine particles at the boundary while making the interior
large and dense enough to retain and reabsorb radiation. Magnets do not stop
photons. The calculations here begin with the direct proton–proton chain in
pure hydrogen, rather than the staged CNO fuel cycle. They have not yet
established a physically credible working size.

![A conceptual hydrogen sphere with a nearly field-free core, magnetic cells around its surface, and labels for leakage, photons, and external support.](figures/01-magnetic-boundary.png)

*The proposed separation of scales: the plasma radius can be enormous while
individual magnetic cells remain much smaller. This is a schematic, not a
calculated magnetic topology or temperature profile.*

## How increasing the size could help

A sphere's volume grows as the cube of its radius, while its surface grows as
the square. More specifically, its volume divided by surface area is R/3.
That matters if fusion produces energy throughout the volume while particles
and heat escape mainly through the surface.

If the magnetic layer has a thickness δ, its volume is approximately 4πR²δ.
Holding δ and the boundary field fixed would make the stored magnetic energy
grow with surface area. That is an attractive departure from a design in which
a strong field fills the entire burning volume.

There is a compact way to express the hope. Call the net heating per cubic
meter g, and the boundary loss per square meter q. In a deliberately simplified
uniform sphere,

\[
P_{net}=\frac{4\pi R^3}{3}g-4\pi R^2q.
\]

If g is positive, the volume term eventually wins, with a crossing at R = 3q/g.
If g is negative, adding more volume adds more deficit. Before treating that
crossing as a size estimate, we must establish which losses really occur only
at the boundary and how the plasma changes as the sphere grows.

## The magnetic idea has a history

Nearly field-free plasma interiors have long interested fusion researchers.
In 1960, James Tuck described avoiding bulk synchrotron radiation by keeping
the strong magnetic field near the surface. He also identified cusp leakage as
a serious problem. [Tuck, *A New Plasma Confinement Geometry*](https://www.nature.com/articles/187863a0)

Spherical multipole traps and the KAKTUS–SURMAC program explored related
arrangements. A NASA review describes a nearly field-free volume surrounded by
magnetic dipoles, while emphasizing unresolved losses through the cusps.
[NASA, *Alternative Approaches to Plasma Confinement*](https://ntrs.nasa.gov/api/citations/19770027056/downloads/19770027056.pdf)

The new part of this investigation is the combination of that geometry with
direct proton burning and extreme scale. It is not a claim to have invented
surface magnetic confinement, or a claim that this particular combination
has no prior art.

A 2026 review by Brendan Sporer is an especially useful challenge. It finds
severe loss constraints in highly diamagnetic open-field systems and examines
spherical multipoles. Making the plasma large does not, by itself, demonstrate
that the necessary ion confinement exists. [Sporer, *A comparison of cusp and mirror topologies*](https://doi.org/10.1017/S0022377826101937)

## Looking closely at the picket fence

A useful local model is a row of parallel conductors carrying alternating
currents. Its field decays into the plasma over a distance set by the conductor
spacing. For adjacent-wire pitch a, the far field decreases approximately as
exp(−πd/a), so the penetration length is about a/π. That gives a concrete basis
for a thin magnetic skin around a much larger object.

![Calculated alternating-current field lines, an open channel between conductors, and the exponential decay into the plasma.](figures/09-picket-fence-field.png)

*The field is calculated from the currents. The drawing represents a local
line-cusp geometry; it does not include the plasma's own currents or a complete
spherical coil arrangement.*

The same picture exposes the problem. There are paths through the fence along
which a charged particle can escape. Magnetic force turns a particle's velocity
but does not remove its energy. Reflection depends on the actual orbit, including
how abruptly the field changes. A nearly field-free interior is precisely where
we should be cautious about assuming that every particle follows a field line
or obeys the usual magnetic-mirror approximation.

I integrated three-dimensional test-particle paths in that field. One particle
turns back toward the interior. Another starts on an exact symmetry channel,
travels parallel to the field and escapes. A third, with the same launch speed
but a field twenty times weaker, crosses the fence on a larger orbit.

![Calculated reflected and escaping particle orbits across the fence, with their displacement along the conductors shown separately.](figures/10-picket-fence-orbits.png)

*These selected paths explain mechanisms. They do not measure a thermal loss
fraction or prove that a reflected particle remains confined indefinitely.*

Point cusps might reduce exposed area relative to long line cusps, but that
requires a different three-dimensional field. If a hypothetical opening width
is w and pitch is a, one line opening per pitch gives an area fraction of order
w/a; one round opening per cell gives a fraction of order (w/a)². The unknown
is the physically effective width and how the plasma feeds those openings.
It cannot be chosen solely to make the reactor balance work.

At fixed pitch, enlarging the sphere adds cells in proportion to surface area.
The open fraction does not automatically decrease. A 451,000 km-radius sphere
with one cell per square meter would contain roughly 2.56 × 10¹⁸ cells. Even
locally, a field scale of 30 T with one-meter-spaced ideal straight conductors
corresponds to 47.7 mega-amperes per conductor and a magnetic-pressure scale of
358 MPa. These are scale checks, not a magnet design.

The plasma will reshape the vacuum field. Collisions, charge-separation electric
fields, neutral particles and conductor interception all affect confinement.
Photons still need opacity or material absorption; the fence does not reflect
them magnetically. The [fence technical note](../research/picket-fence.md) gives
the equations, dimensional examples, tests and limits behind these illustrations.

## Why proton–proton fusion is slow

The opening reaction of the proton–proton chain converts one of two protons
into a neutron, producing deuterium, a positron, and a neutrino. That weak
interaction is the bottleneck. Increasing the amount of hydrogen does not
remove it.

The distinction between an initiating reaction and a completed chain matters.
For the pp-I branch, two initiating pp reactions are needed per completed
helium nucleus. A fresh hydrogen plasma also has to build up intermediate
nuclei before equilibrium chain accounting becomes appropriate.

For a first screen I used a low-energy nuclear expansion based on
[Solar Fusion III](https://arxiv.org/html/2405.06470v3), restricted to temperatures
from 0.5 to 2 keV. At 1 keV—about 11.6 million kelvin—and a proton density of
10²⁰ per cubic meter, the resulting conditional pp-I heating is approximately
4.9 × 10⁻²² watts per cubic meter. That already assumes the downstream reactions
complete and their non-neutrino energy stays in the plasma.

At the same conditions, the standard optically thin bremsstrahlung estimate is
about 5,300 watts per cubic meter. Bremsstrahlung is radiation produced as
electrons accelerate in the electric fields of ions. The numerical comparison
is devastating: approximately 10²⁵ times as much radiation as conditional fusion
heating. [NRL Plasma Formulary, radiation formulas](https://homepage.physics.uiowa.edu/~ghowes/teach/phys4731/resources/NRL_Plasma_Formulary_2023.pdf)

![A plot of the bremsstrahlung-to-heating ratio from 0.5 to 2 keV, accompanied by the heating and radiation values at 1 keV.](figures/02-radiation-gate.png)

*The optically thin plasma fails throughout this restricted temperature range.
Both rates scale as density squared, so density alone cannot improve their ratio.*

This is a rejection of the screened optically thin regime. It is not a
calculation covering every possible temperature, composition, or radiation field.
The next question is whether an enormous plasma can keep enough of its photons
inside to change the energy balance.

## Trapping photons changes the problem

Magnets act on charged particles. They do not provide a reflecting wall for
ordinary photons. The plasma itself must scatter, absorb, and exchange energy
with the radiation.

Scattering and absorption are different. A photon can change direction many
times without bringing the radiation field into thermal equilibrium with the
matter. Frequency matters too: a plasma can absorb some photons much more
effectively than others.

At the same 1 keV temperature and density of 10²⁰ protons per cubic meter,
one Thomson scattering optical depth requires a radius of roughly 150,000 km.
A rough absorption-plus-scattering diagnostic at photon energy hν = kT reaches
unit effective depth only around 3.2 billion km. These are different milestones,
and neither is an ignition radius.

![Three radius diagnostics versus density: unit scattering depth, unit effective depth at photon energy kT, and self-gravity pressure comparable to gas pressure.](figures/03-opacity-and-gravity.png)

*Calculated diagnostic scales at 1 keV. The effective-depth curve is a
single-frequency approximation; a radiation-transport solution is still needed.*

Even genuine thermalization is not a free solution. An equilibrium radiation
field at 1 keV has a pressure of about 4.6 trillion pascals, enormously greater
than the gas pressure in the dilute example. That does not mean such a field
is present in the optically thin plasma. It means that invoking a thermal
radiation bath creates another physical requirement: the object must carry
its pressure and transport its energy to the exterior.

A star can be intensely luminous inside while its photons diffuse outward
through cooler layers. An engineered hydrogen sphere would need its own
self-consistent version of that temperature and pressure structure. Counting
locally emitted radiation as lost after it is reabsorbed would be wrong;
assuming all trapped radiation is harmless would also be wrong.

## Calculating the temperature at the boundary

A hot center surrounded by cooler plasma is attractive because the particles
reaching the magnetic boundary would carry less thermal energy. But a cool edge
cannot simply be painted onto the model.

In a static interior without significant gravity or radiation-pressure gradients,
gas pressure is approximately uniform. Cooler hydrogen must then be denser:
nT stays roughly constant. The pressure that the boundary must contain does
not fall just because the edge temperature falls.

Electron conduction, radiation transport, and possibly convection decide whether
the gradient survives. If gravity or radiation pressure becomes important,
the equilibrium equations change. The temperature of the plasma edge must also
be distinguished from the effective temperature of an external radiator.

## Weaker magnets can mean a much larger machine

Density is another useful variable. For fully ionized hydrogen at a fixed
temperature, gas pressure scales with density and the characteristic magnetic
field needed to balance it scales with the square root of density.

At 1 keV, the gas-pressure field estimate is about 0.28 tesla at 10²⁰ protons
per cubic meter, rising to about 284 tesla at 10²⁶. Those numbers describe
pressure balance alone, before radiation loading or a detailed coil geometry.

Suppose, provisionally, that fusion generation scales as n²R³ and particle
losses as nR². Diluting the plasma by a factor f while increasing its radius by
f preserves their ratio. The boundary field gets weaker by √f, but plasma mass
and stored matter energy grow by f².

![Conditional scaling curves showing that dilution reduces field strength while increasing radius, gross power, mass, and thermal energy.](figures/04-density-trade.png)

*The simple density–size trade is a useful check on reasoning, not a family of
working reactors. Absorption, gravity, and engineering can break the scaling.*

There is also a structural catch. Magnets transfer pressure to something.
An ideal tensile spherical shell carrying fixed pressure needs a thickness
proportional to radius, making its mass grow with volume. Saving magnetic
energy by confining the field to a thin skin does not establish that the
supporting structure has the same favorable area scaling.

## A first radial calculation

I have now integrated temperature, pressure, mass and nuclear luminosity from
center to edge, initially assuming perfect particle confinement. Radiation,
electron conduction and an optional efficient-convection limit carry the heat.
An ideal emitting boundary closes the calculation. This is deliberately favorable
to finding a solution, and it leaves the actual surface transition unresolved.

The 120-case scan finds 68 mathematical energy balances. **None passes every
physical-validity check.** The compact solutions tend to acquire dense envelopes
where the ideal-gas and classical transport formulas fail. Allowing convection
changes the whole structure: one example has a radius of about **451,000 km**,
a mass of **2.43 Suns**, and nuclear power of **1.26 × 10²⁸ W**. Gravity supplies
over 99.99% of its central-to-edge pressure difference. The modest magnetic field
inferred at its edge is therefore not evidence that magnets support the object.

![Formal radial equilibrium sizes versus density; small roots violate the classical model, while a refined convective branch reaches stellar radii.](figures/05-radial-equilibrium-sizes.png)

*These are formal balances under idealized assumptions, not a minimum-size
curve. All plotted solutions have outstanding validity qualifications.*

That large example has a comparatively classical burning core, but its cooler
envelope and conversion of convected heat into escaping photons remain unresolved.
Even its nuclear heating assumes an established reaction chain: a fixed-state
estimate gives roughly 4,650 years for central helium-3 burning to reach 90% of
its equilibrium power. That estimate does not include composition mixing or a
startup trajectory. The [radial results report](../research/radial-equilibrium.md)
contains the assumptions, profiles, sensitivity checks and reproducible inputs.

## Adding nonideal matter and an emitting atmosphere

The next calculation replaces the ideal hydrogen EOS with published nonideal
hydrogen tables, adds pure-hydrogen OPAL opacity where the data cover the state,
and integrates an outer layer in optical depth. Electron conduction is omitted
in this optimistic extension until there is a suitable dense-matter transport
law. The [nonideal results](../research/nonideal-surface.md) include comparisons
with the same omission in the ideal model.

The compact mathematical branch survives: at a central 1 keV and 10³² hydrogen
nuclei per cubic meter, a radiative continuation has a radius of about 18,900 km.
But its envelope remains unstable and leaves the supported material and opacity
regimes. Allowing efficient convection gives a much larger formal radius, about
215,000 km, and reveals a different failure at the surface.

![Temperature and radiation flux through the explicit gray atmosphere; the convective continuation matches a temperature but fails to radiate the required energy.](figures/08-radiating-surface-test.png)

*The exposed top must carry the outgoing power in photons. Matching its
surface-temperature equation cannot substitute for that flux requirement.*

In that convective example, only about 2.7 × 10⁻⁹ of the required flux is carried
by radiation at the top. The calculation cannot discard the remaining convected
heat. Of 40 scanned cases, 26 match the scalar gray surface condition, but none
passes every implemented check. Refining the large-radius branch finds examples
around 700,000 km that fit within the EOS and opacity checks while still failing
the outgoing-flux condition.

This does not prove that all such objects are impossible. It shows why adding
size, degeneracy pressure, or a blackbody endpoint is insufficient to establish
a working reactor. The model now exposes the surface-conversion failure instead
of hiding it inside a boundary assumption.

## What remains to be calculated

The next step is a finite-efficiency treatment of convection near the surface,
with supported dense-envelope opacity and electron conductivity. It must connect
the burning interior to a layer that actually radiates the energy. Time-dependent
nuclear composition and thermal stability must then establish whether a steady
solution can start and persist.

Only a surviving region would justify narrowing the magnetic geometry. At that
point, cusp losses need credible bounds, not a convenient assumed aperture.
The total plant must then account for the magnets, structural support,
refrigeration, startup energy, power conversion, fuel handling, and heat rejection.

The outcome I want is a defensible size bound, even if the result is that no
credible machine exists. The useful distinction is between a system that fails
because it is too small and one that fails because the assumed physical regime
cannot sustain itself. This first screen establishes the latter for a dilute,
optically thin plasma at the temperatures examined. Whether a radiation-trapping,
magnetically bounded hydrogen object can escape that conclusion remains open.

---

The [calculation notes](../research/feasibility.md), [source ledger](../research/sources.md),
and [reproduction instructions](../analysis/README.md) accompany this draft.
