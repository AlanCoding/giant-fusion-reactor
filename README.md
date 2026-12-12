# Giant Fusion

This repository contains the calculations, code, and illustrations behind my
[Giant Fusion posts on Medium](https://medium.com/@alanse/list/giant-fusion-b3102b191f7f).
The subject is civilian fusion power plants built in microgravity, with power
outputs of a terawatt of electricity (TWe) or more. These are not propulsion
systems. There have been three distinct attempts.

## 1. Scaling up a fusion power plant

I started by asking several AIs what a fusion power plant could look like if
it were allowed to be enormous and did not have to be built on Earth. I compared
the answers and kept refining the design that made the most sense to me. Most
of that work became a long-tube magnetic reactor, although other arrangements
were never fully ruled out and the design was never finished.

The attraction was that increasing the size appeared to resolve much of the
particle-confinement problem. But even if that worked, it would not necessarily
give fusion an advantage over other sources of energy.

The post is [Design of 1 TWe Fusion Power Plant](https://alanse.medium.com/design-of-1-twe-fusion-power-plant-1ed9cea853d8).
The [original AI answers](answers/README.md), [designs](design/README.md),
[scaling calculations](analysis/README.md), and [unresolved questions](open_questions/README.md)
belong to this first attempt.

## 2. Burning ordinary hydrogen through fusion-driven implosions

The second attempt asked a different question: could a sufficiently large
reactor burn ordinary hydrogen—protons—as its main fuel? I ruled out the
long-tube design and similar approaches at the outset. That was my decision,
not a conclusion supplied by the AIs. The problem was **optically thin radiative
cooling**: hard radiation, including bremsstrahlung X-rays, escapes the plasma.
For the proton-burning conditions under consideration, those losses prevent
self-sustaining ignition. Better confinement of charged particles does not
confine the photons.

Instead, I investigated enormous, multi-stage implosions driven by other fusion
reactions. The reaction products would be recovered and reprocessed between
stages in a controlled fuel cycle involving carbon, nitrogen, and oxygen (CNO).
The aim was to produce a net surplus of neutrons, which could then be captured
in ordinary hydrogen to make deuterium. This is the **Roman design**.

The prospects are very dim. The fuel-ball radius may need to exceed 500 km,
and I have not demonstrated that even that scale would work. The calculations
have not established the compression required for a working reactor. That
number is a sense of the proposed scale, not a proven minimum size.

The proposal is described in
[Is Power from Pure-Proton Fusion Possible?](https://alanse.medium.com/is-power-from-pure-proton-fusion-possible-1986bc28c013),
and its problems in
[My Disposition on Implosion Hydrogen Fusion](https://alanse.medium.com/my-disposition-on-implosion-hydrogen-fusion-bb4991df74a8).
The supporting work is in [CNO](CNO/README.md).

## 3. Magnetic picket-fence confinement

The current attempt uses a magnetic picket fence: many small magnets or current
loops around the outside of a large plasma, leaving most of its interior nearly
free of magnetic field. This is an existing idea from the fusion literature,
not my invention.

I am investigating whether it offers a better route to both a giant power plant
and ordinary-hydrogen fuel. The hope is to confine the plasma at its boundary
while making the interior large and dense enough to retain and reabsorb radiation.
The magnets themselves do not stop photons. Whether the whole arrangement can
sustain fusion, and at what size, remains unresolved.

The [picket-fence post is still a draft](surface-magnetic/publication/blog-draft.md)
and is not yet in the Medium list. Its [calculations and research notes](surface-magnetic/README.md)
and [SVG/PNG illustrations](surface-magnetic/publication/README.md) are in
`surface-magnetic/`.
