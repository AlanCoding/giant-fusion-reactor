# Magnetic Fence Field and Orbit Illustrations

[← Analysis](../README.md) · [Physical interpretation](../../research/picket-fence.md)

From the repository root with the existing analysis environment:

```bash
MPLCONFIGDIR=/tmp/fusion-mpl .venv/bin/python surface-magnetic/analysis/fence/run_figures.py
.venv/bin/python -m unittest discover -s surface-magnetic/analysis/fence -p 'test_*.py' -v
```

- [model.py](model.py): exact periodic vacuum field and symmetric Boris trajectories.
- [run_figures.py](run_figures.py): three SVG/PNG figure pairs, numbered 09–11.
- [test_model.py](test_model.py): independent wire sum, Maxwell equations, uniform-field orbit, convergence, energy and canonical momentum.
- [Compact results](results/summary.json): launch parameters, outcomes, errors and illustrative dimensional scales.

Positions are in adjacent-wire pitches a; time is in a/v₀; field is in
B₀ = μ₀I/(2a). The simulation parameter ρ₀/a sets magnetization. For particles
of the same species and speed, changing that parameter means changing field
strength or pitch. The full current pattern has period 2a.

These are three-dimensional **test-particle** orbits in an imposed vacuum field,
not PIC, an MHD equilibrium, a thermal ensemble, or a confinement-time estimate.
No inferred escape fraction is fed into the optimistic radial model. The field
lines and trajectories are generated from equations, not hand-drawn to imply
that particles follow magnetic streamlines.
