# Nonideal Hydrogen and a Gray Atmosphere

[← Analysis](../README.md) · [Scientific report](../../research/nonideal-surface.md) · [Data manifest](data-manifest.json)

This extension retains the original [radial model](../radial/README.md) as a
baseline. It adds the published pure-hydrogen EOS, OPAL pure-H opacity where
available, and an optical-depth integration of the outer radiating layer.
A surface-temperature match is recorded separately from passing the flux and
physical-domain checks. No credible minimum radius has been obtained.

## Reproduce

From the repository root, using the existing requirements/environment:

```bash
.venv/bin/python surface-magnetic/analysis/nonideal/fetch_data.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python surface-magnetic/analysis/nonideal/run_screen.py
OPENBLAS_NUM_THREADS=1 .venv/bin/python surface-magnetic/analysis/nonideal/refine_branch.py
MPLCONFIGDIR=/tmp/fusion-mpl .venv/bin/python surface-magnetic/analysis/nonideal/plot_results.py
.venv/bin/python -m unittest discover -s surface-magnetic/analysis/nonideal -p 'test_*.py' -v
```

The download needs network access. The fetcher verifies archive and file SHA-256
hashes and writes only the selected files into ignored `generated/data/`.
Downloaded tables and their cache are **not added to Git**. The published data
are attributed in the [source ledger](../../research/sources.md); no redistribution
license is inferred. Retained result cards allow reading the findings without
downloading the source tables.

## Inputs and scope

The fixed reproducible screen uses central temperatures 1 and 2 keV, ten central
hydrogen-nucleus densities from 10³⁰ to 10³⁴ m⁻³, and radiative or efficient-convective
transport: 40 cases. The radius cap is 10¹² m. Ten further calculations vary
the matching depth, opacity multiplier and integration tolerance. Eight ideal-EOS,
zero-conduction controls distinguish changes of physical assumptions from the
earlier conduction-inclusive figures.

Electron conduction is deliberately disabled in this optimistic extension.
The old classical formula is not valid throughout a degenerate envelope; a
dense-electron conductivity must be supplied before making a qualified compact
reactor claim. The constructor rejects `conduction=True`. This omission can
change equilibrium radii and is not treated as a small correction.

The default atmosphere begins at inward optical depth τ = 100 and integrates to
τ = 0. It solves temperature, material pressure, geometric thickness and mass
column. It includes radiation pressure and the same efficient-convection limit
as the interior. At the top it separately requires the gray no-incoming-radiation
temperature condition and that the outgoing flux actually be radiation.

## Files

- [microphysics.py](microphysics.py): EOS interpolation, entropy derivatives, domains and opacity.
- [model.py](model.py): nonideal interior, atmosphere, matching and failure diagnostics.
- [run_screen.py](run_screen.py): bounded scan, sensitivities, controls and provenance.
- [refine_branch.py](refine_branch.py): independent 2 keV branch-transition refinements at two numerical tolerances; not an optimization.
- [test_model.py](test_model.py): independent EOS table, thermodynamics, opacity units, analytic atmosphere and conservation checks.
- [plot_results.py](plot_results.py): figure pairs 07–08.
- [Result cards](results/README.md): output interpretation.

The opacity fallback continues formal calculations outside the OPAL domain but
always marks those results unsupported. A fallback value is not accepted as
published dense-matter opacity. The EOS also rejects known unsupported cold/dense
corners and invalid thermodynamic entries; being inside a rectangular table is
not enough to pass.
