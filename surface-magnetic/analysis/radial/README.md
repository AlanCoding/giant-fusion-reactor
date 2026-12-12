# Radial Thermal Equilibrium Model

[← Analysis](../README.md) · [Scientific report](../../research/radial-equilibrium.md) · [Result cards](results/README.md)

This first-stage model searches for stationary nuclear-heated hydrogen spheres
with perfect particle confinement. It includes gas and LTE radiation pressure,
self-gravity, pp-I heating, a Rosseland mean built from frequency-dependent
free-free absorption plus Thomson scattering, electron conduction, and an
optional efficient-convection limit. It uses an ideal gray radiating boundary.

A boundary match is a **formal equilibrium**. Nonideal envelopes, unresolved
surface reprocessing, convection, startup and stability prevent treating the
returned radius as a qualified reactor size. Read `flags`, not just `radius_m`.

## Reproduce

From the repository root, using the environment from [the analysis instructions](../README.md):

```bash
OPENBLAS_NUM_THREADS=1 .venv/bin/python surface-magnetic/analysis/radial/run_screen.py
MPLCONFIGDIR=/tmp/fusion-mpl .venv/bin/python surface-magnetic/analysis/radial/plot_results.py
PYTHONPATH=surface-magnetic/analysis .venv/bin/python -m unittest discover -s surface-magnetic/analysis/radial -p 'test_*.py' -v
```

The [screen configuration](screen.json) contains the 120-case grid, radius cap,
and temperature floor. The runner also evaluates named sensitivity cases and
refines the formal 2 keV branch transition. Neither a scan endpoint nor that
transition is designated a minimum. Runtime is normally tens of seconds on a
single CPU; no spatial kinetic simulation is attempted.

A custom grid can be passed with `--config path/to/config.json`. Use
`--output path/to/generated/` for scratch sweeps. Standard selected diagnostic
cases are always evaluated in addition to the configured grid. The plotter
reads the retained `results/` cards.

## Single-case use

With `surface-magnetic/analysis` on `PYTHONPATH`:

```python
from radial import Equilibrium, Parameters

model = Equilibrium(Parameters(
    central_n_m3=4.5e31,
    central_kT_keV=2.0,
    convection="efficient",
)).solve()
result = model.summarize()
print(result["status"], result["radius_m"], result["flags"])
```

`convection="radiative"` allows radiation and electron conduction only and flags
convective instability. `gravity=False` is a diagnostic comparison with
constant total pressure, with an omitted-gravity check. `heating="prompt_to_he3"`
removes the ³He-burning energy credit while still assuming rapid D capture.
The gray opacity multiplier provides a crude transport sensitivity, not a
validated opacity uncertainty distribution.

## Files

- [model.py](model.py): physics closures, two-coordinate ODE integration, and diagnostics.
- [test_model.py](test_model.py): analytic, conservation, limiting-case and convergence tests.
- [run_screen.py](run_screen.py): bounded grid, sensitivity cases, provenance hashes and compact result cards.
- [plot_results.py](plot_results.py): original SVG/PNG figures.
- [screen.json](screen.json): versioned screen inputs.

SI units are used internally; temperature inputs are explicitly in keV. The
central nuclear-data range is 0.5–2 keV. Lower-temperature integration supports
cold-envelope diagnostics, not a claim that the fully ionized EOS remains valid.
No new dependency beyond the existing NumPy/SciPy/Matplotlib requirements is added.
