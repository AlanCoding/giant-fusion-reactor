# Analytical Screen and Figure Generation

[← Study overview](../README.md) · [Equations and validity](../research/feasibility.md)

From the repository root:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r surface-magnetic/analysis/requirements.txt
.venv/bin/python surface-magnetic/analysis/feasibility.py
.venv/bin/python surface-magnetic/analysis/figures.py
```

`feasibility.py` writes [reference-results.json](reference-results.json), a small
reviewable card with SI quantities and explicit display units. It checks density
scalings, quadrature convergence, agreement with an independent leading Gamow
approximation, regime indicators, and rejection of unsupported temperatures.
This is internal validation of the reduced formulas, not validation against a
laboratory reactor or a full stellar model. Those external benchmarks remain
in the research roadmap.

`figures.py` produces the four SVG/PNG pairs in `publication/figures/`. All art is
original, generated from equations or labeled schematics. SVG text is editable.
The scripts do not use or modify the CNO package. Place exploratory bulk output
under an ignored `generated/` directory; keep selected small result cards here.

## Radial equilibrium solver

The [radial model](radial/README.md) extends the first screen to a self-consistent
ideal-gas/LTE spherical interior with gravity, radiation, conduction and optional
efficient convection. It has a bounded input grid, named sensitivity cases,
analytic and conservation tests, compact result cards, and two new figure pairs.
See the [scientific report](../research/radial-equilibrium.md) before interpreting
any returned radius as a reactor dimension.

## Nonideal matter, atmosphere, and magnetic fence

The [nonideal extension](nonideal/README.md) adds published pure-H EOS and opacity
data, an explicit gray atmosphere, domain checks and independent benchmarks.
Bulk source tables are downloaded into ignored storage with pinned checksums.
The [latest report](../research/nonideal-surface.md) explains why compact formal
solutions still do not establish a reactor minimum.

The [fence calculation](fence/README.md) produces vacuum field lines and integrated
3D test-particle orbits, with explicit confinement limitations. These additions
produce figure pairs 07–11 and use the same NumPy/SciPy/Matplotlib requirements.
