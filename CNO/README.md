# Fusion-Driven Implosions: the Roman Design

[← Repository overview](../README.md)

This folder contains the second attempt in the Giant Fusion series: using
ordinary hydrogen as the main fuel of an enormous civilian power plant in space.
It followed the long-tube magnetic reactor study, but took a different approach.

I ruled out the earlier magnetic designs for this purpose because of optically
thin radiative cooling: hard radiation escapes before the plasma can reabsorb
it, preventing self-sustaining ignition in the proton-burning conditions I was
considering. That choice was mine, not an AI recommendation.

The alternative was a sequence of implosions driven by other fusion reactions.
After each stage, the reaction products would be recovered and reprocessed for
the next stage. The resulting carbon–nitrogen–oxygen (CNO) fuel cycle is called
the **Roman design**. Its goal is a net surplus of neutrons that can be captured
in ordinary hydrogen to make deuterium, after accounting for fuel used to drive
the implosions.

The prospects are very dim: the fuel-ball radius may need to exceed 500 km,
and even that is not an established working size. The models did not demonstrate
the required compression. Detailed results below describe particular assumptions
and stages, not a proven reactor size.

The published posts are
[Is Power from Pure-Proton Fusion Possible?](https://alanse.medium.com/is-power-from-pure-proton-fusion-possible-1986bc28c013)
and [My Disposition on Implosion Hydrogen Fusion](https://alanse.medium.com/my-disposition-on-implosion-hydrogen-fusion-bb4991df74a8).
The next attempt, [magnetic picket-fence confinement](../surface-magnetic/README.md),
has its own folder.

## How the fuel cycle works

Carbon, nitrogen, and oxygen nuclei circulate through a chain of reactions.
Ordinary protons are added along the way. One special reaction releases a
neutron, which is intended to leave the hot fusion fuel and be captured by
ordinary hydrogen:

$$
n+p\rightarrow D+\gamma.
$$

That is how the system hopes to manufacture deuterium. The difficult part is
that the C/N/O reactions need violent, short-lived compression, while D-T used
to start or assist those events can consume the resource we are trying to
make. A useful design must therefore close the C/N/O catalyst inventory, N15
driver inventory, D and T ledgers, neutron destinations, and recovery process—not
merely release fusion energy.

## Modeled architecture: the Roman five-chamber cycle

The modeled architecture is specified in [ROMAN_REFACTOR.md](ROMAN_REFACTOR.md).
It uses five distinct central fuel chemistries:

1. **Caesar:** C12(p,gamma)N13, followed by recovered N13 decay to C13.
2. **Constantine:** C13(alpha,n)O16, with no protons in the central fuel; its
   neutron must be exported to physically separate ordinary hydrogen.
3. **Aurelian:** O16(p,gamma)F17, followed by recovered F17 decay to O17.
4. **Scipio:** O17(p,alpha)N14, followed by alpha-ash removal.
5. **Diocletian:** N14(p,gamma)O15, followed by recovered O15 decay to N15.

The N15 then burns with protons in distributed **Trajan mantles** around the
central targets:

$$
{}^{15}N+p\rightarrow{}^{12}C+\alpha+4.966\ \mathrm{MeV}.
$$

Trajan is both an external fusion driver and the terminal reaction returning
the catalyst to C12. It is not a sixth central chamber.

The five chambers are deliberately separate. In particular, Constantine is
kept proton-free so its C13 reaches the neutron-producing alpha reaction, and
its neutron is not casually equated with one recovered D inside a hot plasma.
Scipio and Diocletian are also separated so the slow N14 capture does not carry
the preceding alpha ash.

## Status of the preserved CNO study

The work progressed beyond the initial refactor. The [workbook sequence](analysis/notebooks/roman/README.md)
and [progress report](ROMAN_PROGRESS_2026-09-12.md) record conditional material
closure and target/chamber estimates. Those results depend on compression and
transport assumptions that have not been physically established.

The subsequent [mechanical simulations](analysis/results/roman-simulation/README.md)
failed to provide the required compression. The three-shell case reached 22.98-fold
mean density compression, compared with 23.75 for the simpler flyer; the target
workbook had assumed approximately millionfold compression. The
[closed conclusion](ROMAN_PROGRESS_2026-09-12.md#closed-conclusion) freezes that
compression branch. Its radius corrections are conditional failure estimates,
not an accepted reference plant.

The unpublished [picket-fence follow-up](../surface-magnetic/publication/blog-draft.md)
explores a magnetic boundary and direct proton–proton burning. This CNO workspace
preserves the calculations behind the earlier posts. Read its documents in this order:

1. [Architecture contract](ROMAN_REFACTOR.md) and [design rationale](ROMAN_DEVELOPMENT.md).
2. [Progress and final compression conclusion](ROMAN_PROGRESS_2026-09-12.md).
3. [Workbooks](analysis/notebooks/roman/README.md) and [simulation results](analysis/results/roman-simulation/README.md).
4. [Outstanding program](ROMAN_TODO.md) and [simulation handoff](ROMAN_SIMULATION_HANDOFF.md), which describe unfinished work, not accepted results.

[Repository overview](../README.md) · [Analysis workspace](analysis/README.md) · [Library API](analysis/LIBRARY.md)

## Reusable numerical library

The historical code has been retained and formalized as the installable
`giant-fusion-cno` package, imported in Python as `cno_sweep`. It supplies:

- finite-temperature electron EOS and zero-dimensional implosion tools;
- finite fuel-depletion and coupled reaction-rate integration;
- reaction-flow, charge, baryon, D, T, and neutron bookkeeping;
- pinned JINA REACLIB rate subsets;
- pinned ENDF/B-VIII.0 neutron cross sections for light CNO-system nuclides;
- reduced neutron slowing, capture, leakage, and energy-deposition tools;
- N15+p driver and tamper-pressure primitives.

Install and test it with:

```bash
python3 -m venv .env
.env/bin/python -m pip install --editable 'analysis[notebook]'
.env/bin/python -m unittest discover -s analysis/tests -v
```

Architecture-specific historical modules remain available for reproducibility,
but they are not Roman defaults.

## Archives

Earlier model families and their exact reference inputs/results are under
[`analysis/archive/`](analysis/archive/). The immediately preceding
three-implosion N15 reference is frozen in
[`n15-complete-layered-v0.5`](analysis/archive/n15-complete-layered-v0.5/README.md).
Its results are not carried into the Roman mainline.

## Model provenance and supervision

The pre-Roman numerical implementation and audits were produced by OpenAI
Codex, based on GPT-5, under supervision of the human project lead and GPT-5.6
Sol (web), high reasoning effort. The Roman architecture was developed in a
separate human/agent review and is adopted here as the controlling design
document. Numerical claims must remain reproducible from versioned inputs and
must never be accepted on model or author authority alone.

## Navigation

- [Roman refactor](ROMAN_REFACTOR.md)
- [Fuel-cycle documentation](fuel-cycle/README.md)
- [Implosion physics](implosion/README.md)
- [Reaction records](reactions/README.md)
- [Source provenance](sources/README.md)
- [Original computational briefs](SEED.md) and [SEED2.md](SEED2.md)

The [optional Ne-20 side branch](Ne_side.md) remains noncanonical and is not part of the main cycle.

The separate [early Codex work package](codex-gpt-5/README.md) and its
[wrap-up](codex-gpt-5/FINAL_WRAPUP.md) are historical audits, not the Roman reference.
