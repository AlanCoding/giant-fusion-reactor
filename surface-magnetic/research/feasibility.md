# First Feasibility Screen

[← Study overview](../README.md) · [Sources](sources.md) · [Next calculations](roadmap.md)

This is a bounded analytical screen, not an equilibrium solution. The numerical
window is pure, fully ionized hydrogen with equal ion and electron temperatures,
0.5 ≤ kT ≤ 2 keV, and no nuclear screening. Two density examples are 10²⁰ and
10²⁶ protons m⁻³. Photon scales use one frequency, hν = kT. These choices expose
constraints without pretending to optimize reactor size.

## Nuclear heating and the first rejection

For identical protons, the initiation rate is

\[
r_{pp}=\tfrac12 n_p^2\langle\sigma v\rangle_{pp}.
\]

The implemented nonresonant Maxwellian integral is

\[
\langle\sigma v\rangle=\sqrt{\frac8{\pi\mu}}(kT)^{-3/2}
\int_0^\infty S(E)\exp[-E/(kT)-\sqrt{E_G/E}]\,dE,
\quad E_G=2\mu c^2(\pi\alpha)^2,\quad\mu=m_p/2.
\]

[Solar Fusion III](https://arxiv.org/html/2405.06470v3), §III.4.4–III.5,
gives S(0) = 4.09 × 10⁻²⁵ MeV barn and recommended χEFT derivative ratios
10.83 MeV⁻¹ and 313.72 MeV⁻². We use a second-order expansion with the required
factor of 1/2 multiplying the second derivative. The quoted 1.5% S(0)
uncertainty is not an uncertainty estimate for this entire reactor model.

The integral is evaluated in dimensionless E/kT. A diagnostic reports the
fraction above 30 keV, where the low-energy fit should not be casually extended.
It is below 0.2% throughout the chosen window. Higher-temperature calls fail
explicitly instead of extrapolating this polynomial into a new regime.

In an equilibrium pp-I chain, two initiating pp reactions are required per
helium nucleus. Using a rounded 26.20 MeV deposited per completed chain after
neutrino escape gives the **conditional heating credit**

\[
p_{pp,I}=\tfrac14 n_p^2\langle\sigma v\rangle_{pp}Q_{I,dep}.
\]

The 26.20 MeV convention comes from approximately 26.73 MeV total minus two
mean pp-neutrino energies of approximately 0.267 MeV; it includes positron
annihilation. [Bahcall’s luminosity accounting](https://www.sns.ias.edu/~jnb/Papers/Preprints/Luminosity/paper.pdf),
Table I and §II, gives 13.0987 MeV per pp neutrino under its equilibrium convention,
or approximately 26.20 MeV per pp-I chain. It assumes downstream reactions complete and all non-neutrino
energy is retained. In an optically thin plasma, this overcredits escaping
nuclear photons and therefore favors fusion in the comparison below.
It is not a universal power bound for all pp-chain branches or transient fuels.

The NRL nonrelativistic hydrogen bremsstrahlung expression becomes, in SI,

\[
p_{ff}=1.69\times10^{-38}n_e n_p\sqrt{T_e[\mathrm{eV}]}\ \mathrm{W\,m^{-3}}.
\]

At 1 keV and n = 10²⁰ m⁻³ the calculated reactivity is
4.70 × 10⁻⁵⁰ m³/s. Conditional heating is 4.93 × 10⁻²² W/m³, whereas thin
bremsstrahlung is 5.34 × 10³ W/m³: a ratio of 1.08 × 10²⁵.
Both terms scale as n². The entire 0.5–2 keV screen has a volumetric deficit;
increasing radius cannot fix it while the thin assumptions remain valid.
These are calculated results, not a published reactor prediction.

This does **not** prove a no-go theorem for all temperatures. Extending the
nuclear data, relativistic emission, screening, and composition is a separate gate.

## Startup and intermediate nuclei

A chain-equilibrium heating coefficient is not a startup model. With rapid D+p
capture and only pp-I termination, an illustrative helium-3 inventory equation is

\[
\dot n_3\simeq r_{pp}-n_3^2\langle\sigma v\rangle_{33}.
\]

It gives n₃,eq ≈ √(rpp/〈σv〉₃₃) and a local relaxation time
[2√(rpp〈σv〉₃₃)]⁻¹. A real network must include D, ³He, ⁴He, pp-II/III branches,
pep, removal and residence times. No equilibrium timescale is claimed here.
At the low-density example, the proton pp-initiation clock is 6.75 × 10²¹ years;
it is 6.75 × 10¹⁵ years at n = 10²⁶ m⁻³. The ideal matter-energy inventory divided
by conditional fusion heating is 3.09 × 10¹⁸ and 3.09 × 10¹² years respectively.
These are inventory/reaction clocks, not forecasts of plant startup; external
heating could be faster, but its energy and photon inventory must be paid for.

## Pressure and particle scales

For the gas alone,

\[
p_g=2nkT,\quad B_{edge}=\sqrt{2\mu_0p_g},\quad
\rho_p=\frac{\sqrt{2m_pkT}}{eB_{edge}},\quad U_g=3nkTV.
\]

| Quantity at 1 keV | n = 10²⁰ m⁻³ | n = 10²⁶ m⁻³ |
|---|---:|---:|
| Gas pressure | 3.20 × 10⁴ Pa | 3.20 × 10¹⁰ Pa |
| Gas-pressure boundary field | 0.284 T | 284 T |
| Proton thermal gyroradius | 1.61 cm | 16.1 μm |
| Electron Debye length | 23.5 μm | 23.5 nm |
| Estimated ion collision path | 174 m | 0.298 mm |

The collision diagnostic uses the NRL hydrogen ion collision time, a classical
ion Coulomb logarithm with an ion quantum impact-parameter cutoff, and thermal speed
√(2kT/mp). R much greater than a collision path is a necessary bulk condition,
not sufficient proof of ion–electron equilibration or acceptable confinement.
The script records coupling, electron degeneracy, and kT/(mec²); the two
examples are weakly coupled, nondegenerate and nonrelativistic.

Magnetic pressure balance alone says nothing about cusp leakage. Cell pitch
must be compared with orbit, inertial, Debye, gradient and collision scales.
Fixed pitch implies approximately 4πR²/ℓ² cells, so adding volume also adds cusps.
A periodic vacuum-field harmonic decays approximately as exp(−2πx/ℓ), supporting
local penetration lengths; this is not a proof of a stable global plasma boundary.

## Scattering and thermalization are different radii

Thomson scattering gives τs = nσT R. For true absorption we use the classical
free-free coefficient from [Miller's radiation notes](https://pages.astro.umd.edu/~mcmiller/teaching/astr601f02/lecture15.pdf):

\[
\alpha_{ff,\nu}=3.7\times10^8 T_K^{-1/2} n_{e,cm^{-3}}n_{i,cm^{-3}}
\nu^{-3}(1-e^{-h\nu/kT})g_{ff}\quad[\mathrm{cm^{-1}}].
\]

Here gff = 1. Conversion to m⁻¹ is explicit in the code. Define the diagnostic
τeff = R√[3αff(αff + nσT)]. This diffusion-inspired effective-depth estimate is
not a transport solution, especially near unit optical depth. Evaluate several
frequencies and include Compton energy redistribution before assigning a photon
escape rate. The bolometric NRL emission approximation and unit monochromatic
Gaunt factor here are independent screens, not a detailed-balance transport closure.

| Radius diagnostic at 1 keV | n = 10²⁰ m⁻³ | n = 10²⁶ m⁻³ |
|---|---:|---:|
| τs = 1 | 150,000 km | 150 m |
| τeff = 1 at hν = kT | 3.21 billion km | 3.21 km |
| True absorption depth = 1 at hν = kT | 2.06 × 10¹⁴ km | 206 km |
| Uniform-sphere gravity pressure = gas pressure | 90.5 billion km | 90.5 million km |

None is an ignition radius. In particular, τeff near unity does not suppress an
optically thin cooling excess of 10²⁵ by itself. A nearly balanced radiation
field, a sustainable outward flux, and an actual temperature profile are required.
The large effective-depth example also has strong Compton redistribution, which
this monochromatic diagnostic deliberately does not solve.

If photons reach local thermal equilibrium at 1 keV, their pressure is
arad T⁴/3 = 4.57 × 10¹² Pa. This is 1.43 × 10⁸ times the gas pressure at n = 10²⁰
and 143 times it at n = 10²⁶. A radiation-support field inferred by converting
that pressure to B²/(2μ₀) would be approximately 3.39 kT. **This is conditional on
that pressure reaching the supported boundary.** A cool exterior, radial
transport and gravity may change how the load is carried. Never add an LTE
radiation pressure to a demonstrably optically thin example as if it were actual.

## Profiles and global equilibrium

Without gravity, bulk magnetic force, or a radiation-pressure gradient, static
gas pressure is approximately constant, so a cooler edge is denser: nT ≈ constant.
Its gas-pressure magnetic requirement does not fall. At fixed pressure an
illustrative thermal escape flux proportional to nkT√T decreases as √T, so a
cool edge could still help particle energy loss.

Once radiation is trapped, use total pressure and energy transport, schematically

\[
\frac{d(p_g+p_{rad})}{dr}=-\rho\frac{GM(r)}{r^2},\qquad
\frac{dL}{dr}=4\pi r^2p_{nuc,dep},\qquad
F_{rad}=-\frac{c}{3\kappa_R\rho}\frac{d(a_{rad}T^4)}{dr}.
\]

The last relation requires optically thick diffusion. Add electron/ion
conduction and, when applicable, convection; near the photosphere solve the
transport boundary condition. Escaping radiation is part of L, not an additional
volume loss subtracted a second time. Plasma edge temperature and external
radiator effective temperature are different variables. No cool-edge profile
has yet been demonstrated by this screen.

## Surface losses and size

For uniform, genuinely net volumetric heating g and boundary loss q,

\[
P_{net}=\frac{4\pi R^3}{3}g-4\pi R^2q,\qquad R>3q/g\quad(g>0).
\]

There is no finite solution at g ≤ 0 and q ≥ 0. For the opaque case, g and q
cannot be assigned independently of R, the radiation field and boundary recovery.
Retain q as a parameter, or q = ε nedge kTedge vth with a stated definition of ε;
do not treat ε as a measured universal cusp coefficient.

At fixed temperature, the hypothetical n → n/f and R → fR family preserves nR
and the simple volume-to-surface heating ratio. B scales as f⁻¹/²; gyroradii as
f¹/²; mass and stored matter energy as f²; gross fusion power as f. Thomson depth
stays constant, but absorption depth at a fixed photon energy falls as 1/f.
Gravity relative to gas pressure grows as f, so the similarity eventually fails.

## Gravity and structural mass

For a uniform-density sphere, hydrostatic self-gravity would require a central
pressure increment Δpg = 2πGρ²R²/3. Equating it to 2nkT gives the table's gravity
marker. Crossing it invalidates the uniform, nongravitating model; it does not
prove stability or rule out a gravitating alternative.

Even if magnetic energy UB ≈ 4πR²δ B²/(2μ₀) scales with area at fixed δ, supporting
pressure need not. An ideal thin spherical tensile shell has

\[
t=\frac{pR}{2\sigma_{allow}},\qquad
M_{shell}=\frac{2\pi\rho_{solid}pR^3}{\sigma_{allow}}.
\]

This illustrative static membrane model ignores magnet forces, apertures,
thermal damage, creep and gravity. It shows why area scaling for magnetic energy
cannot be transferred to total construction mass without a support design.

## What has and has not been answered

The thin, low-temperature regime fails the heating gate. Scattering,
frequency-specific thermalization, gas-pressure fields and gravity markers are
calculable. A self-consistent cool edge, usable cusp confinement, net electricity,
and any finite minimum viable radius remain unestablished. No claimed optimum
is taken from the edge of this intentionally restricted parameter range.
