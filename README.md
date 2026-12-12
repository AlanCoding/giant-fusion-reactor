# Giant Fusion Research

Studies of very large fusion systems, including ways to use ordinary hydrogen
as the bulk fuel. These are exploratory calculations, not demonstrated reactors.

## Start here

| Study | What it asks | Present status |
|---|---|---|
| [Surface magnetic proton fusion](surface-magnetic/README.md) | Could a nearly field-free hydrogen sphere burn through the proton–proton chain inside a magnetic boundary? | New analytical feasibility study; no viable minimum radius established |
| [Artificial CNO fuel cycle](CNO/README.md) | Can staged reactions close the fuel ledger while producing deuterium from hydrogen? | Conditional workbook closure; tested implosion mechanisms failed to supply the assumed compression |
| [Original magnetic designs](design/original-design-review.md) | How might enormous deuterium-fueled linear or toroidal reactors scale? | Historical concept comparison and transport estimates |

For the new idea, read the [blog draft](surface-magnetic/publication/blog-draft.md),
then the [latest nonideal surface results](surface-magnetic/research/nonideal-surface.md)
and [magnetic-fence analysis](surface-magnetic/research/picket-fence.md).
The [original handoff](surface-magnetic/research/HANDOFF.md) is preserved verbatim.

## Earlier work and its limits

The CNO studies established useful conditional size and material constraints.
Their favorable isotope ledgers did not establish a working compression mechanism.
The latest [Roman progress report](CNO/ROMAN_PROGRESS_2026-09-12.md#closed-conclusion)
freezes the tested multi-shell branch: 22.98-fold mean density compression was
slightly worse than the simpler flyer's 23.75, far below the assumed millionfold
compression. Its approximately 34 km initial Diocletian fuel radius at the lower
compression quantifies that model's failure, not a universal hydrogen-fusion limit.

The new study inherits those lessons, not the CNO reaction network or implosion
assumptions. Its separate questions are nuclear heating, photon transport,
surface confinement, gravity, and support of the boundary pressure.

## Repository map

- [analysis](analysis/README.md): original magnetic scaling notes, scripts, and figures.
- [design](design/README.md): original concept review, linear design, and Blender source.
- [open questions](open_questions/README.md): historical linear-confinement questions.
- [answers](answers/README.md): original model responses to [the prompt](PROMPT.md).
- [CNO](CNO/README.md): staged fuel cycles, numerical library, workbooks, and archives.
- [surface-magnetic](surface-magnetic/README.md): new proton-fusion research and publication assets.
- [repository maintenance](docs/repository-maintenance.md): output policy, cleanup record, and history mapping.

Keep compact evidence, input data, source code, and publication figures in Git.
Keep temporary sweeps, notebook checkpoints, and large simulation histories out.
