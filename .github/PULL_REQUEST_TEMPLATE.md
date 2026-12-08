## Summary
- [ ] New challenge(s) / kernel(s) / formal proof(s) / documentation

## Pre-Merge Verification Checklist
- [ ] `python3 crymeariver_cli.py verify-all` passes (`check-docs`, `audit-repo`, `verify-ct-asm`, `lean`, `test_kernels`, `test_cli`)
- [ ] `python3 crymeariver_cli.py audit-depth` passes (docstrings, `main()`, assertions)
- [ ] `ruff check .` reports 0 errors
- [ ] Updated `CHALLENGE_WEAKNESSES.md` (and `docs/REFERENCES_AND_CITATIONS.md` if citing a new paper/CVE/RFC)
- [ ] Regenerated `RESULTS.md`, `RESULTS.json`, and `dashboard.html` via `run_all.py` + `build-dashboard` (if challenges changed)
