# How to read this book

## The order is the numbering

Every item has one number, `C1` to `C1370`, and the number never moves. Items sit in 21 contiguous
family blocks, and a block is a fixed run of numbers rather than a chapter boundary. Chapters walk
blocks in order, so a reader going cover to cover passes the items in sequence and a chapter can be
re-cut later without renumbering anything.

Inside a block the tiers run easy, medium, hard, advanced, extra, and that order is the reading order.
The rule that decides which tier an item belongs to is the plan's, not this folder's, and it is not
restated here; what this folder carries is the assignment the suite records for every item. Where a
block has no items in a tier, the chapter says so rather than closing the gap.

## What an entry is

Each item is a script plus a docstring plus a catalogue row:

- the **statement** and the method are in the script's docstring;
- the **weakness, root cause and remediation** are in
  [CHALLENGE_WEAKNESSES.md](../../../CHALLENGE_WEAKNESSES.md);
- the **measured result**, where the item reports one, is in [RESULTS.md](../../../RESULTS.md);
- the **evidence tier** says what the item's asserted value is checked against:
  `external_vector` (17 items), `published_constant` (13 items) or `self_check` (1340 items);
- the **kind** says whether the item is an attack reproduction (850) or a guard and conformance model (520).

## What the gates are

The book's claims rest on three gates the repository runs itself: `audit-depth`, which requires every
Python attack script to have transitive crypto or vector provenance, at least five loop iterations,
and a second assertion that can fail; `verify-ct-asm`, which disassembles the constant-time kernels and
requires zero conditional jumps across 28 symbols; and `make lean-check`, which builds the Lean 4
specs. A claim in a chapter that is not backed by one of these, or by a cited paper, is not a claim
this book makes.
