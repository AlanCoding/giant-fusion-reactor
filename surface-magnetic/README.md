# Magnetic Picket Fence

[← Repository overview](../README.md)

This is the third attempt in the [Giant Fusion series](https://medium.com/@alanse/list/giant-fusion-b3102b191f7f).
The first explored giant magnetic power plants, mostly a long-tube design. The
second tried to burn ordinary hydrogen through fusion-driven implosions, but did
not establish the compression needed to make the fuel cycle work.

Here the idea is to surround a large plasma with many small magnetic elements,
confining it near the surface while leaving most of the interior nearly free
of magnetic field. This **magnetic picket fence** comes from the existing fusion
literature; it is not an invention of this project. The aim is still a civilian
power plant in space, with ordinary hydrogen as fuel.

The hope is that this arrangement can combine particle confinement with an
interior large and dense enough to retain radiation. Magnetic fields do not
confine photons: the plasma must absorb and re-emit them. The present thermal
models test the direct proton–proton chain, rather than the staged CNO cycle
used in the implosion study.

The [blog post is an unpublished draft](publication/blog-draft.md), with
[SVG and PNG illustrations](publication/README.md). No credible minimum reactor
size has been established. The calculations so far show that freely escaping
radiation overwhelms fusion heating in the tested conditions. Models that allow
radiation to be trapped have also not yet produced a physically consistent
solution all the way to the radiating surface.

## Reading order

1. [Publication draft](publication/blog-draft.md): a short introduction to the concept, with three illustrations.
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
  research/       handoff, equations, references, and open questions
  analysis/       independent Python screen and compact numerical results
  publication/    editable blog draft and figure guide
    figures/      three blog illustrations and eleven technical figures, in SVG and PNG
```

Run instructions and validation are in [analysis/README.md](analysis/README.md).
[Publication assets](publication/README.md) include captions and alt text.
