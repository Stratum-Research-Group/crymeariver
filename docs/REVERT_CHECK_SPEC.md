# Two-Arm Revert-Check Spec (`challenges/`)

Replaces proxy metrics (keyword matching, assert counts) with a mechanical two-arm verification standard generalized from `C1371`, `C1373`, and `C1380`.

## Registry Schema (per item)
Each participating challenge declares three fields:
1. **`mitigation_site`**: exact `file:line` or named toggle implementing the defense.
2. **`revert_patch`**: minimal single-line revert (or toggle) that removes the mitigation.
3. **`success_criterion`**: predicate proving the attack actually recovered the secret/value (not merely returning without raising).

## Corpus Classes (4-class schema)
Precedence order (first match wins, reproducible across runs):
1. **`integrity_gate`:** repo milestone/meta gate (`c1170`–`c1179`), outside the two-arm standard.
2. **`policy_guard`:** verifier/policy `*_guard.py` check (own registry `KIND`, outside the two-arm standard). *(Note: `c1123_crt_fault_native_guard.py` matches `policy_guard` before `upstream_only`.)*
3. **`upstream_only`:** calls an external native library (`libcrypto_kernels.so`, `liboqs`, `mldsa-native`, `pqov`).
4. **`attack_with_mitigation`:** the only class in scope for the two-arm revert denominator.
5. **`attack_demo` (`demo_no_mitigation`):** attack demonstration with no mitigation arm in the file; counted separately.

## Classification & Pass Condition
- **`two_arm_verified` (PASS):**
  - *Mitigation present:* attack fails for the stated reason.
  - *Mitigation reverted:* attack succeeds across **3 distinct seeds** and satisfies `success_criterion`.
- **`demo_no_mitigation`:** attack demonstration with no mitigation arm in the file (out of scope for two-arm revert; counted separately).
- **`unmeasured_upstream`:** mitigation exists in an upstream library that cannot be patched (real gap to close later; counted separately).
- **`fail`:** either arm fails its contract.

## Timing Items (`timing_detection` criterion)
For timing items (`c1060`, `c1062`, `c1109`, `c1110`, `c1111`), there is no secret key to recover on the reverted arm. Their `success_criterion` must instead be a **power statement**:
- The mitigation's absence is detected at a **stated effect size** (e.g. `|t| > 25.0` or `|t| > 60.0`) with a **stated sample size `N`**.
- The absence-of-leak (mitigated) arm remains gated behind `CRYMEARIVER_STRICT_TIMING=1` on dedicated hardware.

## Revert-Control Rule
Every `revert_patch` needs its own control:
- The patch must be minimal and reviewed (changing only the mitigation line/toggle).
- The reverted tree must compile cleanly and still pass every other assertion in the file.
- Only the arm under test is allowed to change.

## Reporting Format
Publish: **`N` two-arm verified out of `M`** + explicit **`unmeasured`** list (never fold `unmeasured` into `N` or silently drop it).

## Pilot (first 20 items)
Start with single-line mitigations where the revert is unambiguous:
- Constant-time checks (e.g. `c1060`, `c1062`, `c1109`–`c1111`)
- RSA blinding (e.g. `c1108`)
- RFC 6979 deterministic nonce (e.g. `c495`)
- NSEC5 / DNSSEC (e.g. `c1185`)
- Existing real-library anchors (`c1371` `liboqs`, `c1373` `mldsa-native`, `c1380` `pqov`)
Scale beyond 20 only after the harness passes cleanly on the pilot set.
