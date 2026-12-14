# Picket-Fence Post: Draft and Illustrations

[← Study overview](../README.md) · [Read the draft](blog-draft.md)

This is the **unpublished next post** in the
[Giant Fusion series on Medium](https://medium.com/@alanse/list/giant-fusion-b3102b191f7f).
It picks up the magnetic-fence idea at the end of
[My Disposition on Implosion Hydrogen Fusion](https://alanse.medium.com/my-disposition-on-implosion-hydrogen-fusion-bb4991df74a8).
This third attempt asks whether a large plasma surrounded by small magnetic
elements could support a civilian power plant using ordinary hydrogen. The
confinement idea comes from existing fusion literature. A working reactor size
has not been established.
The editable text is in [blog-draft.md](blog-draft.md). It is a short explanation
of the concept with three images; the detailed calculations remain in the research notes.

## The three blog images

1. **Overall arrangement:** [PNG](figures/13-magnetic-sphere-concept.png) · [SVG](figures/13-magnetic-sphere-concept.svg).
   A hydrogen sphere, a nearly field-free interior, and magnetic elements around the surface.
2. **Field lines:** [PNG](figures/12-picket-fence-concept.png) · [SVG](figures/12-picket-fence-concept.svg).
   The field panel from figure 09, without titles, labels, axes, or the second graph.
3. **Spherical coil arrangements:** [PNG](figures/14-spherical-coil-arrangements.png) · [SVG](figures/14-spherical-coil-arrangements.svg).
   Latitude rings compared with separate local coils. These are wire layouts, not calculated field lines.

All three have captions and alt text in the draft. Rebuild them with
[publication_figures.py](../analysis/fence/publication_figures.py), following
the [fence analysis instructions](../analysis/fence/README.md).

## Technical figures

These figures support the research notes and are not included in the short post.
All figures are supplied as editable SVGs and 180 dpi PNGs. They are original
illustrations, not reproductions of the cited papers.

| Figure | Purpose | Files |
|---|---|---|
| Magnetic boundary | Show the plasma, surrounding magnets, and possible losses | [SVG](figures/01-magnetic-boundary.svg) · [PNG](figures/01-magnetic-boundary.png) |
| Radiation losses | Explain why a larger volume cannot help when each part loses more heat than fusion supplies | [SVG](figures/02-radiation-gate.svg) · [PNG](figures/02-radiation-gate.png) |
| Radiation trapping and gravity | Show when each may matter, without claiming a working reactor size | [SVG](figures/03-opacity-and-gravity.svg) · [PNG](figures/03-opacity-and-gravity.png) |
| Density and magnetic field | Show how lowering the gas density changes the required field and reactor size | [SVG](figures/04-density-trade.svg) · [PNG](figures/04-density-trade.png) |

Rebuild using [the analysis instructions](../analysis/README.md). The first
figure exaggerates skin thickness and does not specify a coil topology; the
other figures display bounded calculations or explicitly conditional scalings.

## Radial model follow-up figures

The [radial results report](../research/radial-equilibrium.md) adds two original
figure pairs. These show formal model solutions with explicit validity limits.

| Figure | Files |
|---|---|
| Formal equilibrium sizes | [SVG](figures/05-radial-equilibrium-sizes.svg) · [PNG](figures/05-radial-equilibrium-sizes.png) |
| Radial transport profiles | [SVG](figures/06-radial-equilibrium-profiles.svg) · [PNG](figures/06-radial-equilibrium-profiles.png) |

## Nonideal matter and magnetic-fence additions

The [nonideal surface results](../research/nonideal-surface.md)
and [magnetic-fence analysis](../research/picket-fence.md) use these original
calculated illustrations, with equations and reproducible generators.

| Figure | Purpose | Files |
|---|---|---|
| Nonideal equilibrium sizes | Show surviving mathematical roots and their failed physical checks | [SVG](figures/07-nonideal-equilibrium-sizes.svg) · [PNG](figures/07-nonideal-equilibrium-sizes.png) |
| Radiating-surface test | Separate a temperature match from an outgoing radiative flux | [SVG](figures/08-radiating-surface-test.svg) · [PNG](figures/08-radiating-surface-test.png) |
| Picket-fence field | Show computed field lines, open channels and local penetration length | [SVG](figures/09-picket-fence-field.svg) · [PNG](figures/09-picket-fence-field.png) |
| Particle trajectories | Show reflection, channel escape and motion along conductors | [SVG](figures/10-picket-fence-orbits.svg) · [PNG](figures/10-picket-fence-orbits.png) |
| Loss geometry | Explain line/point aperture bookkeeping and cell-count scaling | [SVG](figures/11-picket-fence-loss-geometry.svg) · [PNG](figures/11-picket-fence-loss-geometry.png) |

Rebuild figures 07–08 with [the nonideal instructions](../analysis/nonideal/README.md)
and 09–11 with [the fence instructions](../analysis/fence/README.md). The field-line
spacing is illustrative. Particle paths are actual test-particle integrations,
but are not a measured thermal ensemble or confinement-time prediction.
