# Retired Duplicate Challenges

No renumbering is performed. Holes remain in `c1..c1377` so existing references and the revert census remain valid.

## Band 1: Jaccard >= 0.85 (23 retired, 1 census-conflict held)

| Retired | Survivor | Reason |
|---|---|---|
| `c699` | `c716` | CKKS Li-Micciancio approx decryption key recovery (census survivor `c716`) |
| `c714` | `c754` | Hybrid KEM combiner confusion/downgrade (census survivor `c754`) |
| `c752` | `c718` | ML-KEM FO re-encryption skip |
| `c721` | `c746` | FrodoKEM seedA reuse precomp (census survivor `c746`) |
| `c747` | `c722` | NTRU ternary decryption failure oracle |
| `c755` | `c726` | LWE dual attack advantage/distinguisher (census survivor `c726`) |
| `c764` | `c762` | Classic McEliece Goppa support leak |
| `c787` | `c777` | XMSS stateful OTS index rollback VM (census survivor `c777`) |
| `c781` | `c779` | XMSS stateful index reuse |
| `c863` | `c797` | STARK FRI grinding (census survivor `c797`) |
| `c800` | `c858` | Groth16 malleability (census survivor `c858`) |
| `c853` | `c858` | Groth16 proof malleability (census survivor `c858`) |
| `c842` | `c862` | STARK AIR missing boundary constraint (census survivor `c862`) |
| `c850` | `c844` | HyperNova folding cross-term/slack omission (census survivor `c844`) |
| `c870` | `c844` | Nova folding cross-term omission (census survivor `c844`) |
| `c859` | `c852` | PLONK Fiat-Shamir last challenge |
| `c866` | `c854` | Plookup missing table commitment |
| `c923` | `c885` | DKG PoP rogue key biasing |
| `c888` | `c927` | ElGamal ciphertext malleability (census survivor `c927`) |
| `c908` | `c927` | ElGamal malleable ciphertext homomorphism (census survivor `c927`) |
| `c940` | `c901` | Shamir share substitution cheating (census survivor `c901`) |
| `c937` | `c903` | Chou-Orlandi OT missing sender check |
| `c934` | `c920` | MuSig2/FROST rogue-key aggregation |

### Held for census decision
- `c835` ↔ `c867` (Bulletproofs unconstrained bit decomposition, Jaccard `0.876`): **both** are in `docs/revert_zk_proofs.json`; left in place so the `232/276` ratchet does not move silently.

## Band 2: Jaccard 0.75..0.85
- Pending hand-read (63 nominated pairs). Do not quote a final de-duplicated suite count until both bands are resolved; current headline remains `1377` (de-duplicated count pending).
