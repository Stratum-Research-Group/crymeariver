# Crymeariver-Eval: Cryptographic Auditing Benchmark

**Crymeariver-Eval** is a stratified 33-challenge benchmark (3 challenges from each of Crymeariver's 11 cryptographic categories) designed to evaluate cryptographic security tooling and AI coding/auditing agents on:

1. **Vulnerability Reproduction & Negative-Control Pass Rate** (`pass_rate`)
2. **Branchless Constant-Time Compliance** (`verify-ct-asm` → `0 jcc` / `0 aarch64 cond-branch`)
3. **Execution Efficiency** (`wall_s`)

```bash
python3 eval/crymeariver_eval.py --per-cat 3
```
