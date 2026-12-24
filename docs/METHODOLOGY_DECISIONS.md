# Methodology Decisions Log

Dated record of methodology and gate changes for `crymeariver` (methodology item `#39`).

## 2026-12-24 — Revert execution grouped into 17 mitigation families (`docs/revert_*.json`)
- **Decision:** Group the 276 pending items from the 286-item seeded sample (drawn from the 1,132 items carrying a mitigation) into 17 families rather than reporting a single aggregate. Report `two_arm_verified`, `demo_no_mitigation`, `not_applicable_kat`, and `vacuous` per family, and separate `revert_kind` (`line_removed` vs `twin_call`) over executed items only.
- **Result:** `276/276` executed → `232` `two_arm_verified` (`line_removed=232, twin_call=0`), `28` `demo_no_mitigation` (`10.1%`), `16` `not_applicable_kat`, `0` `vacuous`.
- **Note on denominators:** `232/276` (`84.1%`) is the 17-family execution set; `286` includes the `10` pilot items executed earlier (`docs/revert_pilot_20.json`).

## 2026-12-24 — Circular revert rule (`c356` @ `fc62251`)
- **Decision:** A revert must remove the defence. If it makes an assertion conditional on the attack succeeding (e.g. `c356` changing the guard to `if recover_from_msb_d(...) == k65:`), it is circular and invalid as a two-arm revert.
- **Action:** `c356` reclassified to `demo_no_mitigation`.

## 2026-12-24 — Library conformance checks counted as KAT (`c557`, `c560` @ `8d72cab`)
- **Decision:** Single-arm conformance checks against third-party library primitives (no attack, matching `c217` and `c292`) are classified as `not_applicable_kat`, not `demo_no_mitigation`.
- **Action:** `c557` and `c560` reclassified, keeping `public_key_classic` comparable to `symmetric_hash_aead` (`2.5%` vs `10.7%` demo rate).

## 2026-12-24 — Chapter split for `constant_time_sidechannel`
- **Decision:** Do not present `constant_time_sidechannel` (16 items) as 16 constant-time attacks. Its honest split is **7 verified two-arm attacks, 6 kernel conformance KATs, 3 single-arm demos**.
- **Related:** `protocol_handshake` carries a `40.0%` demo rate (`4/10`), while `mpc_threshold`, `classical_ciphers`, and `stream_prng_crc` carry `0.0%`.

## 2026-12-24 — Vacuous tautology class, fix, and CI gate (`2b93e5a`, `0ee737b`)
- **Decision:** Add `vacuous` as a 5th class separate from `demo_no_mitigation`, scan all `1,377` challenge files statically (not just the 286 sample), fix the 5 tautologies (`c818`, `c842`, `c862`, `c869`, `c1251`) with real verifier/guard functions, and enforce `scripts/vacuous_tautology_gate.py` in CI.

## 2026-12-24 — Vacuous gate canary tests and revert census ratchet (`1ad6ee9`)
- **Decision:** Pair `scripts/vacuous_tautology_gate.py` with known-bad canary tests (`tests/test_vacuous_tautology_gate.py`) proving the gate fails on tautologies (items `#8`/`#40`).
- **Decision:** Add `scripts/revert_census_ratchet.py` in CI enforcing `total == 276`, `verified >= 232`, `vacuous == 0`, and `twin_call == 0` across the 17 family files (item `#12`).

## 2026-12-24 — Band 1 near-duplicate retirement (`>= 0.85`, no renumbering)
- **Decision:** Retire 23 unambiguous duplicate challenge files from the 21 clusters at Jaccard `>= 0.85`, keeping the revert-census survivor where one exists and leaving holes in `c1..c1377` (no renumbering). Map recorded in `docs/RETIRED_CHALLENGES.md`.
- **Resolved (`c867` -> `c835`):** Both files were byte-for-byte identical except for ID/seed (`10835` vs `10867`). Retired `c867`, removed its row from `docs/revert_zk_proofs.json` (`20 -> 19`), folded seed `10867` into `c835` (`seeds = (10835, 10867)`), and re-baselined `scripts/revert_census_ratchet.py` to `231/275` (`line_removed=231, twin_call=0`).
- **Seed-union rule:** Where two merged challenges differ only in RNG seed, the merge is a seed union in the survivor rather than dropping the retired file's draw (applies to Band 2).
- **Pending:** Band 2 (`0.75..0.85`, 63 pairs) requires hand-read against primitive, technique, and pass condition before quoting any final de-duplicated suite count (current headline remains `1377`, de-duplicated count pending).

## 2026-12-24 — Band 2 near-duplicate retirement complete (`0.75..0.85`, post-merge count: `1311`)
- **Result:** Retired `42` additional duplicate files (all with seed union in the survivor, no renumbering). Total retired across Band 1 (`24`) + Band 2 (`42`) = **`66`**.
- **Post-merge suite count:** **`1311`** (`challenges/c*.py`, down from `1377`).
- **Revert census ratchet:** Re-baselined to **`227/271`** (`line_removed=227, twin_call=0`, `28` demo, `16` KAT, `0` vacuous) after removing duplicate census rows `c867`, `c941`, `c860`, `c876`, and `c901`.
