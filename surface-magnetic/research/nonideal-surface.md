# Nonideal Hydrogen and the Radiating-Surface Test

[← Study overview](../README.md) · [Run the calculation](../analysis/nonideal/README.md) · [Previous ideal model](radial-equilibrium.md) · [Magnetic fence](picket-fence.md)

**Compact mathematical solutions remain, but none has become a physically
credible reactor or a minimum-size bound.** This extension adds a published
nonideal hydrogen EOS and integrates an explicit gray atmosphere. Of 40 central
states and transport choices, 26 match the scalar surface-temperature condition;
none passes all implemented checks. That condition alone is insufficient: the
model must actually carry the outgoing energy in radiation at the exposed top.

## What changed

The material EOS now uses the pure-H `TABLE_H_TP_v1` in the authors' public
2021 archive. It includes nonideal matter physics; it is **not** the archive's
`TABLE_H_TP_effective`, which is intended for mixture calculations. Temperature,
material pressure, density, internal energy, entropy and thermodynamic derivatives
are interpolated with explicit unit conversions. The underlying pure-H model is
described by [Chabrier, Mazevet and Soubiran](https://arxiv.org/abs/1902.01852);
the [authors' distribution](https://perso.ens-lyon.fr/gilles.chabrier/DirEOS/) provides
the data. Radiation pressure and entropy are added separately.

Opacity uses OPAL **X = 1, Y = Z = 0**, table 115 in the GN93hz distribution,
within its actual tabulated domain. This includes more hydrogen physics than
the first free-free/Thomson approximation. The
[MPI-AMRVAC distribution notes](https://amrvac.org/md_src_2tables_2OPAL__tables_2README.html)
describe the table format; the raw file identifies its units, composition and
missing cells. Missing entries and out-of-range densities/temperatures are never
treated as published opacity. A classical fallback permits tagged mathematical
continuation only.

Electron conduction is disabled for this optimistic screen. Extending the old
Spitzer law into degenerate matter would not be a justified improvement. Dense
electron transport is still required before qualifying a compact design.
Eight ideal-EOS, zero-conduction controls make this change explicit; comparisons
with the old conduction-inclusive model cannot be attributed to the EOS alone.

## Did the small solutions survive?

All sizes below are **formal, failed candidates**. They are radii, not diameters.

| Central state and transport | New formal radius | Mass | Why it does not qualify |
|---|---:|---:|---|
| 1 keV, 10³² m⁻³, radiative | 18,940 km | 0.00275 solar masses | Convectively unstable; cold dense layer leaves the supported EOS and opacity regimes |
| Same center, efficient convection | 215,000 km | 0.598 solar masses | Almost all heat remains convective at the emitting top; opacity unsupported in the envelope |
| 1 keV, 10³⁴ m⁻³, radiative | 1.70 km | About 3.48 × 10¹⁷ kg | A strongly invalid continuation, not a newly discovered small reactor |
| Same center, efficient convection | 41,000 km | 0.421 solar masses | Degenerate interior does not cure the surface flux and opacity failures |
| 2 keV, 6 × 10³¹ m⁻³, efficient convection | 391,000 km | 2.12 solar masses | Same surface-conversion failure; gravity remains important |

For 1 keV and 10³² m⁻³, the consistent zero-conduction comparison changes the
radiative radius from about 12,700 to 18,940 km and the convective radius from
213,300 to 215,000 km. The compact mathematical branch therefore has not vanished
simply because degeneracy pressure was added. It still does not survive the full
validity checks.

![New formal radii versus central density, and ideal/nonideal comparisons at the same central state with conduction disabled in both.](../publication/figures/07-nonideal-equilibrium-sizes.png)

The grid covers 1 and 2 keV, ten densities from 10³⁰ to 10³⁴ m⁻³, and two transport
closures. It finds 13 radiative matches spanning about 1.70–119,000 km and 13
convective matches spanning about 41,000–391,000 km. These are **sampled ranges**,
not viable size ranges or universal bounds. Fourteen cases reach a numerical
stopping condition without a match. The radius cap is 10¹² m.

Additional [branch refinement](../analysis/nonideal/results/branch-transition.json)
near a 2 keV central density of 4.797 × 10³¹ m⁻³ reaches stellar-scale radii
around 700,000 km. Such cases can stay within the implemented EOS and opacity
checks yet still deliver overwhelmingly nonradiative flux to their exposed top.
The transition location is sensitive to integration accuracy; its many printed
digits and the coarse scan endpoints must not be read as physical precision.

## An explicit atmosphere instead of a blackbody endpoint

The spherical interior still solves mass, hydrostatic balance and nuclear
luminosity. Its total pressure is P = Pm + aT⁴/3. The adiabatic gradient is now
derived from **total material-plus-radiation entropy**, rather than the ideal-gas
formula. Nuclear heating retains the conditional equilibrium pp-I credit and
the original low-energy pp reactivity. Composition evolution and dense-plasma
nuclear screening are not solved. Density divided by proton mass approximates
the hydrogen-nucleus density; cool-envelope burning is not an accepted new fuel
regime.

The atmosphere uses optical depth τ increasing inward, with τ = 0 at its exposed
top. At a trial fit to the interior, it takes the local gravity g and total
outward flux F as constant across a thin plane-parallel layer. It integrates
temperature, material pressure, thickness and mass column from τfit to zero:

\[
\frac{dP}{d\tau}=\frac{g}{\kappa_R},\qquad
\frac{dP_m}{d\tau}=\frac{g}{\kappa_R}-\frac{4aT^3}{3}\frac{dT}{d\tau},
\qquad \left|\frac{dz}{d\tau}\right|=\frac{1}{\kappa_R\rho}.
\]

With radiation alone,

\[
\left(\frac{dT}{d\tau}\right)_{rad}=\frac{3F}{16\sigma T^3}.
\]

The efficient-convection option limits this to
∇ad T g/(P κR), when smaller, and explicitly records the residual convective
flux. This is the same limiting closure as the interior, not a finite-efficiency
mixing-length atmosphere. The atmosphere has no added heating and no artificial
conversion of convective energy into photons at its last point.

The gray Eddington no-incoming-radiation top condition is

\[
T(0)^4=\frac{F}{2\sigma}.
\]

In a radiative layer this gives T⁴ = (3F/4σ)(τ + 2/3); T = Teff occurs at τ = 2/3,
not at τ = 0. The code checks this analytic solution, its pressure gradient
including radiation force, and its geometric depth.

The shooting calculation changes the interior fit position until the top
temperature condition matches. A **separate** check requires Frad/F > 0.99 at
the exposed boundary. It also checks interior/atmosphere transport continuity,
EOS and opacity domains, convective stability of radiative branches, and that
the atmosphere is small in both radius and mass. These checks prevent matching
a temperature from concealing an unclosed heat flux.

## What the surface calculation reveals

![Temperature and radiative flux through the gray atmosphere for radiative and efficient-convective continuations; the convective top radiates only a tiny fraction of the required power.](../publication/figures/08-radiating-surface-test.png)

At 1 keV and 10³² m⁻³, the convective continuation radiates only about
**2.7 × 10⁻⁹ of the required flux** at its top. The scalar boundary equation can
still be matched, but it is not a self-sustaining emitting solution. Perfect
particle confinement does not close that missing energy-transfer mechanism.

The radiative branch does carry the heat in photons within its imposed closure.
However, it is convectively unstable and enters unsupported cold dense matter
and opacity. Its calculated atmosphere becomes far thinner than a physical
continuum layer could justify. The retained tiny thickness is a diagnostic of
that invalid continuation, not a resolved microscopic reactor wall.

The gray calculation is a substantive improvement over a single blackbody
endpoint, but it is not a frequency-dependent non-LTE atmosphere. It does not
resolve separate matter and radiation temperatures, Compton redistribution,
line transfer, or a self-consistent magnetic sheath. A vanishing-convection
surface layer requires a finite-efficiency transport treatment; it cannot be
created by simply discarding the convective flux at the boundary.

## Sensitivity and verification

For the selected 1 keV, 10³² m⁻³ cases, changing τfit from 100 to 10 or 1,000 does
not rescue either branch. Tightening the interior tolerance by 100 times changes
the radiative radius by roughly 4 × 10⁻⁶ fractionally and the convective radius
by roughly 1.5 × 10⁻⁵. The failure classifications persist.

Multiplying opacity by 0.3 or 3 moves the radiative example to about 37,700 or
10,700 km. The efficient-convection radius changes very little. These are
sensitivity experiments, not an uncertainty distribution for the missing dense
opacity. Numerical refinement cannot supply the missing material physics.

Seven added tests cover the independently distributed T–ρ EOS table, pressure
inversion, ideal and degenerate limits, entropy derivatives with radiation,
opacity units/domains, the analytic gray atmosphere, independent mass/luminosity
integrals, and rejection of nonradiative surface flux. The ten original radial
tests remain available. Results contain code and input hashes; downloaded bulk
tables remain outside Git in an ignored reproducible cache.

## What can now be claimed

The added EOS changes compact radii but leaves formal compact continuations.
The conclusion supported by this run is that **none of the examined compact candidates is
validated by adding a nonideal EOS and checking its radiating atmosphere**.

A credible minimum still needs supported dense-envelope opacity and electron
conductivity, a finite-efficiency convective surface treatment, thermal stability,
time-dependent nuclear composition, and confinement/engineering limits. The
current search is restricted to the stated central temperatures and densities;
neither an optimization over all states nor a nonexistence proof is claimed.
