# Provenance

## What this folder indexes

The repository [Stratum-Research-Group/crymeariver](https://github.com/Stratum-Research-Group/crymeariver)
at commit `64af6c9`, read on 20 December 2026: 1,370 items in 21 blocks, 1,367 Python and 3 SageMath files.

| Element | Built from |
| :--- | :--- |
| Block, tier, range, script path for every item | `renumber-map.csv` (1,370 rows: old id, new id, block, tier, script, new script) |
| Item title, category, kind, strength, evidence tier | the auto-generated registry table at the end of `CHALLENGE_WEAKNESSES.md` (1,370 rows) |
| Block domain names | the block table in `README.md` |
| Chapter source links | `docs/*.md` (21 topical deep dives) |
| Front matter: copyright, citation | `LICENSE` (Apache-2.0), `CITATION.cff` (v13.0.0) |
| Back matter: claims, index, CVE, reproducibility | `RESULTS.md`, `PCA_REPORT.md`, `CHALLENGE_WEAKNESSES.md`, `docs/CVE_INDEX.md`, `cves.json`, `REPRODUCIBILITY.md` |
| Volume cut, extents, showcase counts | the four-volume plan (see `PLAN.md`) |

Counts in this folder are computed from `renumber-map.csv` and the registry table, not copied from
prose. The two agree with `README.md` at this commit: 325 / 331 / 223 / 301 / 190 items by volume,
850 attack and 520 model, evidence 17 external vector / 13 published constant / 1,340 self check.

## What is not in the repository

These are book elements that exist and are not in the repo. This folder indexes them; it does not
hold them.

| Element | State | Where it lives |
| :--- | :--- | :--- |
| Chapter prose | not written | nowhere; the only prose per item is its docstring |
| Volume manuscripts and PDFs | built 18–19 December 2026, four volumes | emailed as packages (PDF, `manuscript.md`, `plates/`), recorded in the work log by message id and hash |
| Interior plates | 84 images (11 December 2026) and 7 per published volume | emailed as zips |
| Covers and jackets | four jackets plus six Volume I front layouts and Tabula variants | emailed as PNGs and zips |
| The plan itself | two txt files, 11 and 17 December 2026 | delivered outside the repo; recorded in `PLAN.md` |
| The hundred showcase items and the companion's six | chosen 17 December 2026 | not in the repo |

The published volume packages as recorded in the work log, for the provenance file that should sit
beside them: Volume I `CAE-Volume-I.zip` 23,552,277 bytes, message `1a28e3adbf15d97c`; Volume II
`19eece2a`, 23,548,702 bytes, message `1a28e3afb1f77337`; Volume III `e31e6727`, 20,259,740 bytes,
message `1a28e3b23ec6d777`; Volume IV `cb7040d5`, 12,871,723 bytes, message `1a28e3b3eeda9490`. Hash
prefixes as recorded there; the full hashes are in that log, not in this folder.

## What was not done

Nothing was pushed, committed or written outside `docs/Thesis`. No file in the repository was read
into this folder verbatim except the counts and the domain names, which are stated as values rather
than copied as text.
