# Magnetic Fence Field and Orbit Illustrations

[← Analysis](../README.md) · [Physical interpretation](../../research/picket-fence.md)

From the repository root with the existing analysis environment:

```bash
MPLCONFIGDIR=/tmp/fusion-mpl .venv/bin/python surface-magnetic/analysis/fence/run_figures.py
.venv/bin/python -m unittest discover -s surface-magnetic/analysis/fence -p 'test_*.py' -v
```

- [model.py](model.py): exact periodic vacuum field and symmetric Boris trajectories.
- [run_figures.py](run_figures.py): three SVG/PNG figure pairs, numbered 09–11.
- [publication_figures.py](publication_figures.py): the three simple concept images used in the short blog draft, numbered 12–14.
- [test_model.py](test_model.py): independent wire sum, Maxwell equations, uniform-field orbit, convergence, energy and canonical momentum.
- [Compact results](results/summary.json): launch parameters, outcomes, errors and illustrative dimensional scales.

To rebuild only the three blog images, use a Python environment with NumPy,
SciPy, and Matplotlib:

```bash
MPLCONFIGDIR=/tmp/fusion-mpl python surface-magnetic/analysis/fence/publication_figures.py
```

Figure 12 reuses figure 09's calculated field panel without axes, annotations,
or the second graph. Its line spacing is illustrative, not a measure of field
strength. Figure 13 is a simple cross-section of the proposed arrangement;
it does not specify a spherical coil topology. Figure 14 compares latitude
loops with 32 local loops placed in the directions of an icosahedron's vertices
and face centers. It shows wire geometry only: local-coil polarities, electrical
feeds, and field lines are not specified. The draft links to the MPDX and KAKTUS
literature for the experimental precedents.

Positions are in adjacent-wire pitches a; time is in a/v₀; field is in
B₀ = μ₀I/(2a). The simulation parameter ρ₀/a sets magnetization. For particles
of the same species and speed, changing that parameter means changing field
strength or pitch. The full current pattern has period 2a.

These are three-dimensional **test-particle** orbits in an imposed vacuum field,
not PIC, an MHD equilibrium, a thermal ensemble, or a confinement-time estimate.
No inferred escape fraction is fed into the optimistic radial model. The field
lines and trajectories are generated from equations, not hand-drawn to imply
that particles follow magnetic streamlines.
