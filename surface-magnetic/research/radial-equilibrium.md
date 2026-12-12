# First Radial Thermal Equilibrium Results

[← Study overview](../README.md) · [Run the model](../analysis/radial/README.md) · [Result cards](../analysis/radial/results/README.md)

This report preserves the first ideal-EOS calculation. See the
[nonideal EOS and explicit atmosphere follow-up](nonideal-surface.md) for the
latest surface test and the remaining limits on compact solutions.

**The optimistic model has formal self-heating steady states, but it has not
established a physically credible reactor or minimum radius.** A bounded scan
finds 68 radiating-boundary matches in 120 cases. All have outstanding physical
qualifications. Smaller mathematical roots develop nonclassical dense envelopes;
allowing efficient convection produces much larger, gravity-supported objects.

These are calculated results from `radial-gray-v1`, not published reactor
predictions. Here “self-heating” means nuclear heating alone balances the imposed
surface luminosity in a stationary model. It does not mean demonstrated startup,
thermal stability, adequate cusp confinement, or net electricity.

## What was built

The model integrates a spherical, nearly field-free hydrogen interior from its
center to an ideal radiating boundary. It simultaneously evolves enclosed mass,
nuclear luminosity, gas pressure and temperature. Radiation pressure participates
in hydrostatic balance. Electron conduction and frequency-averaged photon
diffusion carry heat; a second calculation permits an optimistic efficient
convection limit wherever the diffusive profile is convectively unstable.

Assumptions deliberately favorable to the proposal are zero particle leakage,
no magnet or refrigeration power, complete deposition of non-neutrino nuclear
energy, and a boundary that can turn arriving heat into escaping photons.
There is **no external heating** in the luminosity equation. No CNO network,
implosion assumption, or hot beam is imported.

## Representative solutions

All entries below are **formal roots with validity flags**, not viable designs.
R is the radius of the plasma, not its diameter.

| Central state and transport | Radius | Mass | Nuclear luminosity | Gas-pressure field at the boundary | Main qualification |
|---|---:|---:|---:|---:|---|
| 2 keV, 4.5 × 10³¹ m⁻³; radiation and conduction | 178,000 km | 0.714 solar masses | 8.98 × 10²⁷ W | 162,000 T | Convectively unstable; dense, degenerate, strongly coupled edge |
| Same center; efficient convection allowed | 451,000 km | 2.43 solar masses | 1.26 × 10²⁸ W | 32.7 T | Gravity-supported; cool-envelope physics and surface transport unresolved |
| 1 keV, 10³² m⁻³; radiation and conduction | 12,800 km | 8.64 × 10⁻⁴ solar masses | 2.92 × 10²⁴ W | 280,000 T | Degeneracy already matters in the center; edge is much worse |
| Same center; efficient convection allowed | 213,000 km | 0.572 solar masses | 3.70 × 10²⁶ W | 43.7 T | Degenerate center and nonideal envelope |
| 1 keV, 10³⁴ m⁻³; radiation and conduction | 15.6 km | 4.54 × 10²⁰ kg | 3.14 × 10¹⁹ W | 2.84 million T | Strongly invalid classical EOS; illustrates a false minimum |

The 451,000 km case has a 23.2-million-K center and a formal 17,200 K edge.
Gravity supplies over 99.99% of its center-to-boundary pressure difference.
Its surface luminosity corresponds to about **4.9 GW/m²** of radiant flux,
which has not been engineered into a cooling or power-conversion system.
Its modest edge field does not imply that magnets are supporting the bulk
object: the bulk is effectively an artificial star.

![Formal equilibrium radii versus central density for 1 and 2 keV centers, with radiative and efficient-convection branches distinguished and central degeneracy highlighted.](../publication/figures/05-radial-equilibrium-sizes.png)

The coarse scan covers central temperatures 0.5, 1, 1.5 and 2 keV and 15 central
densities from 10²⁰ to 10³⁴ m⁻³. It finds 36 radiative/conductive roots with
sampled radii about **13.5–195,000 km**, and 32 efficient-convection roots at
**15,000–451,000 km**. Those ranges describe this grid only. The small endpoints
are outside the classical model and occur at the chosen high-density edge.
They are not lower bounds.

A separate refinement near the 2 keV convective branch transition finds another
formal root near **645,000 km**, with central density about 4.237 × 10³¹ m⁻³.
This demonstrates why the coarse upper endpoint is not a physical upper bound
either. The transition is a shooting-model feature, not a minimum reactor size.

Of the 52 unmatched grid cases, 32 reach the radius cap, 16 reach the gas-pressure
floor, and four reach the temperature floor. “Unmatched” means no matching
boundary was found before that stopping condition; it is not a general
nonexistence proof. In particular, dilute LTE continuations can become invalid
well before reaching the cap.

## Governing equations

For a fully ionized ideal hydrogen gas with n protons per cubic meter,

\[
\rho=m_p n,\qquad P_g=2nkT,\qquad P_r=\frac{aT^4}{3},\qquad P=P_g+P_r.
\]

The mass, force and nuclear-energy equations are

\[
\frac{dM}{dr}=4\pi r^2\rho,\qquad
\frac{dP}{dr}=-\rho\frac{GM}{r^2},\qquad
\frac{dL}{dr}=4\pi r^2q_{nuc}.
\]

The gravity-free comparison sets dP/dr = 0 and separately checks whether its
omitted gravitational pressure would be important. Nuclear heating is

\[
q_{nuc}=\frac{n^2\langle\sigma v\rangle_{pp}}{4}\,(26.20\ \mathrm{MeV}).
\]

This credits two identical-particle pp initiations per completed pp-I chain,
including downstream reactions and excluding neutrino energy. The nuclear
integral uses the [Solar Fusion III low-energy inputs](https://arxiv.org/html/2405.06470v3).
The earlier 0.5–2 keV formula is extended to *lower* temperatures to follow
cooling envelopes, with logarithmic quadrature that avoids underflow. Central
temperatures above 2 keV are rejected; no higher-energy extrapolation is used.

For radiative diffusion,

\[
F_r=-K_r\frac{dT}{dr},\qquad
K_r=\frac{16\sigma_{SB}T^3}{3\alpha_R}.
\]

Here αR is extinction per meter, not opacity per unit mass. The Rosseland mean
is calculated as the weighted harmonic mean of **the sum** of monochromatic
free-free absorption and Thomson scattering:

\[
\alpha_R^{-1}=
\frac{\int_0^\infty w(x)[\alpha_{ff}(x)+n\sigma_T]^{-1}\,dx}
{\int_0^\infty w(x)\,dx},\quad
w(x)=\frac{x^4e^{-x}}{(1-e^{-x})^2},\quad x=\frac{h\nu}{kT}.
\]

This is not obtained by adding separately averaged opacity coefficients.
The free-free formula uses gff = 1 and the coefficient in
[Miller's radiation notes](https://pages.astro.umd.edu/~mcmiller/teaching/astr601f02/lecture15.pdf).
The transport and gray-atmosphere relations follow the
[Princeton radiative-transfer notes](https://www.astro.princeton.edu/~gk/A403/radtrans.pdf).
For this precise monochromatic choice, the pure-free-free Rosseland coefficient
is 2.0812 × 10⁻³⁵ n² T⁻⁷ᐟ² m⁻¹, with n in m⁻³ and T in kelvin. Its analytical
integral is tested; a rounded mean-opacity formula with a different Gaunt
convention need not have the same coefficient.

Electron conduction uses the hydrogen Spitzer form,
Kc = 1.84 × 10⁻¹⁰ T⁵ᐟ²/lnΛ W m⁻¹ K⁻¹, consistent with classical transport in
the [NRL Formulary](https://homepage.physics.uiowa.edu/~ghowes/teach/phys4731/resources/NRL_Plasma_Formulary_2023.pdf).
A chosen free-streaming cap, 0.3 nkT√(2kT/me), prevents unbounded classical heat
flux. Its coefficient is a modeling choice, not an experimentally established
boundary performance. Low Coulomb logarithms are flagged rather than legitimized
by the numerical floor used for continuation. Ion conduction is omitted in this
first optimistic screen.

Without convection, solve F = L/(4πr²) = Fr + Fc for the temperature gradient.
With efficient convection, limit its magnitude to the adiabatic gradient when
that carries less diffusive flux than required. Convection carries the remainder.
For gas-pressure fraction β = Pg/P,

\[
\nabla_{ad}=\frac{8-6\beta}{32-24\beta-3\beta^2}.
\]

This is an efficient-convection limit, not a resolved turbulent calculation or
mixing-length model. The script checks its required flux against ρcs³ but does
not claim that a subsonic capacity estimate proves the convection exists.

## The boundary is a substantive assumption

The center is regular: M = L = 0, dT/dr = 0. Given central density and temperature,
the solver searches for a radius satisfying

\[
L(R)=4\pi R^2\sigma_{SB}T(R)^4.
\]

This is a gray effective radiating boundary with no incoming heat or radiation.
Its gas pressure is an output, converted to the characteristic field
Bgas = √(2μ₀Pg). The result card also records a total-pressure field proxy; it
must not be interpreted as magnetic reflection of photons.

**The boundary includes an unresolved thermalizing transition layer.** In the
convective solution, convection carries almost all the outward flux immediately
inside it. That energy must become radiation before leaving. In a compact
radiative/conductive solution, conduction can dominate the final thin layer.
The interior diffusion equations do not resolve that conversion or an actual
optically thin atmosphere. The code flags any matched surface receiving more
than 10% nonradiative heat. This prevents the blackbody boundary equation from
being mistaken for a demonstrated plasma photosphere.

Local emission is never subtracted again as a volumetric loss: internally
absorbed photons redistribute energy, and the surface luminosity is the net
escape term. LTE assumes matter and radiation are already equilibrated. Effective
optical-depth diagnostics in the burning region test that assumption crudely;
frequency redistribution, a separate radiation temperature, and non-LTE outer
transport are not solved.

## What the profiles show

![Temperature, density, enclosed luminosity, and heat-flux fractions for radiative and efficient-convection profiles with the same central state.](../publication/figures/06-radial-equilibrium-profiles.png)

The radiative/conductive branch keeps much of the volume hot and then cools
through a very thin, dense edge. Its density inversion is associated with a
convective instability. Continuing the ideal gas into that edge produces huge
electron degeneracy and strong coupling, which invalidate the calculation there.

Efficient convection permits a much broader temperature decline with density
falling outward. For the 451,000 km example, the classical degeneracy/coupling
screen remains satisfied to roughly 81% of the radius, enclosing more than
99.99% of the nuclear heating. That is useful evidence about the burning core,
but not validation of the envelope. This particular radial fraction excludes
the separate ionization warning: the elementary atomic Saha estimate is itself
unreliable in dense, pressure-ionized matter.

## Sensitivity and startup

At the selected 2 keV, 4.5 × 10³¹ m⁻³ convective center:

- Doubling opacity or turning off electron conduction leaves the approximately
  451,000 km efficient-convection solution essentially unchanged.
- Halving opacity removes the matched boundary at that central state before
  the stopping conditions. Increasing the central density to 6 × 10³¹ m⁻³
  restores a formal match near 390,000 km.
- Crediting only pp plus rapid D capture to ³He, about 6.67 MeV per pp initiation,
  likewise removes the selected match. At 6 × 10³¹ m⁻³ a formal prompt-heating
  solution appears near 390,000 km. This is still conditional on rapid D capture;
  it is not a complete startup calculation.

An added fixed-state ³He diagnostic uses the Solar Fusion III ³He+³He S-factor.
With rpp = n²〈σv〉pp/2,

\[
\dot n_3=r_{pp}-\langle\sigma v\rangle_{33}n_3^2,\qquad
n_3(t)=n_{3,eq}\tanh[t\sqrt{r_{pp}\langle\sigma v\rangle_{33}}].
\]

At the hot selected center it takes approximately **4,650 years** to reach 90%
of the equilibrium ³He-burning power at fixed density and temperature. The
outer part of the region supplying 90% of luminosity can require roughly
**500,000 years** by this local estimate. Convection would mix compositions,
which this local clock does not model. The estimated matter-plus-radiation
energy inventory divided by luminosity is about **3.7 million years**.
None of these is a demonstrated startup duration: external heating, seed
inventories, and a time-dependent composition/transport model would be needed.

## Numerical verification

Ten tests check the independent nuclear quadrature, interpolated rates,
Rosseland opacity limits and quadrature, gas/radiation adiabatic limits, an
analytic constant-heating/constant-conductivity sphere, the n = 3/2 Lane–Emden
polytrope, independent mass/energy/hydrostatic integrals, zero-gravity pressure
balance, stiff-edge convergence, and ³He kinetics with correct reaction counting.

The cold edge can be thinner than floating-point radial resolution. The solver
switches from log radius to log temperature there, keeping the surface energy
residual accurate without claiming a resolved microscopic wall thickness.
For all 68 matched grid cases, the surface balance residual is below 10⁻¹² and
independent luminosity quadrature differs by less than 8 × 10⁻⁶. Tightening
integration tolerance by 100 times changes the selected convective radius by
less than 10⁻⁶ fractionally. Numerical precision does not remove closure errors.

## What is still needed for a credible size

No case passes every implemented diagnostic. Thresholds such as degeneracy
parameter 0.1, Coulomb coupling 0.1, and ionization fraction 0.99 are conservative
screening choices, not phase-transition boundaries. Crossing them asks for better
physics; it does not prove the proposed object impossible.

The next useful extension is a finite-temperature electron EOS and nonideal
hydrogen ionization/opacity, coupled to a resolved radiating transition layer.
It should determine whether the large convective solutions retain their radii
and whether any compact solutions survive the correction. A physical convection
closure, time-dependent stability, nuclear composition evolution, and eventual
cusp leakage must follow before promoting a steady thermal root to a reactor.

The present result supplies a concrete distinction: **formal nuclear-heated
radial equilibria exist, but the relatively classical burning-core example is
stellar in scale and relies on gravity. Compact mathematical solutions have
not survived the model-validity checks.** No field-limited, engineering-qualified,
or globally optimized minimum has been obtained, and the temperature search
has not been extended beyond the validated low-energy nuclear window.
