# Retired Duplicate Challenges

No renumbering is performed. Holes remain in `c1..c1377` so existing references and the revert census remain valid.

## Band 1: Jaccard >= 0.85 (24 retired, 0 held)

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
| `c867` | `c835` | Bulletproofs unconstrained bit decomposition (byte-for-byte duplicate; census re-baselined to `231/275`) |

## Band 2: Jaccard 0.75..0.85 (complete — 42 retired, 0 pairs remaining)

| Retired | Survivor | Reason |
|---|---|---|
| `c783` | `c774` | Lamport OTS key reuse (identical attack/pass condition; seed `10783` folded into `c774`) |
| `c941` | `c924` | Feldman VSS share substitution (identical attack/pass condition; seed `10941` folded into `c924`; census re-baselined to `230/274`) |
| `c713` | `c716` | CKKS IND-CPA-D key recovery (identical attack/pass condition; seed `10713` folded into `c716`) |
| `c995` | `c971` | MLS TreeKEM confirmation_tag fork (identical attack/pass condition; seed `10995` folded into `c971`) |
| `c851` | `c858` | Groth16 alpha-beta rerandomization malleability (identical attack/pass condition; seed `10851` folded into `c858`) |
| `c903` | `c921` | Chou-Orlandi OT missing subgroup check (identical attack/pass condition; seed `10903` folded into `c921`) |
| `c936` | `c910` | SPDZ missing MAC check active cheat (identical attack/pass condition; seed `10936` folded into `c910`) |
| `c861` | `c819` | Halo2 unconstrained advice cell (identical attack/pass condition; seed `10861` folded into `c819`) |
| `c723` | `c698` | Kyber/ML-KEM FO implicit rejection oracle (identical attack/pass condition; seed `10723` folded into `c698`) |
| `c818` | `c869` | Circom underconstrained output signal (identical attack/pass condition; seed `10818` folded into `c869`) |
| `c839` | `c844` | Nova/HyperNova folding missing cross-term T commitment (identical attack/pass condition; seed `10839` folded into `c844`) |
| `c860` | `c840` | PLONK permutation Z(1)==1 omission (identical attack/pass condition; seed `10860` folded into `c840`; census re-baselined to `229/273`) |
| `c949` | `c980` | HPKE RFC 9180 export context binding omission (identical attack/pass condition; seed `10949` folded into `c980`) |
| `c983` | `c961` | Double Ratchet MAX_SKIP DoS guard (identical attack/pass condition; seed `10983` folded into `c961`) |
| `c864` | `c855` | FRI low-degree proximity-gap query-count floor (identical attack/pass condition; seed `10864` folded into `c855`) |
| `c981` | `c967` | SSH Terrapin CVE-2023-48795 strict-kex guard (identical attack/pass condition; seed `10981` folded into `c967`) |
| `c878` | `c832` | Groth16/ZK public-input field aliasing (identical attack/pass condition; seed `10878` folded into `c832`) |
| `c865` | `c843` | LogUp multiplicity overflow soundness (identical attack/pass condition; seed `10865` folded into `c843`) |
| `c829` | `c855` | STARK FRI query-count soundness floor (identical attack/pass condition; seed `10829` folded into `c855`, now 3 seeds) |
| `c883` | `c929` | MPC Beaver triple reuse secret-input leak (identical attack/pass condition; seed `10883` folded into `c929`) |
| `c709` | `c682` | Shor period-finding semiprime factorization (identical attack/pass condition; seed `10709` folded into `c682`) |
| `c749` | `c710` | UOV Kipnis-Shamir oil-subspace recovery (identical attack/pass condition; seed `10749` folded into `c710`) |
| `c871` | `c844` | HyperNova slack-term T omission (identical attack/pass condition; seed `10871` folded into `c844`, now 3 seeds) |
| `c735` | `c719` | ML-DSA/Dilithium z-norm bound omission forgery (identical attack/pass condition; seed `10735` folded into `c719`) |
| `c938` | `c882` | MPC PSI-CA malicious receiver duplicate/size probe (identical attack/pass condition; seed `10938` folded into `c882`) |
| `c688` | `c716` | CKKS Li-Micciancio key recovery (identical attack/pass condition; seed `10688` folded into `c716`, now 3 seeds) |
| `c876` | `c797` | STARK FRI / Fiat-Shamir weak PoW grinding (identical attack/pass condition; seed `10876` folded into `c797`; census re-baselined to `228/272`) |
| `c920` | `c885` | DKG PoP / MuSig2 rogue-key aggregation (identical attack/pass condition; seed `10920` folded into `c885`) |
| `c967` | `c965` | SSH Terrapin CVE-2023-48795 strict-kex guard (identical attack/pass condition; seeds `10967, 10981` folded into `c965`, now 3 seeds) |
| `c890` | `c881` | Shamir proactive share refresh zero polynomial (identical attack/pass condition; seed `10890` folded into `c881`) |
| `c779` | `c778` | LMS/XMSS stateful OTS index reuse (identical attack/pass condition; seed `10779` folded into `c778`) |
| `c901` | `c892` | Shamir Tompa-Woll unverified share cheating (identical attack/pass condition; seed `10901` folded into `c892`; census re-baselined to `227/271`) |
| `c988` | `c963` | QUIC RFC 9000 3x amplification cap (identical attack/pass condition; seed `10988` folded into `c963`) |
| `c786` | `c679` | SLH-DSA / SPHINCS+ hypertree PK.root binding guard (identical attack/pass condition; seed `10786` folded into `c679`) |
| `c877` | `c833` | ZK public nullifier linkability (identical attack/pass condition; seed `10877` folded into `c833`) |
| `c939` | `c880` | Garbled Circuits Free-XOR Delta LSB == 0 leak (identical attack/pass condition; seed `10939` folded into `c880`) |
| `c702` | `c710` | UOV oil-subspace linear leak (identical attack/pass condition; seed `10702` folded into `c710`, now 3 seeds) |
| `c739` | `c706` | SPHINCS+ FORS few-time reuse forgery (identical attack/pass condition; seed `10739` folded into `c706`) |
| `c874` | `c807` | Sumcheck round-polynomial degree mismatch (identical attack/pass condition; seed `10874` folded into `c807`) |
| `c773` | `c778` | XMSS^MT hypertree state guard (identical attack/pass condition; seed `10773` folded into `c778`, now 3 seeds) |
| `c782` | `c775` | WOTS+ checksum omission forward-hash forgery (identical attack/pass condition; seed `10782` folded into `c775`) |
| `c771` | `c766` | Multivariate MinRank key-recovery attack (identical attack/pass condition; seed `10771` folded into `c766`) |

## Post-merge count
- **Starting count:** `1377` (`challenges/c*.py`)
- **Retired:** `66` (`24` Band 1 + `42` Band 2, no renumbering)
- **Post-merge count:** **`1311`**
- **Revert census ratchet:** **`227/271`** (`28` demo, `16` KAT, `0` vacuous, `0` `twin_call`)
