# Open Obligations & Formal Verification Ledger (`pqc_and_formal/`)

Source corpus cited read-only: `anthropics/crypto-notes` at `a9d52cd52f439085d5bcb306a8c318cd258878e9` (Lean `v4.34.1`, verified builds for `000212`, `000213`, `000214`, `000156`).

## Proved from Concrete Definitions (Mathlib `v4.33.1`)
- `CommonMathlib.lean`: `matrix_unscramble_iff`, `geom_sum_eq_zero_of_pow_eq_one` (shared kernel).
- `CN000001_ThresholdMldsa.lean` (note `000001` @ `a9d52cd5`): `t_shares_reconstruct_lagrange` over `ZMod 8380417` (`Lagrange.eq_interpolate_of_eval_eq`).
- `CN000003_FastNttIdentity.lean` (note `000003` @ `a9d52cd5`): `omega17_isPrimitiveRoot`, `orthogonality_sum_17`, `intt256_ntt256_identity` over `ZMod 3329`.
- `CN000028_EkemMatrixIdentity.lean` (note `000028` @ `a9d52cd5`): `receiver_unscramble_iff` over `Matrix (Fin m) (Fin m) (ZMod 37)`.
- `CN000016_FastHashToGroup.lean` (note `000016` @ `a9d52cd5`): `swu_gx2_eq`, `swu_exceptional_x1_mul`, `swu_either_isSquare` over any odd-characteristic finite field.

## Proved Concrete Witnesses / Refutations (`decide` is intentional here)
- `CN000037_DualDistanceRefutation.lean`: `dual_distance_not_sufficient` — uses `decide` on the concrete counterexample `linearCounterexample`.
- `CN000138_PermutedCodesWitness.lean`: `permuted_codes_witness` — uses `decide` over all `2 × 4` basis entries of `g1`, `g2`, `swap01`.
> Note: `decide` in `CN000037` and `CN000138` verifies a concrete witness/refutation, not a brute-force search over a parameter family.

## Proved Standalone Definitions & Arithmetic Bounds
- `CN000002_FastMontgomeryLadder.lean`: `ladderStep_invariant` (definition-dependent).
- `CN000006_FaestPresigKeyRecovery.lean`: `two_openings_recover_key` (definition-dependent).
- `CN000021_ShannonKemBounds.lean`: `error_weight_le_len`, `syndrome_compression_bound`.
- `CN000024_EitherKem.lean`: `error_sampler_bound`.
- `CN000025_LpnCompressionBand.lean`: `compression_band_ineq`.
- `CN000026_EkexSessionPacking.lean`: `unpack_pack`, `pack_unpack`.
- `CN000027_EkexBitDrop.lean`: `bit_drop_128_to_62`, `bit_drop_div`.
- `CN000091_MonotoneRejectionSD.lean`: `rejection_sampling_sd_bound`.
- `CN000001_ThresholdMldsa.lean`: `rejection_leaks_candidates`.
- `CN000008_ThresholdMpcItH.lean`: `round2_tag_unforgeable_count`.
- `CN000179_BraidConjugacyPolyTime.lean`: `decideConjugacy_poly_time`.

## Conditional Reductions / Open Obligations
| File | Theorem | Queue | Missing Obligation |
|---|---|---|---|
| `CN000004_FastFrodoSeedExpansion.lean` | `fast_expand_eq_ref` | Modelling | Concrete AES/SHAKE row-expansion model |
| `CN000005_PqVoprf.lean` | `voprf_verified_unblind_if_sound` | Proof/Model | `h_comm` and `h_sound` from concrete `000005` scheme |
| `CN000007_VerifiedMldsaNonInterference.lean` | `non_interference_if_factored` | Modelling | ML-DSA state & trace semantics (`h_factor`) |
| `CN000013_PqVrfUniqueness.lean` | `vrf_uniqueness_if_sound` | Proof/Model | `h_sound` from concrete `000013` VRF |
| `CN000024_EitherKem.lean` | `eitherkem_mode_correct_if_modes_sound` | Proof/Model | `hA`, `hB` from concrete `000024` EitherKEM |
| `CN000179_BraidConjugacyPolyTime.lean` | `decideConjugacy_correct_if_invariant_complete` | Proof | Garside normal-form conjugacy invariant completeness (`h_complete`) |
| `PvsNPDecomposition.lean` | — | Packaging | Missing external `ComplexityFoundations` package |
