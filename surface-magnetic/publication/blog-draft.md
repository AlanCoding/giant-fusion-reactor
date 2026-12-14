# A Magnetic Picket Fence for Giant Fusion

*Draft · 13 December 2026*

At the end of my [last post](https://alanse.medium.com/my-disposition-on-implosion-hydrogen-fusion-bb4991df74a8),
I mentioned magnetic picket-fence confinement. I want to give that idea an
actual picture, because it changes what I imagine a giant fusion reactor
looking like.

Imagine a huge ball of plasma, with many small magnetic elements covering the
outside. The strong magnetic field is concentrated near the surface. Most of
the interior has very little field at all. The purpose of the magnets is to
turn charged particles back when they reach the edge, keeping the hot plasma
away from material walls.

![Cross-section of a hydrogen sphere surrounded by small magnetic elements, with a nearly field-free interior and a strong field near its surface.](figures/13-magnetic-sphere-concept.png)

*The overall arrangement. A large plasma surrounded by many small magnetic elements.*

This would still be a civilian power plant in space. I am interested in a
terawatt of electricity or more, and ordinary hydrogen as the eventual fuel.
The scale can be absurd. That has been the premise of this whole exercise.

To see how the fence works, take a small patch of its surface and look at a row
of parallel wires end-on. Send current toward you through one wire, away from
you through the next, and keep alternating. Each wire produces a magnetic field
circling around it. Together, those fields make the pattern below.

![Magnetic field lines around four parallel wires carrying alternating currents. The pale blue region below the row represents the plasma interior.](figures/12-picket-fence-concept.png)

*A small patch of the fence, viewed end-on. Dots mean current toward you;
crosses mean current away. The shaded side is the plasma interior.*

Close to the wires, the field is strong. Further into the plasma, the alternating
contributions largely cancel. A charged particle entering the stronger field
has its path bent and can turn back into the interior. The distance over which
the field fades is set by the spacing between the wires. That is the part I find
particularly interesting: the magnetic layer can stay thin while the reactor gets bigger.

But how do you wrap that picture around a sphere? One option is to bend each
wire into a hoop, like a line of latitude, with neighboring hoops carrying
opposite currents. Another is to put separate, smaller coils around the surface,
each closing around its own patch, with its axis pointing toward the center.

![Two spherical wire arrangements: alternating-current latitude rings on the left, and separate local coils distributed over the surface on the right.](figures/14-spherical-coil-arrangements.png)

*These are wires, not field lines. Left: hoops around the whole sphere.
Right: individual coils covering small patches of its surface.*

People have built spherical experiments along both lines. The
[Madison Plasma Dynamo Experiment](https://wippl.wisc.edu/pub_files/journal/Cooper991.pdf)
used 36 latitude-like rings of permanent magnets. Sadowski's
[KAKTUS experiment](https://www.ichtj.waw.pl/ichtj/nukleon/back/full/vol50_2005/v50s3p41f.pdf)
used 32 small coils pointing radially around a spherical chamber.

The separate coils are what I want to investigate. In my long-tube design, the
magnetic field filled the burning volume. Here I want to increase the size by
adding more small magnetic elements around the outside. Their polarities and
spacing need a full 3D calculation; simply enlarging a fixed set of 32 coils
would enlarge the magnetic features too.

The geometry is attractive. Double the radius and you get eight times the
plasma volume, but only four times the surface to cover. At the same density
and temperature, that means eight times the fusion production for four times
the magnetic boundary. It gives us a reason to investigate very large sizes.
Whether the support structure and power-handling equipment cooperate is a
separate question.

I did not invent this. James Tuck was discussing a nearly field-free interior
in [1960](https://www.nature.com/articles/187863a0). One of the motivations was
to reduce synchrotron radiation, which comes from charged particles moving in
a magnetic field. Keeping the strong field out of most of the plasma addresses
that particular source of radiation directly.

For ordinary hydrogen, I also want enough material between the hot interior
and space that radiation gets absorbed and re-emitted on its way out.
Bremsstrahlung, the X-rays produced when electrons are deflected by ions, still
happens without a magnetic field. But if the plasma is sufficiently opaque,
those photons exchange energy with the surrounding plasma instead of escaping
immediately. This is why I am interested in the combination of a magnetic
boundary and an enormous interior.

The big confinement problem is the gaps in the fence. These are called cusps,
and particles can escape through them. How much escapes matters enormously.
For now, I am treating good confinement as an optimistic assumption so I can
investigate the thermal problem. Solving cusp losses remains a requirement.

I also do not have a working size to announce. The calculations so far test
direct proton–proton burning, rather than the CNO cycle from the implosion
posts. Even with optimistic confinement, they have not produced a consistent
solution from the burning center through to a surface that releases the heat.

Still, this is the arrangement I want to investigate next. The long tube
benefited from scale but struggled to justify itself against other energy
sources. The implosion scheme became very hard to defend. A magnetic boundary
around a large burning volume gives me a different way to approach both
problems, using a confinement idea that has been in the literature for decades.

The [calculations, field model, and references](https://github.com/AlanCoding/giant-fusion-reactor/tree/main/surface-magnetic)
are in the repository.
