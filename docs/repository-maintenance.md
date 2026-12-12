# Repository Maintenance and History Cleanup

[← Repository overview](../README.md)

## Local cleanup on 4 December 2026

The checkout was clean before cleanup. The largest historical blob was the
25,006,360-byte generated file
`CNO/analysis/archive/n15-pre-layered-2026-09-06/n15-pusher-v0.1/n15-pusher-fixed-t-sweep.csv`.
It and the four files in `CNO/analysis/notebooks/roman/.ipynb_checkpoints/`
were removed from all local history using git-filter-repo. The fixed-temperature
sweep's generator, configuration, summary tables and figures remain.

The Git pack shrank from **17.98 MiB to 11.16 MiB**; the `.git` directory went
from approximately 19 MB to 12 MB. The working tree also lost approximately
25 MB of bulk output and checkpoints. History was rewritten locally only.
No remote update or new content commit was made.

The pre-cleanup tip was `ab3c03887ec589271cb855ff80ec80d909323a16`.
The rewritten tip is `a7423848108f91b250138e416ea114287d7d22a8`.
The complete [old-to-new commit map](history-rewrite-map.txt) is retained here.
Existing documentation's short commit references were translated so reproduction
commands still resolve; historical result claims were not revalidated by this cleanup.

A verified recovery bundle was saved outside the repository at
`/tmp/giant-fusion-before-cleanup-2026-12-04.bundle`. It still contains the old
objects and occupies about 18 MB until removed; `/tmp` is temporary storage, not
an archival backup. To inspect it without replacing this checkout:

```bash
git clone /tmp/giant-fusion-before-cleanup-2026-12-04.bundle /tmp/giant-fusion-recovery
```

The `origin` URL was restored after git-filter-repo removed it. Old remote-tracking
refs were not restored, because they would keep the purged history reachable.
The remote repository itself still has the original history. A future remote
rewrite is a separate authorized operation; ordinary fetching/merging can
reintroduce the old objects. No push is included in this cleanup.

## Documentation organization

The former long root README is preserved in
[the original design review](../design/original-design-review.md). The new root
README is the single entry point across the three research families. CNO's
overview and analysis index now point to the latest failed-compression conclusion
instead of reporting the initial refactor as current status.

All 68 broken local file links found in the initial audit were repaired. Five
pre-existing malformed equations in the ignition-budget note were restored.
Broken links caused by the former `giant_fusion` absolute path and archive moves
were repaired. Original source briefs, model responses and result reports remain;
merging those would blur which assumptions produced which conclusion. Historical
README snapshots retain their narrative, with repaired links. The supplied new
handoff remains byte-identical. Scope-specific indexes provide the consolidation
without discarding scientific provenance.

## What belongs in Git

Keep source code, source-data manifests, evaluated data subsets, selected small
result cards, notebooks needed to inspect calculations, and publication images.
The four roughly 2 MB Blender renders remain because they are documentation
assets, not the dominant waste. The two neutron datasets remain because package
and historical readers use their distinct locations; deduplicating them requires
a code migration rather than simply deleting one.

Ignore notebook checkpoints, Python environments/caches, and scratch `generated/`
directories. The purged N15 sweep path is explicitly ignored as well. Notebook
outputs were not stripped wholesale: several record the only reviewable numerical
evidence for historical conclusions. Future large histories and sweeps should be
external or regenerated, with compact manifests and checksums retained.

The archived generator can reproduce the removed sweep from the retained input:

```bash
PYTHONPATH=CNO/analysis/src python CNO/analysis/archive/n15-pre-layered-2026-09-06/audit_n15_pusher.py --config CNO/analysis/archive/n15-pre-layered-2026-09-06/reference.json --output-directory CNO/analysis/archive/n15-pre-layered-2026-09-06/generated
```

Python plotting and CNO dependencies must be installed. The expensive historical sweep was not
rerun as part of a documentation cleanup.

## Validation

All 126 Markdown documents have existing local link targets, and the section
anchors checked in local links resolve. Every Markdown document is reachable
from the repository overview through Markdown links. The new handoff matches
the supplied attachment byte for byte. Git integrity checks pass and neither
the purged CSV nor checkpoint paths remain in reachable history.

The new physics screen passes quadrature, independent Gamow-approximation,
density-scaling and validity checks; all four publication figures were rendered
and visually inspected. Existing CNO solvers were not modified or rerun.
