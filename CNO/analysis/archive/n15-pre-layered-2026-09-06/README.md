# Archived Pre-Layered N15 Studies

These exploratory reports, tables, and plots preceded the explicit layered
pressure-driver reference. They are retained for provenance and are not active
reference-design results.

The reusable reaction, EOS, and time-evolution source remains in the active
Python package because the layered model builds on that numerical machinery.

## Regenerating bulk output

The bulk `n15-pusher-v0.1/n15-pusher-fixed-t-sweep.csv` is excluded from Git.
`audit_n15_pusher.py` and `reference.json` reproduce it; compact optimum tables
and figures are retained. From the repository root, with the CNO dependencies
installed, write bulk output into an ignored `generated/` directory:

```bash
PYTHONPATH=CNO/analysis/src python CNO/analysis/archive/n15-pre-layered-2026-09-06/audit_n15_pusher.py --config CNO/analysis/archive/n15-pre-layered-2026-09-06/reference.json --output-directory CNO/analysis/archive/n15-pre-layered-2026-09-06/generated
```

## Archived reports

- [Initial N15 pusher audit](n15-secondary-pusher-v0.1-2026-09-05.md)
- [Clean-separation correction](n15-secondary-pusher-v0.2-clean-separation-2026-09-06.md)
- [Dynamic preheat screen](n15-dynamic-preheat-v0.3-2026-09-06.md)
