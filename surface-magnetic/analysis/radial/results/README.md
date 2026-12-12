# Radial Model Result Cards

[← Model and reproduction](../README.md) · [Scientific interpretation](../../../research/radial-equilibrium.md)

- [summary.json](summary.json): 120-case screen, named comparisons, branch refinement, flags and input/code hashes.
- [profiles.json](profiles.json): downsampled selected radial profiles for illustration. Numerical checks use denser profiles before downsampling.

The retained run has 68 formal surface matches and zero cases passing all
implemented checks. The 451,000 km, 2.43-solar-mass convective example is an
optimistic artificial-star-like interior; the unresolved envelope and radiation
boundary prevent calling it a validated reactor. Small formal radii depend on
strongly invalid classical plasma assumptions.

`radius_cap`, `temperature_floor` and `gas_pressure_floor` are stopping conditions,
not physical reactor boundaries. `photosphere_match` means that the assumed
blackbody boundary equation has a root, not that a real photosphere was solved.
`passes_implemented_checks` would still not establish thermal stability or
engineering feasibility even if it were true.

`first_classical_limit_radius_fraction` tracks degeneracy, coupling and radiation
inertia only. The atomic Saha warning is separate because dense-matter ionization
needs a more complete EOS. Nuclear startup clocks are local fixed-state ³He
estimates and omit convective mixing and full pp-chain evolution.

Publication figures: [size curves](../../../publication/figures/05-radial-equilibrium-sizes.svg)
and [radial profiles](../../../publication/figures/06-radial-equilibrium-profiles.svg),
with PNG companions in the same directory. Bulk exploratory runs belong under
ignored `generated/` directories; these selected cards are intentionally tracked.
