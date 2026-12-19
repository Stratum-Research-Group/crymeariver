# Reproducibility

[REPRODUCIBILITY.md](../../../REPRODUCIBILITY.md) is the one-command Docker path; [Dockerfile](../../../Dockerfile)
and [Makefile](../../../Makefile) are the two entry points it describes. The suite runs with
`python3 challenges/run_all.py --fast --json` at seed 1337.

The book's reproducibility claim is narrower than the repository's: it says every item runs and every
attack item has a control that can fail, which is what `audit-depth` checks. It does not say every
item is fast, and it does not say every item's result is stable across hardware. Timing items are the
known exception and the repository records them separately.
