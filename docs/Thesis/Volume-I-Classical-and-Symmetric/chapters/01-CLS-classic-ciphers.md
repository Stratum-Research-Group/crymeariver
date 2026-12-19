# Chapter 1 · `CLS` — Classic ciphers (hand and mechanical systems)

**Volume I** · chapter 1 of 6 · block `CLS` · `C1`–`C21` · 21 items

Domain as the registry defines it: Classic ciphers (hand and mechanical systems).

Order: tiers run easy, medium, hard, advanced, extra (the suite's tier rule), and inside a tier items ascend by number. Item text is not repeated here. Each row points at the challenge file that is the item; its catalogue entry in [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) carries the weakness, the root cause and the remediation.

Chapter sources: [CHALLENGE_WEAKNESSES.md](../../../../CHALLENGE_WEAKNESSES.md) · [RESULTS.md](../../../../RESULTS.md) · no topical deep-dive covers this block; the catalogue and the item files are the sources

Tiers present: easy 1 · medium 9 · hard 9 · advanced 2

Tiers absent: extra

Kind: attack 21 · model 0

## easy (1)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C15` | Bacon Null Cipher (NCLS04) | attack | [c15_bacon_null_cipher.py](../../../../challenges/c15_bacon_null_cipher.py) |

## medium (9)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C1` | Caesar / Byte-Shift Cipher Automated Chi-Squared Break | attack | [c1_caesar_chi_squared_break.py](../../../../challenges/c1_caesar_chi_squared_break.py) |
| `C2` | Atbash / Fixed-Involution Cipher Automated Recovery | attack | [c2_atbash_involution_break.py](../../../../challenges/c2_atbash_involution_break.py) |
| `C3` | ROT13 Self-Inverse Substitution Automated Recovery | attack | [c3_rot13_self_inverse_break.py](../../../../challenges/c3_rot13_self_inverse_break.py) |
| `C4` | Polybius Square Coordinate Substitution Automated Recovery | attack | [c4_polybius_square_break.py](../../../../challenges/c4_polybius_square_break.py) |
| `C14` | Bifid Trifid Period Recovery (NCLS03) | attack | [c14_bifid_trifid_period_recovery.py](../../../../challenges/c14_bifid_trifid_period_recovery.py) |
| `C17` | Porta Beaufort Gronsfeld (NCLS06) | attack | [c17_porta_beaufort_gronsfeld.py](../../../../challenges/c17_porta_beaufort_gronsfeld.py) |
| `C18` | Running Key Book Cipher (NCLS07) | attack | [c18_running_key_book_cipher.py](../../../../challenges/c18_running_key_book_cipher.py) |
| `C20` | Nihilist Cipher Null-Symbol Detection & Key-Period Recovery | attack | [c20_nihilist_null_detection.py](../../../../challenges/c20_nihilist_null_detection.py) |
| `C21` | Hill Gf29 Matrix Solve (NCLS10) | attack | [c21_hill_gf29_matrix_solve.py](../../../../challenges/c21_hill_gf29_matrix_solve.py) |

## hard (9)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C5` | Hill Cipher (4x4 mod 251) Known-Plaintext Matrix Inversion Attack | attack | [c5_hill_cipher_kpa_break.py](../../../../challenges/c5_hill_cipher_kpa_break.py) |
| `C6` | Affine Cipher (C = a*P + b mod 256) Known-Plaintext Key Recovery | attack | [c6_affine_cipher_kpa_break.py](../../../../challenges/c6_affine_cipher_kpa_break.py) |
| `C7` | Vigenere Cipher Index-of-Coincidence & Chi-Squared Break | attack | [c7_vigenere_ic_break.py](../../../../challenges/c7_vigenere_ic_break.py) |
| `C8` | Columnar Transposition Cipher Automated Crib Break | attack | [c8_columnar_transposition_break.py](../../../../challenges/c8_columnar_transposition_break.py) |
| `C9` | Rail-Fence Transposition Cipher Automated Crib Break | attack | [c9_rail_fence_cipher_break.py](../../../../challenges/c9_rail_fence_cipher_break.py) |
| `C10` | Monoalphabetic Substitution Cipher Frequency-Order Break | attack | [c10_substitution_cipher_bigram_break.py](../../../../challenges/c10_substitution_cipher_bigram_break.py) |
| `C11` | Playfair Cipher Reverse-Digraph Symmetry Distinguisher | attack | [c11_playfair_digraph_symmetry_break.py](../../../../challenges/c11_playfair_digraph_symmetry_break.py) |
| `C13` | ADFGVX Fractionation Break (NCLS02) | attack | [c13_adfgvx_fractionation_break.py](../../../../challenges/c13_adfgvx_fractionation_break.py) |
| `C16` | Double Transposition Anagramming (NCLS05) | attack | [c16_double_transposition_anagramming.py](../../../../challenges/c16_double_transposition_anagramming.py) |

## advanced (2)

| Item | Title | Kind | Script |
| :--- | :--- | :--- | :--- |
| `C12` | Enigma Bombe Rotor Recovery (NCLS01) | attack | [c12_enigma_bombe_rotor_recovery.py](../../../../challenges/c12_enigma_bombe_rotor_recovery.py) |
| `C19` | Vic Cipher Chain (NCLS08) | attack | [c19_vic_cipher_chain.py](../../../../challenges/c19_vic_cipher_chain.py) |

---

[Back to the volume](../README.md) · [Thesis index](../../README.md)
