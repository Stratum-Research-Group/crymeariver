# The plan this folder follows

The four-volume cryptanalysis-only plan, and the companion that came out of it. This page records
the cut so the folder can be read without the plan text, which was delivered outside the repository.

## Where the plan comes from

Two decisions on 11 December 2026: the series is cryptanalysis only, with the web and platform
material kept in the suite but out of the series, and items are numbered into contiguous family
blocks in domain order, each block running the tiers easy, medium, hard, advanced, extra. The volume cut was then
derived from the material on 17 December 2026, and rebuilt the same day when the retained block was
taken out of the numbered series into a companion.

## The cut

| | Volume | Blocks | Items | Plan extent | Showcases |
| :--- | :--- | :--- | ---: | :--- | ---: |
| I | Classical and Symmetric Failure | CLS, BLK, STR, HSH, MAC, AEAD | 325 | 617 body / 624 bound | 29 |
| II | Public-Key Failure | RSA, COP, ECC, PAIR | 331 | 620 body / 625 bound | 28 |
| III | Post-Quantum and Proof-System Failure | LAT, CODE, HBS, ZK | 223 | 469 body / 474 bound | 28 |
| IV | Systems and Multiparty Failure | MPC, PROT, SC, HW, CHN, META | 301 | 505 body / 512 bound | 15 |
| — | Retained Platform and Identity Items | RET | 190 | 302 body / ~324 bound | 6 |

Extents are the plan's estimates at catalogue depth (1.4 pages an entry, 7 pages a showcase), not
measurements of a built book.

## The three boundaries

**Volume I, after AEAD.** The cut falls after AEAD, at the boundary between symmetric and public-key work. Everything before it attacks a key the adversary cannot compute and must therefore exploit the construction: mode, padding, nonce, MAC composition, hash iteration. Everything after it attacks the key itself through number theory.

**Volume II, after PAIR.** The cut falls after PAIR: public-key work ends at pairings. COP sits with RSA because Coppersmith is a factoring and root-finding method on RSA-shaped integers, and PAIR sits at the end because pairings, isogenies and finite-field discrete logs are the last group whose object is a key rather than a commitment, a proof or a sharing.

**Volume III, after ZK.** What follows public-key work attacks a different object: a commitment, a proof, a sharing, not a key exchange. The plan moved one boundary here after the retained block left the series: MPC is a protocol between parties rather than a primitive, so it went to Volume IV and this volume ends after ZK, whose proof systems are primitives in this suite.

**Volume IV, after META.** This volume carries the failures that only appear when parts compose: multi-party protocols, transport, silicon, and the multi-stage chains that put several items end to end. META closes it with the suite's own integrity gates, which are the volume's evidence that the rest holds.

**The companion.** The retained block is out of the numbered series and is not one of the four volumes. It carries the web, platform, identity, supply-chain, TEE, microarchitecture and AI items that the cryptanalysis-only scope keeps in the suite but not in the series.

## Why four and not three or five

Three fails on the middle book: the Attack Manual as planned swallows all the attack items plus the
chains, about 872 pages, against about 450 for the control volume. Five fails the other way: the
material divides into four groups at the top level, and splitting any of them leaves a volume under
200 pages. The one boundary that moved inside the four was MPC, which went from Volume III to
Volume IV when the retained block left, because keeping it in III left 613 pages against 356.

## What the plan does not settle

It fixes the block order and the volume boundaries. It does not fix volume titles, which are a
separate decision, and it does not touch the four slim volumes already built as PDFs, which are a
different edition. Both are recorded in [DECISIONS.md](DECISIONS.md).
