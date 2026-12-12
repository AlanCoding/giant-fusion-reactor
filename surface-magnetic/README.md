# Surface Magnetic Proton Fusion

[← Repository overview](../README.md)

Can a sufficiently large, thermal hydrogen plasma burn through the proton–proton
chain inside a thin magnetic boundary? This study treats density and size as
variables, including astronomical scales. **No physically credible minimum radius
or viable reactor has been established.**

The first restricted calculation finds that optically thin hydrogen at
0.5–2 keV loses far more energy through bremsstrahlung than it gains even with
conditional equilibrium pp-I heating. That rejects this optically thin regime;
it does not settle higher temperatures or radiation-trapping configurations.

The [nonideal EOS and explicit-atmosphere calculation](research/nonideal-surface.md)
now follows the first ideal radial screen. Compact mathematical roots remain,
but none of the 40 scanned cases passes all physical checks; a temperature match
alone does not establish an emitting surface. The [magnetic-fence analysis](research/picket-fence.md)
adds computed field lines, 3D particle trajectories, and the distinction between
local field penetration and global confinement.

## Reading order

1. [Publication draft](publication/blog-draft.md): the developing follow-up blog post, with original figures.
2. [Nonideal EOS and surface results](research/nonideal-surface.md): latest candidate sizes and why no minimum is established.
3. [Magnetic picket fence](research/picket-fence.md): fields, orbits, loss geometry and engineering scales.
4. [First radial calculation](research/radial-equilibrium.md): preserved ideal-EOS baseline.
5. [Initial feasibility screen](research/feasibility.md): optically thin failure and diagnostic scales.
6. [Source ledger](research/sources.md) and [research roadmap](research/roadmap.md).
7. [Original handoff](research/HANDOFF.md): the supplied brief, preserved byte for byte.

## Local layout

```text
surface-magnetic/
  README.md
  research/       handoff, equations, references, and research gates
  analysis/       independent Python screen and compact numerical results
  publication/    editable blog draft and figure guide
    figures/      eleven original figures, each in SVG and PNG
```

Run instructions and validation are in [analysis/README.md](analysis/README.md).
[Publication assets](publication/README.md) include captions and alt text.
No CNO implosion solver, reaction rate, or confinement assumption is imported.
