# Source Ledger

[← Study overview](../README.md) · [Analytical use](feasibility.md)

Checked on 4 December 2026. Original references remain in the verbatim
[handoff](HANDOFF.md). Access level matters: a verified abstract is not a
completed review of the full experiment. No paper here establishes a working
proton-fusion reactor of the proposed kind.

## Sources used in this first pass

| Source | Material checked | Use and limit |
|---|---|---|
| [Acharya et al., Solar Fusion III, 2025](https://arxiv.org/html/2405.06470v3) | Full-text §§III.4.4–III.5 and review context; journal identity confirmed as RMP 97, 035002 | S11 normalization and low-energy derivatives. No high-temperature extrapolation is accepted. |
| [Bahcall, The luminosity constraint on solar neutrino fluxes, 2002](https://www.sns.ias.edu/~jnb/Papers/Preprints/Luminosity/paper.pdf) | Table I and §II | Identical-particle counting, equilibrium chain accounting and rounded pp-I heat credit after neutrinos. |
| [Beresnyak, NRL Plasma Formulary, 2023](https://homepage.physics.uiowa.edu/~ghowes/teach/phys4731/resources/NRL_Plasma_Formulary_2023.pdf) | Primary NRL document hosted by an academic mirror | Classical plasma scales, collisions, nonrelativistic bremsstrahlung; convert cgs/eV conventions explicitly. |
| [M. C. Miller, Bremsstrahlung lecture](https://pages.astro.umd.edu/~mcmiller/teaching/astr601f02/lecture15.pdf) | Author's teaching notes, free-free absorption expression | Frequency-dependent classical absorption; gff = 1 is a screen, not precision opacity data. |
| [Tuck, A New Plasma Confinement Geometry, 1960](https://www.nature.com/articles/187863a0) | Publisher metadata and abstract | Field-free-core motivation and cusp-loss concern; do not reuse its historical judgments as modern fuel limits. |
| [Sadowski, Plasma containment in a spherical multipole magnetic trap, 1970](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/abs/plasma-containment-in-a-spherical-multipole-magnetic-trap/B0B8BBD596D9B66ADD0D37FB41E43324) | Publisher abstract and original journal date | Spherical multipoles with point cusps. The page's 2009 online date is not the original publication year. |
| [Roth, Alternative Approaches to Plasma Confinement, NASA TM X-73793, 1977](https://ntrs.nasa.gov/api/citations/19770027056/downloads/19770027056.pdf) | KAKTUS–SURMAC discussion, printed pp. 23–24, references 38–42 | Historical geometry and a path to original scaling literature. |
| [Spence, Reuter and Forest, A Spherical Plasma Dynamo Experiment, 2009](https://arxiv.org/abs/0901.3406) | Abstract and author-paper geometry description | A proposal with MHD simulations, not by itself an experimental fusion demonstration. This corrects an overly broad reading of the handoff. |
| [Park et al., High Energy Electron Confinement in a Magnetic Cusp Configuration](https://arxiv.org/abs/1406.0133) | Author abstract; [2015 journal record](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.5.021024) | Improved energetic-electron confinement is not established thermal-proton confinement or plasma energy gain. |
| [Sporer, A comparison of cusp and mirror topologies, 2026](https://doi.org/10.1017/S0022377826101937) | Full-text loss model, conclusions and spherical-multipole appendix | Confinement objections must be carried into this study, not dismissed because the sphere is large. |

## Reading the modern confinement objection

Sporer's equations 3.1–3.2 relate total confinement to open-field loss time and
the ratio of core radius to scrape-off-layer thickness. The modeled layer has
an ion-orbit-scale floor absent additional effects. The conclusions discuss
ambipolar narrowing, enhanced orbital confinement, or restored adiabatic
confinement as possible escapes from otherwise poor gain. The numerical example
uses D–T parameters; Appendix A examines the 32-point spherical multipole.

Our inference is that the loss mechanism survives a change of fuel or radius,
while the numerical gain target must be recalculated. A fixed-pitch surface
also adds cusps as R². Neither a conventional D–T example nor an assumed constant
loss coefficient proves the astronomical proton case impossible or possible.
A global topology and kinetic model are still needed.

## Historical follow-up

NASA reference 42 identifies **N. Hershkowitz and J. M. Dawson, Fusion Reactor
with Picket Fence Walls, Nuclear Fusion 16 (1976), 639–642**. Obtain and check
that original paper before using its reactor scaling. Some search metadata
mismatches this title to unrelated authors and pages; the NASA bibliography is
the current provenance, not a verified full-text numerical input.

Also retrieve NASA references 40–41: Leung, Hershkowitz and MacKenzie,
*Plasma Confinement by Localized Cusps*, Physics of Fluids 19 (1976), 1045–1053;
and Leung et al., *Plasma Confinement by Permanent Magnet Boundaries*, Physics
Letters 57A (1976), 145–147.

The remaining handoff references are a reading queue, not sources of accepted
coefficients in the present code:

- [Sadowski 1967](https://doi.org/10.1016/0375-9601(67)90480-X): original spherical multipole geometry.
- [Limpaecher and MacKenzie 1973](https://doi.org/10.1063/1.1686231): large uniform collisionless plasma with multipole boundaries.
- [Haines 1977](https://doi.org/10.1088/0029-5515/17/4/015): cusp-loss widths, sheath models and their competing definitions.
- [Wong et al. 1983](https://doi.org/10.1016/0167-5087(83)90238-7): SURMAC measurements and null-region losses.

## Data policy

Pin version, units, temperature/energy range and provenance before adding a rate
or opacity table. Published S-factor input is not a license to extrapolate it.
Nuclear-photon deposition, neutrino losses and chain-equilibrium assumptions
must be recorded separately. A detailed transport model will need consistent
emission and absorption coefficients satisfying detailed balance, plus scattering
redistribution; the present independent diagnostic formulas do not supply that.

## Additional use in the radial model

The [Princeton radiative-transfer notes](https://www.astro.princeton.edu/~gk/A403/radtrans.pdf)
supply the LTE, Rosseland diffusion and gray-boundary framework. The radial code
integrates the monochromatic free-free plus Thomson extinction harmonically; it
does not sum separately averaged opacity coefficients. The NRL classical
transport relations motivate the Spitzer electron conductivity.

Solar Fusion III §V.2 also supplies the ³He+³He polynomial for a local fixed-state
intermediate build-up clock. The efficient-convection gradient follows the
ideal monatomic-gas plus radiation EOS. The free-streaming conductive cap,
opacity-factor sensitivity and validity thresholds are explicit model choices.
See [the radial report](radial-equilibrium.md) for their application and limits.

## Nonideal EOS and atmosphere extension

- [Chabrier, Mazevet and Soubiran, 2019](https://arxiv.org/abs/1902.01852): pure-H nonideal EOS and its physical domains. Full-text table definitions and units checked. The pure-H `TABLE_H_TP_v1` and independent T–ρ table are taken from the [authors' 2021 archive](https://perso.ens-lyon.fr/gilles.chabrier/DirEOS/); the mixture-only `TABLE_H_TP_effective` is explicitly excluded.
- [OPAL GN93hz data distributed with MPI-AMRVAC](https://raw.githubusercontent.com/amrvac/amrvac/master/src/tables/OPAL_tables/GN93hz): pure-H table 115; logarithmic opacity in cm²/g, log T and log R = log[ρ/(T/10⁶ K)³] with density in g/cm³. Header and missing-value convention checked. [AMRVAC format documentation](https://amrvac.org/md_src_2tables_2OPAL__tables_2README.html) provides implementation context. No solar-metal mixture is substituted for pure hydrogen.
- [Princeton radiative-transfer notes](https://www.astro.princeton.edu/~gk/A403/radtrans.pdf): gray Eddington atmosphere and no-incoming-radiation relation. The new integration is checked against the analytic gray temperature and pressure profiles; it is not non-LTE spectral transport.

The [data manifest](../analysis/nonideal/data-manifest.json) pins the exact downloaded
bytes. Unsupported EOS/opacity continuations are flagged. Dense-electron
conductivity and a finite-efficiency convective surface closure remain absent.

## Magnetic-fence illustrations

The periodic-wire field is an original Biot–Savart sum, independently checked
numerically. The 3D E = 0 orbits use a symmetric Boris rotation, with checks
against a uniform-field orbit and conserved canonical momentum. The
[Princeton particle-in-cell exercise](https://www.astro.princeton.edu/~anatoly/PICHW2016.html)
provides a primary teaching reference for Boris orbit checks.

Sporer §§2–3 were revisited for the distinction between field topology, transition
layer width and parallel escape time. The displayed line/point aperture scalings
are explicitly geometric examples, not loss coefficients imported from that
paper. See the [fence analysis](picket-fence.md) for the assumptions and omissions.
