# Nonideal Result Cards

[← Model and reproduction](../README.md) · [Interpretation](../../../research/nonideal-surface.md)

[summary.json](summary.json) contains the 40-case screen, ten sensitivities,
eight ideal-EOS controls, selected cases and source-code/data-manifest hashes.
[profiles.json](profiles.json) retains a small selection of interior and
atmosphere profiles used by the publication figures.
[branch-transition.json](branch-transition.json) records separate near-transition
refinements at two tolerances, including the unresolved outgoing-flux failure.

`formal_atmosphere_match` means the scalar gray top-temperature condition has
been matched. It does **not** mean that the top radiates the required flux.
Check `surface_nonradiative_fraction`, `flags` and `passes_implemented_checks`.
An unmatched status identifies a finite numerical stopping condition, not a
proof that the central state has no solution under any boundary model.

All listed radii are plasma radii, not diameters. The exterior field is a
material-pressure proxy √(2μ₀Pm), not a complete coil design or photon reflector.
The reported layer thickness can be mathematically tiny in unsupported opacity
regimes; it is not a claim to resolve a physically meaningful subatomic layer.

Data files are compact calculation products. Bulk downloaded tables remain in
ignored `generated/data/` and can be reproduced with the pinned fetcher.
