# Claims and evidence

Every quantitative claim the book makes has to be traceable to one of these, and none of them is
copied into this folder.

| Claim class | Source | What it establishes |
| :--- | :--- | :--- |
| Per-item result | [RESULTS.md](../../../RESULTS.md) | measured output of a run, per item, with the seed and the gate |
| Suite-level telemetry | [PCA_REPORT.md](../../../PCA_REPORT.md) | the PCA separation over the result matrix and its shuffled null |
| Reproducibility | [REPRODUCIBILITY.md](../../../REPRODUCIBILITY.md) | one-command Docker artifact evaluation |
| Constant-time claim | [CRYPTO_KERNELS.md](../../../CRYPTO_KERNELS.md) | 28 branchless symbols, zero conditional jumps, disassembly gate |
| Formal claim | [docs/FORMAL_VERIFICATION_AND_CT_ASM.md](../../../docs/FORMAL_VERIFICATION_AND_CT_ASM.md) | the Lean 4 specs and what each one proves |
| Historical claim | [CHANGELOG.md](../../../CHANGELOG.md) | what changed in which release, which is where overclaims were retracted |

The rule the plan set for the book, and the reason this page exists: a chapter may state a result only
where the run behind it is in the repository, and an item that asserts against `self_check` must say so
rather than presenting itself as an external verification.
