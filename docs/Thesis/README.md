# Crymeariver — Thesis

The single ordered index of the book: its volumes, its chapters, its items in reading order, and
pointers to everything a book needs that lives outside this repository.

Indexed at commit `64af6c9` on 20 December 2026: **1,370 items, 21 blocks, 4 volumes and a companion**. The cut is
the four-volume cryptanalysis-only plan ([PLAN.md](PLAN.md)); the items, blocks and tiers are the
repository's own ([renumber-map.csv](../../renumber-map.csv)).

## Status

Structure and index only. No chapter prose is in this folder, and none is in the repository: the
only prose per item is its docstring. What this folder fixes is the order, so prose can be written
into it chapter by chapter without anything moving underneath.

## Read it in this order

| | Part | Blocks | Chapters | Items | Plan extent |
| :--- | :--- | :--- | ---: | ---: | :--- |
| | [Front matter](front-matter/05-how-to-read-this-book.md) | — | 7 pieces | — | — |
| I | [Classical and Symmetric Failure](Volume-I-Classical-and-Symmetric/README.md) | CLS, BLK, STR, HSH, MAC, AEAD | 6 | 325 | 617 body pages |
| II | [Public-Key Failure](Volume-II-Public-Key/README.md) | RSA, COP, ECC, PAIR | 4 | 331 | 620 body pages |
| III | [Post-Quantum and Proof-System Failure](Volume-III-Post-Quantum-and-Proof-Systems/README.md) | LAT, CODE, HBS, ZK | 4 | 223 | 469 body pages |
| IV | [Systems and Multiparty Failure](Volume-IV-Systems-and-Multiparty/README.md) | MPC, PROT, SC, HW, CHN, META | 6 | 301 | 505 body pages |
| — | [Retained Platform and Identity Items](Companion-Retained-Platform-Items/README.md) (companion, unnumbered) | RET | 1 | 190 | 302 body pages |
| | [Back matter](back-matter/04-item-index.md) | — | 6 pieces | 1,370 indexed | — |

## How the order works

- **Blocks are fixed by domain.** A block is a contiguous run of item numbers, `C1`–`C21`,
  `C22`–`C88`, and so on. Numbers follow the primitive attacked, which does not move when a chapter
  boundary does.
- **Chapters walk blocks in order.** A volume's chapters are its blocks, in sequence, so a reader
  going cover to cover passes every item in number order.
- **Tiers run inside every block**: easy, medium, hard, advanced, extra. Inside a tier, items ascend
  by number. Each chapter page states which tiers it has and which it does not.

## What is here, and what lives elsewhere

| Element | In this folder | In the repository | Outside it |
| :--- | :--- | :--- | :--- |
| Item order, block, tier, script | yes, every chapter | `renumber-map.csv`, `challenges/` | — |
| Item titles, kind, evidence tier | yes, every chapter | `CHALLENGE_WEAKNESSES.md` | — |
| Topical deep dives | linked per chapter | `docs/*.md` (21 files) | — |
| Claims and measured results | linked | `RESULTS.md`, `PCA_REPORT.md` | — |
| References | linked | `paper/references.bib`, `docs/REFERENCES_AND_CITATIONS.md` | — |
| Interior plates | [index only](plates/README.md) | no | 84-image programme, 7 per published volume |
| Covers | [index only](covers/README.md) | logo renders in `assets/` | jackets, front layouts |
| Volume manuscripts and PDFs | no | no | four packages, emailed 18–19 December 2026 |

## Where to write

A chapter page is the contents of that chapter and the place its prose goes. Its rows already point at
the file each item lives in, so a chapter is written by adding prose above the tier tables, not by
retyping an index.

## Files

| File | What it is |
| :--- | :--- |
| [MANIFEST.tsv](MANIFEST.tsv) | every element in this folder: path, kind, item count, source |
| [PLAN.md](PLAN.md) | the four-volume cut, its rationale, and its extents |
| [PROVENANCE.md](PROVENANCE.md) | what each element was built from, and what is not in the repo |
| [DECISIONS.md](DECISIONS.md) | the ten calls made here, and what to overrule |

## Adding it to the repository

```
tar -xzf crymeariver-docs-Thesis.tar.gz
git add docs/Thesis && git commit -m "docs: Thesis folder, the book in reading order"
```

Nothing else in the repository was touched.
