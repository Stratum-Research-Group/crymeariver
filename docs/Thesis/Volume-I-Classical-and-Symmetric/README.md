# Volume I — Classical and Symmetric Failure

**325 items · 6 chapters · blocks CLS, BLK, STR, HSH, MAC, AEAD**

Plan extent: 617 body pages, 624 bound, 29 showcase spreads.

Working name taken from the plan's cut: *Classical and Symmetric Failure*. The plan recorded a title only for Volumes III and IV; naming I and II is yours.

## Why the volume ends where it does

The cut falls after AEAD, at the boundary between symmetric and public-key work. Everything before it attacks a key the adversary cannot compute and must therefore exploit the construction: mode, padding, nonce, MAC composition, hash iteration. Everything after it attacks the key itself through number theory.

## Chapters, in reading order

| # | Chapter | Block | Range | Items |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [Classic ciphers (hand and mechanical systems)](chapters/01-CLS-classic-ciphers.md) | `CLS` | `C1`–`C21` | 21 |
| 2 | [Block ciphers, modes, tweakable, and FPE](chapters/02-BLK-block-ciphers-modes-and-fpe.md) | `BLK` | `C22`–`C88` | 67 |
| 3 | [Stream ciphers, ARX, and PRNG state recovery](chapters/03-STR-stream-ciphers-and-prng-state.md) | `STR` | `C89`–`C124` | 36 |
| 4 | [Hash functions](chapters/04-HSH-hash-functions.md) | `HSH` | `C125`–`C180` | 56 |
| 5 | [MACs, KDFs, PRFs, commitments, token signature confusion](chapters/05-MAC-macs-kdfs-and-commitments.md) | `MAC` | `C181`–`C247` | 67 |
| 6 | [Authenticated encryption, sponge, and nonce misuse](chapters/06-AEAD-authenticated-encryption-and-nonce-misuse.md) | `AEAD` | `C248`–`C325` | 78 |

## Tier spread

| Tier | Items |
| :--- | ---: |
| easy | 33 |
| medium | 192 |
| hard | 75 |
| advanced | 20 |
| extra | 5 |
| **total** | **325** |

Kind: attack 209 · model 116.

Evidence tier of the value each item asserts against, across this volume: external vector 1 · published constant 8 · self check 316.

---

[Thesis index](../README.md) · [Plan](../PLAN.md) · [Provenance](../PROVENANCE.md)
