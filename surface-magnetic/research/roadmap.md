# Research Gates and Open Questions

[← Study overview](../README.md) · [First screen](feasibility.md) · [Source ledger](sources.md)

The objective is a defensible minimum physically credible radius, or a clear
rejection of the modeled family. Do not start with a three-dimensional kinetic
simulation. Each gate below should produce a small, reproducible result card
with regime checks and the reason to continue or stop.

## Gate 1 Nuclear heating and radiative loss

**Completed narrowly:** the equal-temperature, unscreened 0.5–2 keV optically thin
screen fails, even using conditional equilibrium pp-I heat credit.

Extend only with evaluated nuclear data valid in the enlarged range. Integrate
a time-dependent pp-chain network from specified initial abundances, including
D, ³He, branch competition, pep when relevant, neutrino spectra and ash removal.
Compare equilibrium times with the operating lifetime and residence time.
Audit gamma deposition separately from charged-product energy deposition.
At higher temperatures add relativistic emission and pair effects where needed.
Benchmark rates against a published stellar-rate table before accepting an
extended search. Do not inherit CNO implosion reactivities.

## Gate 2 Photon transport and radial profiles

**Completed:** the [first radial screen](radial-equilibrium.md) integrates an
ideal-gas/LTE interior with gravity and radiative/conductive or efficient-convective
transport. It finds formal energy-balanced roots, but no case passes all validity
checks. The [nonideal follow-up](nonideal-surface.md) adds published pure-H EOS,
OPAL opacity where supported and a resolved gray-layer integration. It finds
26 scalar matches in 40 cases; none passes the physical surface checks.
The prior single-frequency optical-depth markers remain useful diagnostics.

Next, add frequency-dependent uniform-sphere transport benchmarks, recovering
free escape and thermal diffusion in their respective limits. Include free-free
absorption/emission consistently, electron scattering and Compton exchange.
Supply missing dense-envelope opacity and electron conductivity, then replace
the efficient-convection surface limit with a finite-efficiency treatment and
separate matter/radiation temperatures where necessary.
Test convective stability rather than imposing a cool edge. Benchmark a simple
stellar atmosphere/interior case and a laboratory optically thin case.

A useful result is the fraction of fusion power escaping at the boundary, the
stored radiation energy, and the pressure profile. Unit optical depth alone is
not a passing energy balance.

## Gate 3 Boundary confinement

**Illustrations and benchmarks completed:** the [fence analysis](picket-fence.md)
computes a periodic vacuum field, 3D Lorentz orbits and geometric loss-area
scalings. It supplies no thermal confinement coefficient or accepted coil tile.

Keep surface heat loss q or a dimensionless escape coefficient explicit over a
wide range. Separate particle confinement, energy confinement, pressure balance,
ideal-MHD stability, and kinetic stability.

Review point versus line cusps, the effective loss aperture, ambipolar balance,
and the difference between sheath thickness and aperture. Read the original
Haines and SURMAC scaling papers. Apply the modern Sporer loss analysis to a
surface with increasing cell count, rather than enlarging a fixed 32-coil trap
and assuming equivalence. Compare cell pitch and skin thickness with gyroradii,
Debye length, inertial lengths and collision lengths. A magnetic material's
field specification is not evidence that it can survive the edge environment.

## Gate 4 Gravity and material accounting

The radial model now includes hydrostatic gravity. Its relatively classical
burning-core example is overwhelmingly gravity-supported and has stellar mass.
Keep the gravity-free comparison and the distinction between magnetic boundary
pressure and support of the bulk object explicit.

Keep separate inventories for plasma, radiation, magnetic energy, conductors,
pressure support, shielding and cooling. Include field-cell forces, neutron and
photon damage where present, cryogenic power, startup heating, ash handling and
long-term fuel evolution. Calculate heat-rejection area and electrical power
from one consistent energy ledger. Recovered heat does not also count as plasma
self-heating unless a return path and its efficiency are modeled.

## Gate 5 Minimum-size claims

Report six different thresholds: bulk thermalization, photon trapping, positive
plasma energy balance, positive net electricity, compatibility with a field
limit, and an engineering/stability-qualified radius. The result is not the
smallest point on an arbitrary sampled grid. Expand bounds or report the
minimum as unresolved if the candidate lies on a grid edge.

A conditional mathematical lower bound must state the omitted mechanisms and
its assumptions. A proposed operating region must survive all applicable
regime checks. Stop refining a magnetic design if nuclear and radiation physics
already excludes its assumed state.

## Answers to the handoff at this checkpoint

| Question | Present answer |
|---|---|
| Does volumetric radiation defeat it? | Yes for the restricted optically thin screen; no general verdict for all regimes. |
| When does thin transport fail? | Frequency-dependent markers are computed; scattering and thermalization differ greatly. |
| Can the core remain much hotter than the edge? | Both ideal and nonideal formal solutions show it; the explicit atmosphere test still rejects the examined candidates. |
| What magnetic lengths can be local? | Vacuum multipole decay can follow cell pitch; kinetic scales and global topology still constrain it. |
| What does density trade against? | Gas-pressure B ∝ √n; conditional nR similarity buys weaker fields at larger mass and energy inventory. |
| Does gravity intervene first? | Depends on density and the threshold compared; no feasible thermal state exists yet to order all constraints. |
| What lower bounds are meaningful? | Collisional and opacity markers, plus conditional R > 3q/g where g > 0. None alone is a reactor minimum. |
| How wide is the engineering uncertainty? | Not quantified; q, radiation support, topology and material load paths lack accepted closures. |
| What deserves a more advanced model? | Finite-efficiency surface convection, supported dense transport, then kinetics and stability. |
| Is continuing justified? | A bounded transport investigation is justified; no demonstrated viable architecture or universal contradiction is claimed. |
