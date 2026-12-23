# Cryptographic Weaknesses & Remediations (`C14`–`C24` & NIST Seeds)

| ID | Weakness | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| `C285` | RSA Common Modulus | Encrypting the same $m$ under $(N, e_1)$ and $(N, e_2)$ with $\gcd(e_1, e_2)=1$ | Never share $N$ across keypairs; always use **RSA-OAEP** |
| `C416` | Smooth-Order Discrete Log | $p-1$ factors into small primes (Pohlig-Hellman + BSGS) | Use safe primes ($p = 2q + 1$) or prime-order curves |
| `C417` | Invalid-Curve ECDH | Server skips point-on-curve validation ($y^2 \equiv x^3 + ax + b \pmod p$) | Validate point-on-curve & subgroup order, or use **X25519** |
| `C215` | AES-GCM Nonce Reuse | Reusing a 96-bit nonce leaks $H \in \text{GF}(2^{128})$ and allows tag forgery | Never reuse nonces; use **AES-GCM-SIV** or CSPRNG/counter |
| `C36` | AES-CBC Padding Oracle | Decryption leaks PKCS#7 padding validity | Use AEAD (**AES-GCM** / **ChaCha20-Poly1305**) or Encrypt-then-MAC |
| `C286` | Fermat Close-Prime RSA | $\|p - q\| < N^{0.25}$ allows $O(1)$ factorization | Sample $p, q$ independently via CSPRNG |
| `C319` | Franklin-Reiter ($e=3$) | Related messages $m$ and $m + \Delta$ under $e=3$ | Use **RSA-OAEP** and $e = 65537$ |
| `C55` | MT19937 State Cloning | Non-cryptographic PRNG (`random.Random`) is invertible from 624 outputs | Use `secrets` / `os.urandom` |
| `C105` | SHA-256 Length Extension | Merkle-Damgård `H(key \|\| msg)` allows appending data without `key` | Use **HMAC-SHA256** or **SHA-3 / KMAC** |
| `C287` | $e=3$ Signature Forgery | Lax PKCS#1 v1.5 verifier ignores trailing bytes | Use **RSA-PSS** or strict PKCS#1 v1.5 parsing + $e = 65537$ |
| `C331` | Low-Noise LWE | Small dimension/noise ($n \le 40, \sigma=1$) falls to BKZ-20 | Use standardized **ML-KEM** ($n \ge 512$, module-LWE) |
| NIST Seeds | Unverifiable Curve Seeds | SHA-1 preimages of P-192..P-521 seeds are undisclosed | Prefer **Curve25519 / Ed25519** or **Brainpool** |

## Formal-Proof Cross-References (`Stratum-Research-Group/0.LeanMathlibs_proofed`)
- **`C331` (LWE Primal BKZ + Dual Attack):** `formal-math/lattices/PaperDefs/P03.lean` (converse of the dual attack and quantum SIVP/LWE equivalence at small noise rates) and `P01.lean` (asymptotic quasi-polynomial quantum Module-LWE, explicitly not practical for concrete ML-KEM/ML-DSA parameters).
- **`C487` (Cayley Tensor-Cell Qubit Simulator):**
  - `SRG/CayleyUnitarityProof.lean` & `CayleyNormPreservation.lean`: $\det(R)=+1$ and norm preservation for rational Cayley maps $R=(I-\Omega)(I+\Omega)^{-1}$.
  - `SRG/IMF/HardwareFusedDequantSpec.lean` & `LeechLatticeSpec.lean`: 240 E8 Gosset minimal roots ($\|v\|^2=2$), 196,560 24D Leech minimal roots (`759*128 + 24*2*2048 + 276*4`), and fused scale distributivity (`scale * (x · root) = (scale * x) · root`).
  - `SRG/IMF/FixedPointQuantizationSpec.lean`: `Q8.8` (`scale=256`) cascaded drift horizon bound (`drift <= max_steps`).

## Formal-Proof Cross-References (`google-deepmind/formal-papers` / `PaperLib`)
- **`C237` / `C486`:** `PaperLib/NumberTheory/ContinuedFractions`, `DiophantineApproximation`, `Farey`.
- **`C329` / `C330` / `C331` / `C332` / `C418`:** `PaperLib/NumberTheory/GeometryOfNumbers/` (`LLLReduction.lean`, `LLLApprox.lean`, `BabaiBasis.lean`, `BanaszczykTransference.lean`, `OrthogonalityDefect.lean`, `SymplecticLattice.lean`).
- **`C314`:** `PaperLib/NumberTheory/TwoPowerCyclotomic`.
- **`C487`:** `PaperLib/LinearAlgebra/QuantumInformation/` (`CliffordStabilizer.lean`, `CliffordGroup.lean`, `BlockEncoding.lean`, `LinearCombinationUnitaries.lean`) — 64-qubit Clifford GHZ stabilizer tableau simulated in polynomial time (`P`) alongside 12-qubit non-Clifford Cayley tensor-cell Grover.

## Protocol, PRNG & Threshold Weaknesses (`C41`–`C48`)
- **`C288` (Weak-PRNG RSA):** Colliding PRNG seeds produce shared prime factors factored in $O(1)$ via $\gcd(N_1, N_2)$. Mitigation: OS CSPRNG (`os.urandom`).
- **`C15` (AES-ECB):** Deterministic block cipher leaks identical 16-byte blocks (IND-CPA failure). Mitigation: randomized IV/nonce modes (AES-GCM, ChaCha20-Poly1305).
- **`C807` (HMAC Timing):** Early-exit byte comparison leaks prefix match length (`7.50x`). Mitigation: constant-time `hmac.compare_digest`.
- **`C618` (Shamir + Feldman VSS):** Corrupted shares silently corrupt Lagrange reconstruction without commitments. Mitigation: Feldman VSS homomorphic commitments.
- **`C216` (ChaCha20-Poly1305 Nonce Reuse):** Reusing a 96-bit nonce exposes Poly1305 key $(r, s) \pmod{2^{130}-5}$, enabling universal tag forgery. Mitigation: unique per-message nonces (or XChaCha20-Poly1305).
- **`C756` (RSA Blinding):** Deterministic modular exponentiation leaks timing/power traces. Mitigation: multiplicative blinding $c' = c \cdot r^e \bmod N$.
- **`C420` (Schnorr Nonce Reuse & Rogue-Key):** Reused $k$ leaks $x$ directly; naive key addition $P_1 + P_2$ allows rogue-key cancellation. Mitigation: RFC 6979 / hedged nonces + Proof-of-Possession / MuSig2.
- **`C347` (X25519 Small-Order Torsion):** Low-order Curve25519 points collapse shared secrets to all-zero. Mitigation: RFC 7748 all-zero shared-secret rejection.

## Protocol & Key-Derivation Weaknesses (`C49`–`C52`)
- **`C121` (Merkle Second-Preimage):** Without domain separation, an internal node's concatenated child hashes can be presented as a forged leaf. Mitigation: RFC 6962 `0x00` (leaf) / `0x01` (internal) prefixing.
- **`C122` (JWT Key Confusion):** Trusting untrusted header `alg` allows `alg: none` bypass and RS256-to-HS256 signing with the server's public PEM. Mitigation: strict server-side algorithm allowlist.
- **`C348` (Unauthenticated DH MitM):** Ephemeral DH without identity authentication allows active key substitution. Mitigation: sign ephemeral keys with a long-term identity key (ECDHE + ECDSA/Ed25519).
- **`C123` (HKDF Domain Separation):** Omitting `info` context causes cross-protocol key reuse collisions. Mitigation: unique protocol/purpose `info` labels.

## Native Kernels, Stream Ciphers & Constant-Time Controls (`C53`–`C60`)
- **`C817` (Native C++20 CRT Fault Guard):** Verifies `c_rsa_crt_decrypt_verified` rejects `100/100` faulted decryptions (`0` leaks) and verifies `c_batch_pow_mod64_omp`.
- **`C165` (AES-GCM Non-96-bit IV):** Non-96-bit IVs route through GHASH $J_0$ derivation; strict 96-bit IV enforcement eliminates GHASH-IV collisions.
- **`C289` (Textbook RSA Homomorphism):** Unpadded RSA is multiplicatively homomorphic ($s(m_1 m_2)=s(m_1)s(m_2)$). Mitigation: RSA-PSS.
- **`C619` (Shamir Biased Coefficients):** Narrow polynomial slopes leak secrets from $t-1$ shares. Mitigation: uniform full-field `secrets.randbelow(P)`.
- **`C238` (RSA-PSS vs PKCS#1 v1.5):** Randomized PSS salts eliminate deterministic signature correlation and lax-parser forgery.
- **`C166` (ChaCha20 Nonce Reuse):** Reusing a 128-bit counter/nonce turns ChaCha20 into a two-time pad. Mitigation: unique per-message nonces.
- **`C757` (Constant-Time C++20 S-Box):** Branchless 256-byte full-table scan (`c_sbox_ct_lookup`) eliminates secret-indexed cache-timing leaks.
- **`C349` (Ed25519 Context Separation):** RFC 8032 deterministic signing with explicit domain-separation context prefixes prevents cross-context replay.

## Constant-Time Primitives, Hybrid PQC & Misuse-Resistant AEAD (`C61`–`C68`)
- **`C808` / `C758` (Constant-Time C++20 `c_memcmp_ct` & `c_select_u64_ct`):** Branchless byte comparison and conditional selection eliminate secret-dependent branches and early-exit timing leaks.
- **`C290` (RSA-OAEP Manger `>= B` Oracle):** Distinguishing decryption errors that leak `m >= B` enables adaptive binary search plaintext recovery. Mitigation: uniform constant-time OAEP error handling.
- **`C350` (X25519 Clamping):** RFC 7748 scalar clamping enforces cofactor-8 divisibility and fixed 255-bit MSB length.
- **`C421` / `C422` (Hybrid PQC KEM & Signatures):** Combining X25519 + ML-KEM-768 (HKDF-SHA256) and Ed25519 + ML-DSA-65 preserves security if either classical or post-quantum primitive is broken.
- **`C167` (SIV Nonce-Misuse Resistance):** Deriving the IV synthetically via MAC over `(nonce || pt)` prevents two-time pad keystream recovery under nonce reuse.
- **`C239` (Wiener vs Boneh–Durfee Boundary):** Empirically confirms the $\delta=0.25$ continued-fraction limit vs the $\delta=0.292$ lattice boundary (`C332`).

## Special-Purpose Factoring, DLog & Constant-Time Swap (`C69`–`C76`)
- **`C240` (Pollard's Rho DLog):** $O(\sqrt{q})$ cycle-finding breaks small prime-order subgroups. Mitigation: $\ge 256$-bit prime-order groups.
- **`C73` (Birthday Collision):** Truncated $b$-bit hashes collide in $O(2^{b/2})$ evaluations. Mitigation: full 256-bit SHA-256/SHA-3.
- **`C124` (CBC-MAC Variable-Length Forgery):** Raw CBC-MAC is only secure for fixed-length messages. Mitigation: CMAC or HMAC-SHA256.
- **`C291` (RSA-CRT Leaked $d_p$):** Leaking $d_p = d \bmod (p-1)$ alone immediately factors $N$ via $\gcd(a^{e d_p - 1} - 1, N) = p$. Mitigation: protect all CRT components equally.
- **`C292` / `C293` / `C294` (Pollard $p-1$, Williams $p+1$, Lenstra ECM):** Primes with smooth $p-1$, smooth $p+1$, or small prime factors are factored rapidly. Mitigation: random full-size ($\ge 1024$-bit) primes.
- **`C759` (Constant-Time C++20 `c_ct_cswap_u64`):** Branchless XOR-mask conditional swap eliminates secret-dependent branches in Montgomery ladders.

## Suite-Wide PCA, Constant-Time Modular Arithmetic & Sponge Immunity (`C77`–`C84`)
- **`C858` (Suite-Wide PCA Telemetry):** SVD/PCA over `RESULTS.json` shows `PC1=0.294` vs shuffled control `0.232`, capturing structured runtime/control variance.
- **`C323` (Hastad Scaled-Message):** Known linear scaling $m_i = a_i m$ still reduces to $e=3$ CRT cube-root after dividing out $a_i^3 \bmod N_i$. Mitigation: RSA-OAEP.
- **`C217` (AES-GCM Multi-Block + AAD Forgery):** Once GHASH key $H$ is leaked via nonce reuse, arbitrary multi-block ciphertexts and modified AAD headers can be forged. Mitigation: unique nonces.
- **`C760` / `C761` (Constant-Time C++20 `c_add/sub/mul/inv_mod64_ct`):** Branchless modular arithmetic and Fermat inversion ($a^{p-2} \bmod p$) eliminate secret-dependent control flow.
- **`C241` (RSA Cross-Mode Confusion):** Reusing one RSA key for both decryption and raw signing allows a decryption oracle to forge signatures. Mitigation: strict key-usage separation.
- **`C620` (ElGamal Malleability & Nonce Reuse):** Textbook ElGamal is multiplicatively malleable and leaks $k$ on nonce reuse. Mitigation: hybrid CCA2 encryption + unique nonces.
- **`C80` (SHA3-256 Sponge Immunity):** Keccak's hidden capacity prevents Merkle–Damgård length-extension attacks (`0/20` forged).

## Homomorphic Malleability, Memory-Hard KDF & Constant-Time Comparisons (`C85`–`C88`)
- **`C621` (Paillier Additive Malleability):** Textbook Paillier allows forging $E(m_1 + m_2) = E(m_1) E(m_2) \bmod n^2$ without the private key. Mitigation: authenticate ciphertexts (HMAC/AEAD).
- **`C818` (RSA-CRT Fault vs Native Guard):** Unguarded CRT leaks $p$ in `100/100` faults; `c_rsa_crt_decrypt_verified` catches `100/100` (`0` leaks).
- **`C112` (Scrypt vs Unsalted SHA-256):** Unsalted SHA-256 is trivially precomputable; salted memory-hard `scrypt` defeats rainbow tables and GPU cracking.
- **`C762` (Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64`):** Branchless 64-bit equality and unsigned less-than comparisons verified across 10,000 random + 36 boundary pairs.

## Forward Secrecy, AEAD Integrity & Entropy Extraction (`C89`–`C94`)
- **`C763` (Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64`):** Branchless 64-bit zero/nonzero predicates verified across 10,000 random + 6 boundary inputs.
- **`C242` (RSA $e=3$ Low-Message Cube-Root):** Unpadded messages with $m^3 < N$ are trivially inverted via integer cube root. Mitigation: RSA-OAEP.
- **`C351` (Forward Secrecy):** Static-static DH exposes all past sessions if the long-term key is compromised. Mitigation: ephemeral ECDHE with destroyed ephemeral keys.
- **`C168` (ChaCha20-Poly1305 AAD/Tag Integrity):** Single-bit AAD or tag tampering is rejected `50/50` times.
- **`C352` (Ed25519 Batch Verification):** Confirms any single corrupted signature in a 20-signature batch is caught (`20/20`).
- **`C125` (HKDF Entropy Extraction):** Salted HKDF-SHA256 extracts uniform pseudorandom keys from biased IKM.
- **`C764` (Volatile Secure Memory Zeroization):** Plain `memset` on dead stack buffers can be elided by optimizing compilers; `c_ct_memzero` uses `volatile uint8_t*` writes that cannot be optimized away.
- **`C169` (AES-GCM Tag Truncation):** Truncating GCM tags (e.g., to 8 bits) allows blind forgery in `<= 256` attempts; enforce full 128-bit tags.
- **`C859` (Signature Size & Speed):** Compares RSA-1024 PSS (128B), ECDSA P-256 (~71B), and Ed25519 (64B) signature sizes and verification throughput.
- **`C353` (DH Generator / Peer Public Key Validation):** Unvalidated `pub=1` or `pub=p-1` collapses DH shared secrets to `{1, p-1}`; enforce `2 <= pub <= p-2` and subgroup order checks.
- **`C535` (Lamport OTS Key Reuse):** Reusing a hash-based Lamport OTS keypair across two messages exposes ~50% of the remaining private preimages; enforce strict one-time-use state.
- **`C860` (Milestone Integrity Gate):** Automated suite-wide check verifying `C1`–`C100` script presence, module docstrings, and zero `[FAIL]`/`[SKIP]` entries in `RESULTS.json`.
- **`C536` (WOTS Checksum Omission):** Without a checksum chain, Winternitz OTS allows forward-hashing forgery on higher digits; include the standard WOTS checksum.
- **`C725` (HPKE Context Binding):** Omitting `info`/AAD in HPKE allows cross-context ciphertext replay; bind service context into both HKDF `info` and AEAD AAD.
- **`C765` (Constant-Time Conditional Copy):** Branchless `c_ct_memcpy_if` in `crypto_kernels.cpp` copies buffers without secret-dependent branches.
- **`C126` (Weak HMAC Key):** Short 16-bit HMAC keys are trivially brute-forced offline; use >= 128–256-bit CSPRNG keys.
- **`C127` (PBKDF2 Salt Reuse):** Reusing a fixed salt leaks duplicate passwords across users; generate a unique 128-bit random salt per password.
- **`C81` (Merkle Inclusion Proofs):** RFC 6962 `0x00`/`0x01` domain-separated inclusion proofs catch tampered siblings and wrong leaves.
- **`C170` (AEAD Key Commitment):** Standard AES-GCM is not key-committing; binding a `SHA-256("kc-v1" || key || nonce)` commitment tag rejects cross-key decryption.
- **`C766` (Constant-Time Conditional Swap):** Branchless `c_ct_cswap_bytes` in `crypto_kernels.cpp` swaps byte buffers without secret-dependent branches.
- **`C354` (RFC 6979 Deterministic ECDSA):** HMAC-DRBG nonce derivation eliminates runtime RNG-failure nonce reuse while keeping distinct messages' nonces independent.
- **`C622` (Shamir Share Refresh):** Adding a zero-constant polynomial `g(0)=0` refreshes threshold shares so old-epoch shares cannot combine with new-epoch shares.
- **`C243` (RSA-PSS Salt Length):** `salt_length=0` yields deterministic signatures; use `PSS.MAX_LENGTH` for full probabilistic security.
- **`C128` (HKDF-Expand Length Limit):** RFC 5869 caps HKDF-Expand at `255 * HashLen` (`8,160` bytes for SHA-256) to prevent 1-byte counter wrap-around.
- **`C171` (AES-GCM Zero-IV Leak):** Reusing a fixed/zero IV with AES-GCM leaks plaintext equality; always use a unique 96-bit nonce.
- **`C767` (Constant-Time min/max):** Branchless `c_ct_min_u64` and `c_ct_max_u64` in `crypto_kernels.cpp` compute unsigned min/max without secret-dependent branches.
- **`C355` (Ed25519 Canonical S):** RFC 8032 requires `S < L`; adding `L` to `S` is rejected to prevent signature malleability.
- **`C244` (RSA-OAEP Label Binding):** Binding a protocol context string in the OAEP `label` prevents cross-context ciphertext decryption.
- **`C129` (HMAC Tag Truncation):** Truncating HMAC-SHA512 to 8 bits allows blind forgery in `<= 256` tries; retain full tag length.
- **`C356` (P-256 Off-Curve Point Rejection):** Validate received ECDH public keys lie on the curve to prevent invalid-curve attacks.
- **`C172` (AES-GMAC AAD-Only):** AES-GCM with empty plaintext acts as GMAC, authenticating AAD and rejecting 1-bit AAD tampering.
- **`C768` (Constant-Time 64-Bit Rotations):** UB-free `c_ct_rotl64` and `c_ct_rotr64` avoid `<< 64` undefined behavior on `r=0` and `r>=64`.
- **`C357` (X448 Key Agreement):** RFC 7748 Curve448 derives 56-byte shared secrets with 224-bit security margin.
- **`C358` (Ed448 Signatures):** RFC 8032 Ed448 114-byte deterministic signatures reject 1-bit message and signature tampering.
- **`C173` (RFC 3394 AES Key Wrap):** Authenticated key wrapping detects 1-bit wrapped-key tampering via `InvalidUnwrap`.
- **`C174` (Standalone Poly1305 MAC):** Fresh per-message 32-byte keys produce 16-byte tags rejecting message and tag tampering.
- **`C175` (RFC 5649 AES Key Wrap w/ Padding):** Safely wraps non-8-byte-aligned key material and rejects 1-bit tampering via `InvalidUnwrap`.
- **`C769` (Constant-Time SWAR bswap64/popcount64):** Branchless 64-bit byte-swap and Hamming-weight kernels in `crypto_kernels.cpp`.
- **`C82` (BLAKE2b Keyed MAC):** Built-in `person` parameter separates MAC domains without manual prefixing.
- **`C74` (SHAKE256 XOF Prefix Collisions):** Unseparated XOF outputs of different lengths share prefixes; include distinct domain labels.
- **`C176` (AES-256-CCM AEAD):** RFC 3610 CCM authenticates both AAD and ciphertext, rejecting 1-bit tampering.
- **`C130` (HKDFExpand Equivalence):** Verifies `HKDF(salt, info)(IKM) == HKDFExpand(info)(HMAC(salt, IKM))` and salt independence.
- **`C177` (AES-256-GCM-SIV):** RFC 8452 nonce-misuse-resistant AEAD prevents keystream XOR leakage under reused nonces.
- **`C131` (Scrypt Cost Scaling):** Verifies RFC 7914 `n=2^12` vs `n=2^14` memory-hard cost scaling and deterministic output.
- **`C770` (Constant-Time SWAR CLZ/CTZ):** Branchless UB-free 64-bit `c_ct_clz64` and `c_ct_ctz64` kernels (returning `64` for `0`).
- **`C359` (secp256k1 ECDSA Low-S):** Enforces canonical low-`s` normalization (`s <= n // 2`) and rejects 1-bit message tampering.
- **`C75` (SHA-512/256 Distinct IVs):** FIPS 180-4 distinct IVs ensure `SHA-512/256(m) != SHA-512(m)[:32]`.
- **`C360` (X.509 v3 Ed25519 Cert Verification):** Verifies self-signed Ed25519 certificates and rejects 1-bit TBS tampering.
- **`C178` (AES-256-OCB3 AEAD):** RFC 7253 single-pass authenticated encryption rejecting 1-bit AAD and ciphertext tampering.
- **`C976` (X.509 v3 CA Chain Verification):** Verifies Root CA -> Leaf Ed25519 chains and rejects leaf certs signed by an untrusted Rogue CA.
- **`C771` (Constant-Time abs_diff/sat_sub):** Branchless 64-bit `c_ct_abs_diff_u64` and `c_ct_sat_sub_u64` kernels in `crypto_kernels.cpp`.
- **`C132` (HKDF-SHA512 Ceiling):** RFC 5869 HKDF-SHA512 distinct from SHA-256 with `16,320B` (`255 * 64`) output ceiling.
- **`C245` (RSA-2048 OAEP IND-CPA):** Randomized OAEP padding ensures distinct ciphertexts and rejects 1-bit ciphertext tampering.
- **`C83` (HMAC-SHA3-256):** Keccak-based HMAC authenticates messages and rejects 1-bit message or tag tampering.
- **`C37` (AES-ECB Byte-at-a-Time Oracle):** Chosen-plaintext prefix oracle recovers unknown suffixes byte-by-byte; use randomized AEAD/CBC.
- **`C38` (AES-CBC `IV = Key`):** Reusing the AES key as IV lets a decryption oracle leak `K = P1' ^ P3'`; always use an independent random IV.
- **`C423` (ECDSA Related-Nonce Offset):** Known additive nonce offset `k2 = k1 + delta` yields closed-form private-key recovery; use RFC 6979 or CSPRNG.
- **`C295` (Textbook RSA Blind-Signature Forgery):** Multiplicative homomorphism lets an attacker blind forbidden messages (`m * r^e mod N`); use RSA-PSS.
- **`C56` (RC4 Second-Byte Zero Bias):** Mantin-Shamir `Pr[Z_2 = 0] ≈ 2/256` recovers plaintext bytes across random keys; use ChaCha20/AES-GCM.
- **`C67` (Truncated 48-Bit LCG Crack):** Exposing top 32 bits of a 48-bit LCG lets brute-force over 16 hidden bits predict all future outputs; use CSPRNG.
- **`C39` (AES-ECB Cut-and-Paste):** Independent ECB blocks can be spliced across ciphertexts to escalate privileges (`role=admin`); use AEAD.
- **`C16` (AES-CTR Bit-Flipping):** Unauthenticated CTR mode allows targeted in-place plaintext modification; use AES-GCM / ChaCha20-Poly1305.
- **`C68` (Repeating-Key XOR / Vigenère):** Periodic keystreams leak key length via Hamming distance and key bytes via frequency analysis; use modern stream ciphers.
- **`C296` (RSA Leaked `d` Factoring):** Knowing `(N, e, d)` factors `N` via randomized square-roots of unity (`e*d - 1 = 2^s * t`).
- **`C69` (Xorshift32 State Inversion):** Non-cryptographic GF(2)-linear PRNGs are bijectively invertible from a single output; use CSPRNG.
- **`C297` (Rabin CCA Factoring):** Unpadded Rabin (`e=2`) decryption oracles factor `N` in ~2 queries via `gcd(r - x, N)`; enforce redundancy/OAEP.
- **`C40` (AES-ECB Random-Prefix Oracle):** Twin-block alignment detects unknown prefix lengths in ECB mode and recovers secret suffixes byte-by-byte.
- **`C41` (AES-CTR Many-Time-Pad):** Reusing a CTR nonce across English plaintexts leaks the keystream via column frequency analysis; use unique nonces.
- **`C726` (SRP-6a Zero-Key Bypass):** Accepting `A = 0 mod N` forces `S = 0` and bypasses password auth; enforce RFC 5054 `A % N != 0`.
- **`C424` (ECDSA Small-`k` Brute-Force):** Drawing ECDSA nonces from a 16-bit range allows single-signature private-key recovery; use full 256-bit CSPRNG/RFC 6979.
- **`C159` (CBC-MAC Attacker-Controlled IV):** Letting the caller choose the CBC-MAC IV allows trivial first-block forgery (`P1' ^ IV' = P1 ^ IV`); use HMAC.
- **`C106` (Joux's Multicollision):** Iterated Merkle-Damgård hashes allow `2^k` multicollisions in `k * O(2^{n/2})` work; use wide-pipe/sponge hashes.
- **`C324` (Merkle-Hellman Knapsack LLL):** Low-density subset-sum public keys are broken directly by `fpylll` LLL without the superincreasing trapdoor.
- **`C298` (RSA Leaked `phi(N)` Factoring):** Knowing `(N, phi(N))` factors 2048-bit `N` in `< 1 ms` via the quadratic formula.
- **`C5` (Hill Cipher KPA Matrix Inversion):** Linear block ciphers over $\mathbb{Z}_{251}$ leak the exact key matrix via $K = C \cdot P^{-1}$; use non-linear ciphers (AES).
- **`C42` (Meet-in-the-Middle Double-AES):** Double encryption $E_{K_2}(E_{K_1}(P))$ only adds 1 bit of security against MitM; use a single wide key (AES-256).
- **`C70` (LFSR Berlekamp-Massey):** Linear feedback shift registers are completely broken from $2L$ output bits; use ChaCha20/AES-CTR.
- **`C425` (BSGS Discrete Log):** Small-exponent discrete log is broken in $O(\sqrt{q})$ via Baby-Step Giant-Step; use 256-bit exponents.
- **`C107` (CRC32 Linearity Forgery):** Unkeyed GF(2)-linear checksums allow trivial 4-byte patch collisions; use SHA-256/HMAC.
- **`C426` (ECDSA Cross-User Nonce Reuse):** Reusing a nonce across two users lets one user extract the other's private key; use RFC 6979 / CSPRNG.
- **`C6` (Affine Cipher KPA):** Byte-wise affine encryption is broken from 2 known plaintext bytes; use non-linear ciphers (AES).
- **`C43` (AES-CFB Bit-Flipping):** Unauthenticated CFB mode allows deterministic bit-flipping in block 0; use AES-GCM.
- **`C44` (AES-OFB IV Reuse):** Reusing an OFB IV turns it into a two-time pad (`P2 = C1 ^ C2 ^ P1`); use unique nonces + AEAD.
- **`C246` (Dixon's Random Squares):** B-smooth congruences + GF(2) elimination factor small semiprimes (`X^2 ≡ Y^2 mod N`).
- **`C657` (Shamir Additive Malleability):** Unauthenticated shares can be shifted by `delta` to alter the reconstructed secret; use Feldman VSS.
- **`C427` (ElGamal Small-Order Generator):** A generator of small order `q=256` collapses private-key security to 8 bits; use safe-prime generators.
- **`C45` (2-Round Feistel KPA):** Insufficient rounds allow closed-form recovery of both round keys from 1 plaintext; use full-round block ciphers.
- **`C247` (Multi-Target RSA Shared-Prime GCD):** Pairwise GCD across a corpus factors all moduli sharing a prime factor; use independent CSPRNG primes.
- **`C46` (AES-CBC Predictable-IV BEAST):** Predictable CBC IVs allow chosen-plaintext IND-CPA distinguishing (`C2 == C1`); use unpredictable random IVs / AEAD.
- **`C1` (Caesar / Shift Chi-Squared Break):** Monoalphabetic shift ciphers are broken without known plaintext via frequency analysis; use ChaCha20/AES.
- **`C361` (ECDSA `r=0, s=0` Psychic Signature):** Skipping `1 <= r, s < n` allows universal signature forgery; enforce strict FIPS 186-4 range checks.
- **`C248` (RSA Degenerate `e = 1`):** `e = 1` transmits plaintext in the clear and allows trivial `s = m` forgery; enforce `e >= 65537` + RSA-PSS.
- **`C57` (Two-Time-Pad Crib-Dragging):** Reusing an OTP key leaks `P1 ^ P2`, allowing automated crib-dragging; never reuse one-time pads.
- **`C299` (Pollard's $p-1$ Factoring):** RSA primes with $B$-smooth $p-1$ are factored rapidly via $a^M - 1 \bmod N$; generate random or safe primes.
- **`C300` (Pollard's Rho Discrete Log):** Small prime-order subgroups succumb to $O(\sqrt{q})$ memoryless cycle-finding; use $\ge 256$-bit prime-order groups.
- **`C301` (RSA $e=3$ Cube-Root Recovery):** Unpadded small messages with $m^3 < N$ never wrap modulo $N$; always use RSA-OAEP.
- **`C727` (Unauthenticated DH MITM):** Unauthenticated X25519/DH allows transparent active key substitution; authenticate ephemeral keys with Ed25519/TLS certificates.
- **`C84` (CBC-MAC Length Extension):** Raw CBC-MAC over variable-length messages allows $M_1 \parallel (M_2 \oplus T_1)$ forgery; use CMAC, length-prefixing, or HMAC.
- **`C7` (Vigenère IC & Chi-Squared Break):** Periodic polyalphabetic shifts leak key length via Index of Coincidence and key bytes via chi-squared analysis; use modern stream/AEAD ciphers.
- **`C302` (RSA-CRT `dp`/`dq` Fault Recovery):** A single-bit fault in `dq` leaks a prime factor via $\gcd(s - s', N)$; verify $s^e \equiv m \pmod N$ before releasing CRT signatures.
- **`C17` (AES-ECB Block Reordering):** Independent 16-byte ECB blocks can be freely swapped/replayed without the key; use AEAD (`AES-GCM` / `ChaCha20-Poly1305`).
- **`C428` (Classic DSA Nonce Reuse):** Reusing $k$ in finite-field DSA leaks $k$ and private key $x$ algebraically; use RFC 6979 deterministic nonces or Ed25519.
- **`C133` (HMAC Equivalent Keys):** Keys longer than the hash block size or differing only in trailing zero bytes normalize to identical HMAC keys; use fixed-length 32-byte keys.
- **`C8` (Columnar Transposition Crib Break):** Fixed-width column permutations are broken rapidly via crib-assisted permutation search; use modern authenticated encryption.
- **`C303` (RSA Small CRT Exponent $d_p$):** Small $d_p$ allows direct brute-force factoring via $\gcd(a^{e d_p} - a, N)$; never constrain CRT exponents.
- **`C18` (AES-CBC Tail-Truncation Forgery):** Dropping trailing CBC ciphertext blocks silently truncates plaintext without error; use AEAD (`AES-GCM`).
- **`C429` (ECDSA Partial-Nonce Suffix Search):** Leaking the upper bits of a single ECDSA nonce allows full private key recovery; use constant-time RFC 6979.
- **`C658` (Paillier Reused-Randomness Leak):** Reusing $r$ across Paillier encryptions leaks $(m_1 - m_2) \bmod n$ via $c_1 c_2^{-1} \bmod n^2$; always sample fresh $r \in \mathbb{Z}_n^*$.
- **`C9` (Rail-Fence Crib Break):** Rail-fence transposition is broken instantly by enumerating rail depths; use modern authenticated ciphers.
- **`C19` (Reduced-Round XTEA Differential):** 1-step XTEA preserves MSB differences with probability 1; always use the full 64 rounds (or AES-GCM / ChaCha20-Poly1305).
- **`C430` (Schnorr Nonce Reuse):** Reusing $k$ across two Schnorr signatures leaks $x = (s_1 - s_2)(e_1 - e_2)^{-1} \bmod q$; always use deterministic/CSPRNG nonces.
- **`C861` (Bicentennial Milestone Gate):** Meta-verification gate confirming 200+ challenge files, docstring/runner coverage, version sync, and `0 FAIL` in `RESULTS.json`.
- **`C179` (AES-GCM vs AES-GCM-SIV Nonce Reuse):** AES-GCM nonce reuse leaks plaintext XOR directly; AES-GCM-SIV derives synthetic IVs from plaintext to resist misuse.
- **`C304` (Bleichenbacher '06 $e=3$ Trailing Garbage):** Naive PKCS#1 v1.5 prefix verifiers accept forged cube-root signatures; strictly validate end-of-block DER structure or use RSA-PSS.
- **`C431` (Bitcoin `SIGHASH_SINGLE` Bug):** Returning a constant hash (`0x01...00`) on out-of-range inputs enables cross-transaction signature replay; always bind the full transaction.
- **`C85` (Chosen-Prefix Birthday Collision):** Short/truncated Merkle-Damgård hashes succumb to $O(2^{n/2})$ chosen-prefix collisions; use full 256-bit SHA-256 / SHA-3.
- **`C10` (Monoalphabetic Substitution Frequency Break):** Fixed letter permutations preserve unigram/bigram frequency peaks; use modern stream/AEAD ciphers.
- **`C325` (RSA $e=3$ Known-Prefix Short-Suffix Recovery):** Deterministic textbook RSA allows offline exhaustive verification of small suffixes; always use RSA-OAEP.
- **`C180` (Poly1305 One-Time Key Reuse):** Reusing `(r, s)` across two Poly1305 tags leaks `r` and enables universal MAC forgery; derive fresh one-time keys per nonce.
- **`C160` (JWT `alg: none` Bypass):** Trusting the untrusted `alg` header allows signature stripping; enforce a server-side algorithm allowlist.
- **`C362` (Quadratic-Twist ECDH Leak):** Non-validating short-Weierstrass ECDH leaks `d mod r_t` on the quadratic twist; validate points on-curve or use twist-secure curves (Curve25519).
- **`C47` (Feistel/DES Weak-Key Involution):** Palindromic round subkeys make encryption its own inverse ($E_K(E_K(P)) = P$); use AES-128/256.
- **`C134` (PBKDF2 Long-Password Equivalence):** Passwords $>64\text{ B}$ are pre-hashed by HMAC-SHA256, colliding with their SHA-256 digest; use Argon2id or scrypt.
- **`C305` (Unpadded RSA CCA Blinding):** Textbook RSA's multiplicative homomorphism lets an attacker blind $c$ to $c \cdot 2^e$ and decrypt via oracle; always use RSA-OAEP.
- **`C218` (AES-GCM Short Nonce Birthday Collision):** Truncating random GCM nonces to 20 bits causes rapid birthday collisions and keystream reuse; always use full 96-bit nonces.
- **`C432` (ECDSA Public-Key Recovery Ambiguity):** Omitting parity bit `v` yields two valid candidate public keys per `(r, s)` signature; always bind `v` or use Ed25519.
- **`C659` (ElGamal Ciphertext Malleability):** Multiplying `c2` by $\alpha$ scales the decrypted plaintext by $\alpha$ without the private key; use authenticated hybrid encryption (ECIES + AES-GCM).
- **`C86` (XOR-of-Block-Hashes MAC Forgery):** Order-independent XOR-MACs allow block swapping and duplicate-pair injection; use HMAC-SHA256.
- **`C71` (RC4 FMS Weak-IV Attack):** Weak IVs `(3, 255, X)` correlate the first RC4 keystream byte with `K[0]`; replace RC4 with ChaCha20.
- **`C11` (Playfair Reverse-Digraph Symmetry):** Rectangle digraphs satisfy $E(BA) = \text{rev}(E(AB))$ with probability 1; use modern block/AEAD ciphers.
- **`C249` (Multi-Prime RSA Shared-Factor GCD):** Sharing a single prime across 3-prime RSA moduli allows immediate GCD splitting; generate independent CSPRNG primes.
- **`C48` (AES-CBC IV First-Block Forgery):** Controlling the CBC IV allows arbitrary first-block plaintext forgery via $\text{IV}' = \text{IV} \oplus P_0 \oplus P_{\text{target}}$; use AEAD (`AES-GCM`).
- **`C363` (Ed25519 Cofactor Identity-Key Bypass):** Naive cofactored verifiers accepting small-order/identity public keys allow universal `(R=O, S=0)` forgery; reject torsion points.
- **`C433` (DH Composite-Modulus CRT Reduction):** Composite DH moduli split via CRT into small-prime discrete logs; always use safe primes or Curve25519.
- **`C135` (HMAC Prefix-Length Oracle Forgery):** Early-exit tag comparison leaks mismatch index and reduces forgery from $2^{64}$ to $8 \times 256$; always use `hmac.compare_digest`.
- **`C20` (Feistel Slide-Attack Distinguisher):** Identical round keys without round constants satisfy $E(F(P)) = F(E(P))$ for any round count; use distinct round subkeys.
- **`C181` (AES-CTR Counter Wraparound):** Narrow CTR counters wrap and repeat keystream; use full 64/128-bit counters and rotate keys well before wraparound.
- **`C306` (Generalized Fermat $p \approx k q$):** Primes near a small integer ratio $k$ are factored rapidly via Fermat on $k N$; generate independent random primes.
- **`C182` (AES-GCM Zero GHASH Key $H = 0$):** Uninitialized $H = 0$ collapses GHASH to 0, making tags independent of ciphertext; derive $H = E_K(0^{128})$.
- **`C364` (ECDSA Raw-Message Truncation):** Signing raw 32-byte prefixes without hashing allows arbitrary suffix extension; always hash full messages with SHA-256.
- **`C623` (Shamir Threshold Boundary):** Any $t$ shares reconstruct $f(0)$ via Lagrange interpolation, while $t-1$ shares leak zero information.
- **`C21` (Reduced-Round Speck32/64 Differential):** 1-round Speck32/64 propagates `(0x0040, 0x0000)` to `(0x8000, 0x8000)` with probability 1; use full 22 rounds or AES-GCM.
- **`C108` (CRC-16/CCITT Linearity Patching):** GF(2) linearity lets an attacker append a 2-byte patch to preserve CRC-16 across edits; use HMAC-SHA256.
- **`C2` (Atbash Fixed Involution):** Keyless involutions decrypt themselves immediately ($E(E(P)) = P$); use keyed modern AEAD ciphers.
- **`C250` (RSA Shared-Prime Cross-Key Recovery):** Two RSA keys sharing one prime factor with distinct exponents still split via $\gcd(N_1, N_2) = p$; generate independent primes.
- **`C22` (AES-CBC Static-IV Prefix Leak):** Static IVs leak shared 16-byte plaintext prefixes across messages; sample fresh random IVs per message.
- **`C434` (ECDSA Cross-Domain Nonce Reuse):** Deriving deterministic nonces without domain separation leaks $d$ across protocols; include domain tags in RFC 6979 / Ed25519.
- **`C136` (HKDF `salt=None` vs Zero-Salt Equivalence):** RFC 5869 maps omitted salt to `HashLen` zero bytes; pass explicit random salts when keying independent sessions.
- **`C49` (TEA Equivalent Keys):** Flipping bit 31 of `(k0, k1)` produces identical TEA ciphertexts for all inputs; use AES-128/256.
- **`C3` (ROT13 Self-Inverse):** Keyless Caesar-13 obfuscation decrypts itself immediately; never use ROT13 for confidentiality.
- **`C109` (Merkle Odd-Leaf Duplication, CVE-2012-2459):** Duplicating trailing odd nodes makes `[A, B, C]` and `[A, B, C, C]` share the same root; promote odd nodes and bind leaf count.
- **`C307` (RSA Wiener Small-$d$ 512-bit):** Private exponents $d < \frac{1}{3}N^{1/4}$ are recovered via continued fractions; use standard $e = 65537$.
- **`C23` (AES-ECB Known-Block Dictionary):** Fixed-vocabulary ECB tokens are decoded by a passive codebook; use randomized AEAD (`AES-GCM`).
- **`C365` (ECDSA Low-$r$ Grinding Bias):** Grinding nonces for small $r$ creates a detectable bit-length bias; use unbiased RFC 6979 nonces.
- **`C58` (ChaCha20 Counter Overlap):** Encrypting at `counter=0` and `counter=1` under the same nonce repeats keystream blocks; never reuse nonces across overlapping counter ranges.
- **`C137` (PBKDF2 `iter=1` PIN Crack):** Single-iteration PBKDF2 allows instant offline brute force on low-entropy PINs; use high work factors (Argon2id / scrypt).
- **`C4` (Polybius Square Encoding):** Deterministic 2-digit grid coordinates are trivially inverted without a key; use keyed modern encryption.
- **`C87` (Flat-Concatenation Hash Ambiguity):** `SHA-256(a || b)` collides across shifted boundaries; always length-prefix or domain-separate variable-length fields.

- **C488 (`c488_mlkem_fo_implicit_rejection.py`)**: ML-KEM Fujisaki-Okamoto explicit-rejection CCA oracle vs. implicit pseudorandom fallback (`20/20` vs `0/20`).
- **C435 (`c435_ed25519ph_domain_confusion.py`)**: Pure Ed25519 vs. Ed25519ph cross-mode forgery without RFC 8032 `dom2` domain separation (`20/20` vs `0/20`).
- **C219 (`c219_aead_invisible_salamander_commitment.py`)**: Multi-key polynomial MAC collision vs. committing HMAC-SHA256 AEAD tag binding (`20/20` vs `0/20`).
- **C862 (`c862_quarter_millennium_milestone_gate.py`)**: Quarter-Millennium Milestone integrity gate (`>= 250` challenges, registry, version sync, `RESULTS.json` 0 FAIL).

- **C110 (`c110_frozen_heart_fiat_shamir.py`)**: Frozen Heart Fiat-Shamir weak transcript forgery in Schnorr ZK proofs vs. full domain-separated transcript binding (`20/20` vs `0/20`).
- **C489 (`c489_rlwe_decryption_failure_reaction.py`)**: Ring-LWE / NTRU decryption-failure reaction key-recovery attack vs. properly parameterized modulus (`10/10` vs `0` failures).
- **C772 (`c772_ecdsa_ladderleak_hnp_lll.py`)**: ECDSA LadderLeak 4-bit MSB biased nonce HNP recovery via Kannan embedding + LLL vs. full-entropy nonces (`5/5` vs `0/5`).
- **C660 (`c660_frost_ros_concurrent_forgery.py`)**: Concurrent-session Schnorr ROS forgery vs. FROST per-session binding factors (`10/10` vs `0/10`).
- **C50 (`c50_aes128_4round_square_attack.py`)**: AES-128 4-round Square / Integral full 16-byte round-key recovery vs. 10-round AES-128 (`5/5` vs `0/5`).
- **C251 (`c251_roca_primorial_factoring.py`)**: ROCA (CVE-2017-15361) primorial-structured RSA prime factoring vs. standard random RSA primes (`5/5` vs `0/5`).
- **C457 (`c457_bls_rogue_key_aggregate_forgery.py`)**: BLS aggregate signature rogue-key forgery vs. Proof-of-Possession (PoP) (`20/20` vs `0/20`).
- **C252 (`c252_noisy_robot_bleichenbacher_oracle.py`)**: Noise-resilient Bleichenbacher / ROBOT oracle (5% bit-flip noise defeated via majority-vote + exact `Fraction` interval narrowing) vs. RSA-OAEP implicit rejection (`5/5` vs `0/5`).

- **C366 (`c366_smart_anomalous_ecdlp.py`)**: Smart's linear-time $p$-adic lifting attack on anomalous elliptic curves (`#E(F_p) = p`) vs. non-anomalous curve (`5/5` vs `0/5`).
- **C367 (`c367_mov_supersingular_ecdlp.py`)**: MOV low-embedding-degree (`k = 2`) supersingular ECDLP reduction vs. high-embedding-degree secp256k1 (`5/5` vs `0/5`).
- **C183 (`c183_mldsa_nonce_reuse_recovery.py`)**: Dilithium / ML-DSA (`q = 8380417`) masking-nonce reuse secret-key recovery vs. fresh masking vectors (`10/10` vs `0/10`).
- **C836 (`c836_rfc6979_glitch_fault.py`)**: RFC 6979 deterministic nonce glitch fault injection vs. hedged signing (`20/20` vs `0/20`).
- **C773 (`c773_lucky13_mte_block_oracle.py`)**: TLS 1.2 Lucky13 MAC-then-Encrypt 55-byte SHA-256 block-boundary oracle vs. Encrypt-then-MAC (`10/10` vs `0/10`).
- **C253 (`c253_rsa_small_crt_dp_gcd.py`)**: RSA small CRT exponent `d_p` factorization via Fermat-GCD search vs. full-size `d_p` (`5/5` vs `0/5`).
- **C580 (`c580_zksnark_underconstrained_wrap.py`)**: zk-SNARK under-constrained BN254 R1CS modular wrap-around balance minting vs. 64-bit bit-decomposition range checks (`20/20` vs `0/20`).
- **C220 (`c220_sponge_mac_state_continuation.py`)**: Unpadded zero-capacity sponge MAC state-continuation forgery vs. keyed BLAKE2b (`20/20` vs `0/20`).

- **C448 (`c448_kzg_toxic_waste_forgery.py`)**: KZG polynomial commitment trusted-setup toxic-waste ($\tau$) false-evaluation forgery vs. honest ceremony without $\tau$ (`20/20` vs `0/20`).
- **C184 (`c184_aes_gcm_gf2_128_root_recovery.py`)**: AES-GCM Forbidden Attack exact $\text{GF}(2^{128})$ Frobenius square-root GHASH key $H$ recovery vs. unique nonces (`10/10` vs `0/10`).
- **C490 (`c490_sphincs_fors_fts_degradation.py`)**: SPHINCS+ / FORS few-time signature multi-signature key degradation vs. single-use tree selection (`10/10` vs `0/10`).
- **C436 (`c436_ed25519_cofactor_malleability.py`)**: Ed25519 cofactor ($h = 8$) torsion-component signature malleability vs. strict un-cofactored verification (`20/20` vs `0/20`).
- **C59 (`c59_chacha20_2round_diff.py`)**: ChaCha20 2-round MSB ARX differential distinguisher vs. full 20-round ChaCha20 (`5/5` vs `0/5`).
- **C624 (`c624_shamir_tompa_woll_cheating.py`)**: Shamir secret sharing Tompa-Woll active share-modification attack vs. Feldman VSS (`20/20` vs `0/20`).
- **C308 (`c308_rsa_e3_bleichenbacher_suffix.py`)**: RSA $e=3$ Bleichenbacher'06 cube-root forgery with trailing garbage vs. strict right-aligned PKCS#1 v1.5 parser (`10/10` vs `0/10`).
- **C368 (`c368_dh_subgroup_pohlig_crt.py`)**: Diffie-Hellman small-subgroup confinement + Pohlig-Hellman CRT private key recovery vs. safe prime validation (`5/5` vs `0/5`).

- **C369 (`c369_curveball_cve_2020_0601.py`)**: Curveball (CVE-2020-0601) ECC custom-generator CA spoofing vs. canonical named-curve generator (`20/20` vs `0/20`).
- **C437 (`c437_psychic_signatures_cve_2022_21449.py`)**: Psychic Signatures (CVE-2022-21449) ECDSA `(r=0, s=0)` verification bypass vs. FIPS 186-5 bounds check (`20/20` vs `0/20`).
- **C607 (`c607_plonk_fiat_shamir_last_challenge.py`)**: Plonk / Halo2 Fiat-Shamir missing-commitment last-challenge forgery vs. full transcript binding (`20/20` vs `0/20`).
- **C491 (`c491_ntru_odlyzko_mitm_sparse.py`)**: NTRU / lattice Odlyzko Meet-in-the-Middle sparse ternary key recovery vs. dense full-weight key (`5/5` vs `0/5`).
- **C221 (`c221_aes_cbcr_arbitrary_forgery.py`)**: AES-CBC-R arbitrary plaintext block ciphertext forgery via PKCS#7 padding oracle vs. AES-GCM (`5/5` vs `0/5`).
- **C682 (`c682_ssh_terrapin_cve_2023_48795.py`)**: SSH Terrapin (CVE-2023-48795) prefix-truncation sequence-number manipulation vs. strict KEX (`20/20` vs `0/20`).
- **C254 (`c254_rsa_partial_key_msb_d.py`)**: RSA partial key exposure recovering `k` from top-half MSB bits of `d` (`e=3`) vs. zero-leak `e=65537` (`10/10` vs `0/10`).
- **C581 (`c581_gg18_mta_range_proof_extraction.py`)**: Threshold ECDSA (GG18/GG20) MtA missing Paillier range-proof CRT key extraction vs. range-proof verification (`10/10` vs `0/10`).

- **C492 (`c492_ckks_li_micciancio_key_recovery.py`)**: FHE (CKKS) Li-Micciancio approximate-decryption key recovery via Gaussian elimination vs. noise flooding (`10/10` vs `0/10`).
- **C774 (`c774_minerva_cve_2019_1547.py`)**: Minerva (CVE-2019-1547) ECDSA nonce bit-length timing side-channel + LLL key recovery vs. fixed-length scalar blinding (`5/5` vs `0/5`).
- **C728 (`c728_double_ratchet_skip_replay.py`)**: Signal Double Ratchet skipped-message key exhaustion & replay desync vs. `MAX_SKIP` + one-time deletion (`20/20` vs `0/20`).
- **C729 (`c729_noise_kci_impersonation.py`)**: Static-static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard ephemeral+PSK mixing (`20/20` vs `0/20`).
- **C730 (`c730_tls13_0rtt_early_data_replay.py`)**: TLS 1.3 0-RTT early-data replay attack vs. single-use ticket anti-replay strike register (`20/20` vs `0/20`).
- **C493 (`c493_uov_oil_subspace_linearization.py`)**: Multivariate Quadratic (UOV) oil-subspace zero-form linearization vs. non-oil full-space vectors (`10/10` vs `0/10`).
- **C532 (`c532_mceliece_prange_isd.py`)**: Code-based cryptography (McEliece) Prange Information-Set Decoding over $\mathbb{F}_2$ vs. high-weight error control (`5/5` vs `0/5`).
- **C370 (`c370_ecvrf_cofactor_uniqueness.py`)**: ECVRF non-unique output grinding via cofactor torsion vs. RFC 9381 prime-order subgroup uniqueness check (`20/20` vs `0/20`).

- **C582 (`c582_poseidon_mimc_interpolation.py`)**: Poseidon / MiMC 2-round algebraic low-degree Lagrange interpolation attack vs. 8-round MiMC (`5/5` vs `0/5`).
- **C494 (`c494_falcon_gaussian_skew_recovery.py`)**: Falcon / NTRU discrete-Gaussian sampler skewness side-channel key recovery vs. unbiased simulated transcript (`10/10` vs `0/10`).
- **C138 (`c138_oprf_missing_dleq_tagging.py`)**: OPRF / PrivacyPass missing Chaum-Pedersen DLEQ proof key-mismatch tagging vs. DLEQ verification (`20/20` vs `0/20`).
- **C683 (`c683_crime_breach_compression_oracle.py`)**: CRIME / BREACH `zlib` compression-length side-channel token recovery vs. uncompressed encryption (`10/10` vs `0/10`).
- **C625 (`c625_paillier_evoting_ballot_stuffing.py`)**: Homomorphic Paillier e-voting ballot-stuffing via missing `0/1` validity ZK proof (`20/20` vs `0/20`).
- **C88 (`c88_nonce_birthday_collision_bound.py`)**: Random 24-bit nonce birthday collision bound vs. 192-bit XChaCha20 extended nonces (`10/10` vs `0/10`).
- **C438 (`c438_batch_verify_rogue_cancellation.py`)**: Schnorr / EdDSA unweighted batch-verification rogue cancellation vs. random per-signature weights (`20/20` vs `0/20`).
- **C255 (`c255_blind_rsa_factor_reuse_link.py`)**: Blind-RSA (RFC 9474) unlinkability break on blinding-factor reuse vs. fresh CSPRNG blinding factors (`20/20` vs `0/20`).

- **C371 (`c371_sidh_torsion_aux.py`)**: SIDH / isogeny torsion-point auxiliary-information 2-adic bit recovery (Castryck-Decru model) vs. CSIDH/SQIsign without auxiliary torsion images (`10/10` vs `0/10`).
- **C863 (`c863_tricentennial_milestone_gate.py`)**: Tricentennial Milestone integrity gate (`>= 300` challenge files, docstrings, registry, version sync, `RESULTS.json` 0 FAIL).
- **C977 (`c977_bip32_nonhardened_key_escalation.py`)**: BIP-32 HD wallet non-hardened child private-key escalation to master key vs. hardened derivation (`20/20` vs `0/20`).
- **C139 (`c139_pedersen_trapdoor_equivocation.py`)**: Pedersen commitment binding break via known discrete-log trapdoor `h = g^alpha` vs. NUMS generator (`20/20` vs `0/20`).
- **C372 (`c372_jwe_invalid_curve_cve_2017_11424.py`)**: JWE ECDH-ES invalid-curve CRT key recovery (CVE-2017-11424) vs. on-curve validation (`5/5` vs `0/5`).
- **C140 (`c140_rainbow_table_vs_salted_scrypt.py`)**: Unsalted fast-hash rainbow-table O(1) cracking vs. per-user salted memory-hard `scrypt` (`20/20` vs `0/20`).
- **C978 (`c978_cross_chain_replay_eip155.py`)**: Cross-chain transaction signature replay vs. EIP-155 `chain_id` domain separation (`20/20` vs `0/20`).
- **C185 (`c185_aead_partitioning_oracle.py`)**: AEAD multi-key partitioning-oracle key recovery in `O(log2 |S|)` queries vs. key-committing AEAD (`10/10` vs `0/10`).

- **C1051 (`c1051_webauthn_rpid_relay.py`)**: WebAuthn / Passkey missing `rpIdHash` & `origin` phishing relay attack vs. strict `rpIdHash`/`origin`/`UP+UV` validation (`20/20` vs `0/20`).
- **C222 (`c222_aes128_2r_structural_diff.py`)**: AES-128 2-round structural zero-difference distinguisher vs. full 10-round AES-128 (`5/5` vs `0/5`).
- **C819 (`c819_rsa_crt_fault_unknown_msg.py`)**: RSA-CRT fault attack with unknown message (`gcd(s - s', N)`) vs. verify-before-release (`10/10` vs `0/10`).
- **C626 (`c626_musig1_ksum_vs_musig2.py`)**: MuSig1 2-round concurrent $k$-sum forgery vs. MuSig2 nonce-list binding (`10/10` vs `0/10`).
- **C495 (`c495_mlkem_fips203_modulus_check.py`)**: ML-KEM (FIPS 203) encapsulation-key modulus-overflow validation bypass (`c >= 3329`) vs. strict FIPS 203 check (`20/20` vs `0/20`).
- **C1052 (`c1052_merkle_leaf_node_confusion.py`)**: Merkle tree internal-node / leaf domain-confusion second-preimage forgery vs. RFC 6962 `0x00`/`0x01` prefixing (`20/20` vs `0/20`).
- **C809 (`c809_elgamal_cca_blinding_oracle.py`)**: ElGamal multiplicative homomorphism IND-CCA2 blinding oracle vs. KEM-DEM authenticated encryption (`20/20` vs `0/20`).
- **C540 (`c540_xmss_stateful_index_reuse.py`)**: XMSS / LMS stateful WOTS+ index-reuse forgery on VM rollback vs. monotonic index counter (`10/10` vs `0/10`).

- **C979 (`c979_oauth2_pkce_code_interception.py`)**: OAuth 2.0 / OIDC missing PKCE `code_verifier` authorization-code interception vs. RFC 7636 PKCE `S256` (`20/20` vs `0/20`).
- **C256 (`c256_drown_cross_protocol_rsa.py`)**: TLS 1.2 DROWN cross-protocol shared-RSA-key oracle decryption vs. ephemeral ECDHE key separation (`5/5` vs `0/5`).
- **C583 (`c583_bulletproofs_zero_challenge.py`)**: Bulletproofs / IPA zero-challenge soundness break (`x = 0` folding collapse) vs. strict `x != 0` check (`20/20` vs `0/20`).
- **C257 (`c257_noisy_manger_oaep_oracle.py`)**: RSA-OAEP Manger's attack with 5%-noise `>= B` timing oracle + majority-vote denoising vs. constant-time unified error (`5/5` vs `0/5`).
- **C186 (`c186_aead_stream_reorder_truncation.py`)**: Streaming AEAD chunk reordering & truncation vs. STREAM `(chunk_index, is_final)` AAD binding (`20/20` vs `0/20`).
- **C496 (`c496_mldsa_norm_check_forgery.py`)**: ML-DSA (FIPS 204) missing `||z||_inf < gamma_1 - beta` norm-check Gaussian-elimination forgery vs. strict norm bound (`10/10` vs `0/10`).
- **C684 (`c684_reflection_attack_role_sep.py`)**: Symmetric challenge-response reflection attack vs. role-separated `"C2S"`/`"S2C"` MAC labels (`20/20` vs `0/20`).
- **C258 (`c258_pss_zero_constant_refresh.py`)**: Proactive Secret Sharing (PSS) missing `C_0 == 1` zero-constant refresh check vs. Feldman VSS `C_0 == 1` verification (`20/20` vs `0/20`).

- **C24 (`c24_openpgp_efail_cfb_malleability.py`)**: OpenPGP EFAIL (CVE-2017-17688) CFB malleability without MDC vs. SEIPD v2 AES-GCM AEAD (`20/20` vs `0/20`).
- **C685 (`c685_quic_retry_token_forgery.py`)**: QUIC Retry-token address-validation forgery vs. AEAD-bound `(client_ip || orig_dcid)` token (`20/20` vs `0/20`).
- **C686 (`c686_mls_treekem_confirmation_fork.py`)**: MLS (RFC 9420) TreeKEM epoch-forking via missing `confirmation_tag` check (`20/20` vs `0/20`).
- **C25 (`c25_aes128_related_key_1r.py`)**: AES-128 1-round related-key cancellation vs. full 10-round key schedule (`20/20` vs `0/20`).
- **C820 (`c820_rsa_pss_zero_salt_fault.py`)**: RSA-PSS zero-salt deterministic-EM CRT fault factoring vs. randomized 32-byte salt (`10/10` vs `0/10`).
- **C627 (`c627_lagrange_duplicate_x_dos.py`)**: Threshold Lagrange interpolation duplicate-`x` zero-division DoS vs. pre-interpolation uniqueness validation (`20/20` vs `0/20`).
- **C497 (`c497_lwe_cpa_bitflip_vs_fo_cca.py`)**: Raw LWE / Kyber IND-CPA PKE ciphertext bit-flipping vs. Fujisaki-Okamoto CCA transform (`20/20` vs `0/20`).
- **C980 (`c980_enclave_attestation_replay.py`)**: Hardware enclave remote-attestation quote replay vs. fresh 256-bit verifier nonce binding (`20/20` vs `0/20`).

- **C1053 (`c1053_saml_xsw_signature_wrapping.py`)**: SAML XML Signature Wrapping (XSW) signed-element detachment bypass vs. strict `ref_id` node binding (`20/20` vs `0/20`).
- **C373 (`c373_dh_logjam_precomputation.py`)**: Diffie-Hellman Logjam (CVE-2015-4000) shared-prime BSGS precomputation vs. 256-bit group (`10/10` vs `0/10`).
- **C259 (`c259_rsa_sign_decrypt_key_reuse.py`)**: RSA key reuse across signing & decryption blinding decryption oracle vs. strict key separation (`20/20` vs `0/20`).
- **C584 (`c584_stark_fri_query_soundness.py`)**: ZK-STARK / FRI insufficient-query (`q = 1`) soundness bypass vs. 80-query verification (`20/20` vs `0/20`).
- **C187 (`c187_aead_counter_wrap_rekey.py`)**: AEAD transport 16-bit sequence-counter nonce wrap-around vs. strict rekey limit (`20/20` vs `0/20`).
- **C628 (`c628_dkg_missing_complaint_bias.py`)**: Threshold DKG missing complaint phase share-withholding key bias vs. Feldman-VSS complaint check (`20/20` vs `0/20`).
- **C775 (`c775_hqc_syndrome_timing_oracle.py`)**: Code-based (HQC / McEliece) early-exit syndrome-weight timing oracle vs. constant-time full-iteration decoder (`20/20` vs `0/20`).
- **C981 (`c981_jwt_kid_path_traversal.py`)**: JWT `kid` path-traversal empty-key (`/dev/null`) HMAC forgery vs. strict allowlist lookup (`20/20` vs `0/20`).

- **C188 (`c188_aead_tag_truncation_amp.py`)**: AEAD tag-truncation forgery amplification (12-bit tag) vs. full 128-bit tag (`5/5` vs `0/5`).
- **C374 (`c374_ecdh_twist_confinement.py`)**: x-Only ECDH quadratic-twist confinement attack vs. twist-secure Curve25519 (`5/5` vs `0/5`).
- **C260 (`c260_iot_batch_gcd_shared_prime.py`)**: Embedded IoT shared-entropy RSA multi-target batch-GCD recovery vs. CSPRNG primes (`5/5` vs `0/5`).
- **C141 (`c141_hkdf_low_entropy_pin_misuse.py`)**: HKDF-Extract low-entropy PIN misuse vs. high-entropy 256-bit IKM (`20/20` vs `0/20`).
- **C687 (`c687_tls13_keyupdate_seq_reset.py`)**: TLS 1.3 KeyUpdate non-atomic sequence-reset nonce reuse vs. atomic RFC 8446 KeyUpdate (`20/20` vs `0/20`).
- **C608 (`c608_groth16_proof_malleability.py`)**: Groth16 zk-SNARK proof malleability (scalar re-randomization) vs. public nullifier deduplication (`20/20` vs `0/20`).
- **C375 (`c375_ed25519_unclamped_identity_key.py`)**: Ed25519 / Schnorr unclamped order-multiple scalar identity-key forgery vs. small-order rejection (`20/20` vs `0/20`).
- **C537 (`c537_merkle_ots_missing_adrs.py`)**: Merkle hash-based OTS missing leaf-index (`ADRS`) binding swap attack vs. FIPS 205 `ADRS` binding (`20/20` vs `0/20`).

- **C982 (`c982_dnssec_nsec_zone_walking.py`)**: DNSSEC NSEC cleartext zone-walking enumeration vs. NSEC3 salted-hash chain (`10/10` vs `0/10`).
- **C261 (`c261_bleichenbacher_si_narrowing.py`)**: RSA-PKCS#1 v1.5 Bleichenbacher adaptive `s_i` interval-narrowing (`> 99%` reduction) vs. implicit-rejection RSA-KEM (`5/5` vs `0/5`).
- **C89 (`c89_handshake_transcript_downgrade.py`)**: TLS / SSH cipher-suite downgrade via missing handshake transcript hash vs. full transcript signing (`20/20` vs `0/20`).
- **C864 (`c864_milestone_integrity_gate.py`)**: 350-challenge milestone integrity gate (`>= 350` files, docstrings, registry, version sync, `RESULTS.json` 0 FAIL).
- **C189 (`c189_aes_xts_sector_swap_malleability.py`)**: AES-XTS disk-encryption tweak-reuse sector-swapping malleability vs. AEAD sector-ID AAD (`20/20` vs `0/20`).
- **C629 (`c629_threshold_partial_sig_sabotage.py`)**: Threshold Schnorr unverified partial-signature sabotage vs. per-share verification (`20/20` vs `0/20`).
- **C90 (`c90_lattice_sis_small_modulus_collision.py`)**: Post-quantum lattice SIS collision on small modulus (`q = 257`) vs. SHA-256 (`5/5` vs `0/5`).
- **C983 (`c983_jwt_jwk_header_injection.py`)**: JWT embedded `jwk` header self-signed key injection (CVE-2018-0114) vs. pinned server-side JWKS (`20/20` vs `0/20`).

- **C688 (`c688_tls12_triple_handshake_ems.py`)**: TLS 1.2 triple-handshake session-resumption bind vs. RFC 7627 Extended Master Secret (`20/20` vs `0/20`).
- **C190 (`c190_bidirectional_aead_nonce_clash.py`)**: Bidirectional AEAD shared-key counter nonce clash vs. directional HKDF keys (`20/20` vs `0/20`).
- **C262 (`c262_rsa_d_to_pq_miller_rabin.py`)**: RSA factoring `(N, e, d) -> (p, q)` via Miller-Rabin square-root extraction vs. public-only (`10/10` vs `0/10`).
- **C585 (`c585_zk_pool_unvalidated_root.py`)**: ZK privacy-pool unvalidated Merkle-root forgery vs. on-chain root history ring-buffer (`20/20` vs `0/20`).
- **C689 (`c689_lwr_rounding_noise_recovery.py`)**: Learning With Rounding (LWR / Saber) insufficient rounding-noise recovery vs. proper LWR ratio (`10/10` vs `0/10`).
- **C376 (`c376_ecdsa_public_only_nonce.py`)**: ECDSA public-input-only nonce (`k = H(msg)`) total key recovery vs. RFC 6979 (`20/20` vs `0/20`).
- **C191 (`c191_aead_aad_omission_replay.py`)**: AEAD unauthenticated AAD omission cross-tenant replay vs. tenant-bound AAD (`20/20` vs `0/20`).
- **C690 (`c690_tls_wildcard_rfc6125.py`)**: TLS hostname wildcard verification bypass vs. RFC 6125 single-label wildcard check (`20/20` vs `0/20`).

- **C984 (`c984_kerberos_asrep_roasting.py`)**: Kerberos AS-REP roasting (pre-auth disabled) vs. pre-auth + 256-bit AES key (`20/20` vs `0/20`).
- **C263 (`c263_rsa_oaep_label_confusion.py`)**: RSA-OAEP ignored `lHash` cross-context ciphertext confusion vs. strict `lHash` verification (`20/20` vs `0/20`).
- **C377 (`c377_vm_fork_prng_ecdsa_reuse.py`)**: Forked-VM PRNG state reuse cross-process ECDSA nonce collision vs. VM-gen-ID re-seeding (`20/20` vs `0/20`).
- **C586 (`c586_range_proof_missing_lower_bound.py`)**: Range-proof missing lower bound (`val >= 0`) negative-transfer forgery vs. unsigned 64-bit check (`20/20` vs `0/20`).
- **C498 (`c498_mlkem_cbd_noise_bias.py`)**: ML-KEM (Kyber) biased noise sampler distinguisher vs. exact zero-mean `CBD_2` (`10/10` vs `0/10`).
- **C192 (`c192_aes_gcm_forged_tag_from_h.py`)**: AES-GCM arbitrary tag forgery after nonce-reuse GHASH key `H` recovery vs. fresh unique nonce (`20/20` vs `0/20`).
- **C1054 (`c1054_x509_basic_constraints_ca_false.py`)**: X.509 certificate chain `BasicConstraints(CA:FALSE)` leaf-as-CA bypass vs. strict CA check (`20/20` vs `0/20`).
- **C541 (`c541_lamport_ots_complement_extraction.py`)**: Lamport OTS chosen-message 2-signature (`M, ~M`) complete private-key extraction vs. one-time key deletion (`20/20` vs `0/20`).

- **C26 (`c26_aes_cbc_zero_iv_prefix_leak.py`)**: AES-CBC static zero-IV multi-message prefix equality leak vs. fresh random 128-bit IV (`20/20` vs `0/20`).
- **C264 (`c264_rsa_imbalanced_prime_rho.py`)**: Imbalanced RSA primes (`p << q`) fast Pollard-rho factoring vs. balanced primes (`10/10` vs `0/10`).
- **C378 (`c378_ed25519_noncanonical_r_encoding.py`)**: Ed25519 / Schnorr non-canonical field encoding (`x + p`) malleability vs. RFC 8032 canonical check (`20/20` vs `0/20`).
- **C630 (`c630_wesolowski_vdf_prover_prime.py`)**: Wesolowski VDF missing Fiat-Shamir prime check (prover-chosen `l = 2` shortcut) vs. verifier-derived prime (`20/20` vs `0/20`).
- **C499 (`c499_ring_lwe_cyclic_eval_leak.py`)**: Ring-LWE cyclic (`X^n - 1`) `X = 1` evaluation leak vs. negacyclic (`X^n + 1`) ring (`10/10` vs `0/10`).
- **C27 (`c27_ecb_cookie_block_splicing.py`)**: Unauthenticated AES-ECB session-cookie block-splicing privilege escalation vs. AES-GCM (`20/20` vs `0/20`).
- **C985 (`c985_multisig_duplicate_signer_quorum.py`)**: Multisig / threshold quorum duplicate-signer bypass vs. unique-signer set deduplication (`20/20` vs `0/20`).
- **C986 (`c986_merkle_unpinned_root_forgery.py`)**: Merkle inclusion proof unpinned self-signed root forgery vs. pinned trusted root (`20/20` vs `0/20`).

- **C193 (`c193_aead_multimsg_crib_drag.py`)**: Multi-message AEAD nonce-reuse keystream crib-dragging recovery vs. unique nonces (`20/20` vs `0/20`).
- **C265 (`c265_rsa_pkcs1_short_ps_check.py`)**: RSA-PKCS#1 v1.5 missing minimum padding-length check (`len(PS) >= 8`) vs. strict RFC 8017 (`20/20` vs `0/20`).
- **C500 (`c500_mldsa_missing_ctilde_check.py`)**: ML-DSA (Dilithium) missing `c_tilde` challenge-hash recomputation forgery vs. strict `c_tilde` check (`20/20` vs `0/20`).
- **C587 (`c587_groth16_public_input_aliasing.py`)**: Groth16 / zk-SNARK public-input field aliasing (`x + P_BN254`) double-spend vs. canonical `< P_BN254` check (`20/20` vs `0/20`).
- **C691 (`c691_tls_static_stekey_fs_break.py`)**: TLS session-ticket static encryption key (`STEKey`) forward-secrecy break vs. rotated `STEKey` (`20/20` vs `0/20`).
- **C142 (`c142_hmac_long_key_equivalence.py`)**: HMAC-SHA256 long-key (`len(K) > 64`) equivalence to `SHA256(K)` vs. fixed 32-byte key (`20/20` vs `0/20`).
- **C692 (`c692_cached_ephemeral_dh_leak.py`)**: Cached server ephemeral DH key compromise vs. true per-session ephemeral keys (`20/20` vs `0/20`).
- **C631 (`c631_shamir_degenerate_zero_slope.py`)**: Shamir secret sharing degenerate zero-slope (`a_1 = 0`) single-share leak vs. uniform random coefficient (`20/20` vs `0/20`).

- **C987 (`c987_export_key_truncation_bruteforce.py`)**: Export-grade symmetric key-length truncation (12-bit key brute-force) vs. full 128-bit AES (`10/10` vs `0/10`).
- **C266 (`c266_rsa_common_modulus_bezout.py`)**: RSA multi-recipient common-modulus Bezout recovery (`gcd(e_1, e_2) = 1`) vs. distinct moduli (`20/20` vs `0/20`).
- **C501 (`c501_ntru_noninvertible_f_ntt.py`)**: NTRU / Falcon non-invertible secret polynomial `f` NTT-zero fault vs. strict invertibility check (`10/10` vs `0/10`).
- **C588 (`c588_zk_public_nullifier_linkability.py`)**: ZK privacy-pool public-only nullifier linkability vs. secret-bound nullifier (`20/20` vs `0/20`).
- **C113 (`c113_truncated_kdf_key_collision.py`)**: Truncated 16-bit KDF output multi-user key collision vs. full 256-bit HKDF (`5/5` vs `0/5`).
- **C379 (`c379_schnorr_identity_point_bypass.py`)**: Schnorr / EdDSA missing identity-point rejection (`R = O`, `pk = O`, `s = 0`) vs. strict check (`20/20` vs `0/20`).
- **C776 (`c776_ct_sct_unpinned_log_forgery.py`)**: Certificate Transparency (CT) missing pinned log-key SCT forgery vs. pinned CT log keys (`20/20` vs `0/20`).
- **C143 (`c143_wots_missing_checksum_forgery.py`)**: WOTS+ missing checksum-chain verification forward-hash forgery vs. full checksum chains (`20/20` vs `0/20`).
- **C632 (`c632_elgamal_small_subgroup_confinement.py`)**: ElGamal/DH small-subgroup confinement CRT private-key recovery vs. prime-order subgroup validation (`y^q == 1`).
- **C194 (`c194_aes_gcm_siv_polyval_key_reuse_forgery.py`)**: AES-GCM-SIV/POLYVAL auth-key `H` recovery and tag forgery under nonce/subkey reuse vs. per-nonce KDF isolation.
- **C449 (`c449_bls_rogue_key_pop_missing.py`)**: BLS aggregate signature rogue-key cancellation forgery vs. Proof-of-Possession (PoP) registration verification.
- **C633 (`c633_shamir_unverified_share_cheating.py`)**: Shamir Secret Sharing Tompa-Woll cheater delta bias vs. Feldman VSS commitment verification.
- **C502 (`c502_kyber_fo_implicit_rejection_oracle.py`)**: ML-KEM/Kyber FO explicit-rejection decapsulation oracle secret recovery vs. constant-time implicit rejection.
- **C865 (`c865_quadricentennial_milestone_gate.py`)**: Quadricentennial milestone meta-gate enforcing `>= 400` challenges, `0` failures, and version sync.
- **C589 (`c589_plonk_fiat_shamir_missing_public_inputs.py`)**: PLONK Fiat-Shamir missing public-input binding (Frozen Heart) forgery vs. full-transcript domain-separated binding.
- **C144 (`c144_hkdf_expand_info_ambiguity_confusion.py`)**: HKDF-Expand raw `info` concatenation cross-context key collision vs. canonical length-prefixed encoding.
- **C145 (`c145_siphash_key_recovery_short_rounds.py`)**: Reduced-round SipHash (`c=0, d=0`) 100% differential collision vs. full SipHash-2-4.
- **C28 (`c28_format_preserving_ff1_small_domain_cycle.py`)**: Small-domain FPE static-tweak codebook recovery vs. unique per-record tweak binding.
- **C815 (`c815_opaque_pake_unmasked_oprf_offline_dict.py`)**: OPAQUE/OPRF unblinded client offline dictionary & cross-account linkability vs. multiplicative blinding.
- **C380 (`c380_vrf_ecvrf_nonunique_cofactor_grinding.py`)**: ECVRF non-unique output grinding via low-order torsion point vs. prime-order subgroup validation.
- **C693 (`c693_noise_protocol_rekey_nonce_wraparound.py`)**: Noise Protocol nonce-counter wraparound keystream reuse vs. strict ceiling + automatic `Rekey()`.
- **C161 (`c161_argon2_zero_salt_lane_collision.py`)**: Memory-hard KDF static-salt/low-cost TMTO precomputation vs. unique 16-byte CSPRNG salts + strong scrypt cost.
- **C694 (`c694_mls_treekem_stale_leaf_key_reuse.py`)**: MLS TreeKEM stale-path removal PCS bypass vs. fresh direct-path secret rotation.
- **C381 (`c381_threshold_ecdsa_gg18_missing_paillier_range_proof.py`)**: Threshold ECDSA (GG18/BitForge-style) missing Paillier MtA range proof binary-search key extraction vs. strict ZK range proof.
- **C503 (`c503_ckks_fhe_li_micciancio_key_recovery.py`)**: CKKS approximate FHE unflooded decryption exact-error linear key recovery (Li-Micciancio) vs. post-decryption flooding noise.
- **C382 (`c382_signal_x3dh_missing_opk_replay.py`)**: Signal X3DH stripped-OPK initial handshake replay deriving identical root key vs. `(IK_A, EK_A)` replay cache.
- **C590 (`c590_bulletproofs_unconstrained_bit_decomposition.py`)**: Bulletproofs range-proof missing Booleanity constraint `b*(b-1)=0` infinite-mint negative-amount forgery vs. full bit-wire constraint.
- **C383 (`c383_frost_threshold_schnorr_drijvers_parallel.py`)**: FROST / MuSig1 unbound parallel-session nonce linearity key extraction vs. per-participant binding factor `rho_i`.
- **C91 (`c91_poseidon_sponge_capacity_overwrite_collision.py`)**: ZK-friendly sponge (Poseidon) capacity-lane overwrite instant collision vs. rate-only absorption.
- **C267 (`c267_blind_rsa_unblinded_factor_oracle_forgery.py`)**: Textbook Blind RSA homomorphic multiplicative forgery `S(m1*m2)` vs. RFC 9474 RSABSSA randomized PSS encoding.
- **C195 (`c195_aes_ocb2_minimal_block_forgery.py`)**: AES-OCB2 Inoue-Minematsu 1-block forgery (`p=1.0`) vs. OCB3 domain-separated tag.
- **C634 (`c634_verifiable_delay_function_pietrzak_soundness_bug.py`)**: Pietrzak VDF unpinned midpoint & sign-flip forgery vs. canonical midpoint-bound Fiat-Shamir verification.
- **C196 (`c196_chacha20_poly1305_invisible_salamanders.py`)**: AEAD non-key-committing "Invisible Salamanders" dual-key ciphertext vs. CTX key-committing tag.
- **C504 (`c504_falcon_ggh_parallelepiped_signature_leak.py`)**: GGH/NTRUSign parallelepiped transcript covariance leak (Nguyen-Regev) vs. isotropic Gaussian rejection sampling.
- **C591 (`c591_ring_signature_missing_key_image_double_spend.py`)**: Linkable ring signature torsion key-image double-spend vs. prime-order subgroup validation.
- **C821 (`c821_psi_ecdh_malicious_client_set_probing.py`)**: ECDH-PSI static-key membership probing vs. ephemeral per-session server secret rotation.
- **C505 (`c505_bike_qc_mdpc_decoding_failure_gjs_oracle.py`)**: BIKE/QC-MDPC decoding-failure distance-spectrum key recovery (GJS) vs. constant-time FO implicit rejection.
- **C695 (`c695_hpke_export_empty_context_cross_protocol.py`)**: HPKE (RFC 9180) empty exporter context cross-protocol key collision vs. domain-separated exporter labels.
- **C988 (`c988_webauthn_fido2_missing_rp_id_hash_phishing.py`)**: WebAuthn/FIDO2 missing `rpIdHash` & `UP` flag phishing acceptance vs. strict `rpIdHash` verification.
- **C635 (`c635_ot_chou_orlandi_missing_sender_check.py`)**: Chou-Orlandi Simplest OT missing receiver point validation (`B=1`, `B=A`) vs. prime-subgroup exclusion check.
- **C450 (`c450_kzg_missing_trusted_setup_tau_leak.py`)**: KZG polynomial commitment toxic-waste `tau` fake opening forgery vs. multi-party Powers-of-Tau ceremony.
- **C989 (`c989_tpm_ek_ak_missing_aik_quote_nonce_replay.py`)**: TPM 2.0 Remote Attestation quote replay without `extraData` nonce check vs. strict nonce+PCR verification.
- **C506 (`c506_uov_multivariate_oil_subspace_linear_leak.py`)**: Balanced Oil & Vinegar (`v=o`) Kipnis-Shamir invariant oil-subspace leak vs. unbalanced UOV (`v=2o`).
- **C636 (`c636_sse_deterministic_trapdoor_frequency_inference.py`)**: Deterministic SSE posting-list frequency-analysis keyword recovery vs. uniform-bucket padding.
- **C696 (`c696_ssh_terrapin_prefix_truncation_cve_2023_48795.py`)**: SSH Terrapin (CVE-2023-48795) sequence-number prefix truncation stripping `EXT_INFO` vs. `strict kex`.
- **C637 (`c637_paillier_threshold_missing_zero_share_check.py`)**: Threshold decryption corrupted partial share bias without ZK proof vs. Chaum-Pedersen DLEQ verification.
- **C697 (`c697_spake2_missing_identity_transcript_ukc.py`)**: SPAKE2 PAKE missing peer-identity transcript binding (UKS/reflection) vs. RFC 9382 canonical identity-bound transcript.
- **C384 (`c384_eddsa_batch_verify_small_weight_cancellation.py`)**: EdDSA/Schnorr unit-weight batch verification `+/-delta` error cancellation vs. fresh CSPRNG random weights.
- **C777 (`c777_ct_barrett_kyber_mod_reduce.py`)**: Constant-time C++20 Kyber/ML-KEM Barrett reduction (`c_ct_barrett_reduce_q3329`, `32769/32769` exact mod 3329).
- **C778 (`c778_ct_secure_zeroize_dead_store.py`)**: Compiler-safe C++20 `c_ct_secure_zeroize` (volatile + memory barrier anti-DSE) across 9 buffer sizes.
- **C779 (`c779_ct_select_u64_cmov_mask.py`)**: Branchless C++20 `c_ct_ge_u64` & `c_ct_clamp_u64` verified across 64-bit boundaries and 5,000 random triples.
- **C780 (`c780_ct_poly_ntt_butterfly_kyber.py`)**: Branchless C++20 `c_ct_kyber_ntt_butterfly` verified across 10,000 random `(a, b, zeta)` triples mod 3329.
- **C451 (`c451_verkle_tree_ipa_missing_domain_sep.py`)**: Verkle Tree / IPA missing role+depth domain separation inner/leaf collision vs. explicit domain-separated commitments.
- **C146 (`c146_cose_cbor_duplicate_map_key_bypass.py`)**: COSE/CBOR duplicate map-key header smuggling across parser mismatch vs. strict RFC 8949 duplicate-key rejection.
- **C731 (`c731_wireguard_cookie_reply_mac1_dos_bypass.py`)**: WireGuard-style DoS handshake flood without `mac2` cookie vs. stateless rotating-secret cookie verification.
- **C197 (`c197_acorn_ascon_nonce_misuse_state_recovery.py`)**: Ascon / duplex-sponge AEAD nonce-reuse first-block keystream leak vs. SIV synthetic nonce derivation.
- **C781 (`c781_ct_dilithium_mod_reduce.py`)**: Branchless C++20 Dilithium/ML-DSA modular reduction (`c_ct_reduce_q8380417`, `20,013` exact checks).
- **C782 (`c782_ct_gf256_aes_mul.py`)**: Table-free branchless C++20 AES GF(2^8) multiplication (`c_ct_gf256_mul`, exhaustive `65,536/65,536`).
- **C783 (`c783_ct_chacha20_quarter_round.py`)**: Branchless C++20 ChaCha20 ARX quarter-round (`c_ct_chacha20_qr`, RFC 8439 vector + `5,000` random states).
- **C732 (`c732_ct_asm_expanded_symbol_gate.py`)**: Expanded `verify-ct-asm` gate verifying all 21 scalar `c_ct_*` symbols compile with `0 jcc`.
- **C638 (`c638_shamir_zero_x_coordinate_secret_leak.py`)**: Shamir VSS 0-indexed `x=0` share leaking `f(0)=S` directly vs. 1-indexed non-zero coordinate validation.
- **C990 (`c990_saml_xml_signature_wrapping_xsw.py`)**: SAML / XML-DSig Signature Wrapping (XSW) doc-order vs. ref-ID confusion vs. strict single-ref verification.
- **C698 (`c698_double_ratchet_skipped_key_dos.py`)**: Signal Double Ratchet unbounded skipped-message-key DoS vs. `MAX_SKIP=1000` ceiling.
- **C991 (`c991_kerberos_asrep_roasting_preauth_disabled.py`)**: Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) offline cracking vs. `PA-ENC-TIMESTAMP` pre-auth enforcement.
- **C784 (`c784_ct_x25519_scalar_clamp.py`)**: Branchless C++20 RFC 7748 X25519 scalar clamping (`c_ct_x25519_clamp_scalar`, `5,000` scalars).
- **C785 (`c785_ct_cmov_bytes_mask.py`)**: Masked C++20 CT byte-array conditional copy (`c_ct_cmov_bytes`, `1,000` random buffers).
- **C786 (`c786_ct_parity_u64_branchless.py`)**: Branchless C++20 64-bit XOR-fold parity (`c_ct_parity_u64`, `10,009` checks).
- **C787 (`c787_ct_abs_i64_branchless.py`)**: Branchless C++20 signed 64-bit `abs` (`c_ct_abs_i64`, `10,009` checks; `verify-ct-asm` expanded to 24 `0 jcc` symbols).
- **C992 (`c992_dnssec_nsec_zone_walking.py`)**: DNSSEC `NSEC` plaintext zone-walking enumeration vs. salted `NSEC3` (RFC 5155).
- **C699 (`c699_oauth2_pkce_downgrade_bypass.py`)**: OAuth 2.0 PKCE `plain` downgrade & missing verifier bypass vs. strict `S256` enforcement.
- **C993 (`c993_bip32_nonhardened_parent_key_recovery.py`)**: BIP-32 HD wallet non-hardened child-to-parent master key recovery vs. hardened derivation (`i >= 2^31`).
- **C994 (`c994_acme_http01_missing_key_auth_thumbprint.py`)**: ACME (RFC 8555) HTTP-01 missing JWK thumbprint binding hijack vs. full key-authorization verification.
- **C788 (`c788_ct_sha256_round_step.py`)**: Branchless C++20 FIPS 180-4 SHA-256 round step (`c_ct_sha256_round_step`, `5,000` random states).
- **C789 (`c789_ct_keccak_chi_row.py`)**: Branchless C++20 FIPS 202 Keccak-f[1600] Chi row step (`c_ct_keccak_chi_row`, `10,000` 320-bit rows).
- **C790 (`c790_ct_bitrev_bswap64.py`)**: Branchless C++20 64-bit bit-reversal (`c_ct_bitrev64`, `10,006` exact & involution checks).
- **C791 (`c791_ct_cneg_mod64.py`)**: Branchless C++20 conditional modular negation (`c_ct_cneg_mod64`, `10,010` checks; `verify-ct-asm` expanded to 28 `0 jcc` symbols).
- **C639 (`c639_lagrange_duplicate_index_zero_div.py`)**: Threshold Lagrange duplicate-index combiner crash vs. distinct non-zero index validation.
- **C995 (`c995_age_stanza_file_key_reuse_cross_file.py`)**: Hybrid file-encryption (`age`-style) reused `file_key`+nonce chunk-0 leak vs. per-file CSPRNG keys.
- **C996 (`c996_webauthn_signcount_rollback_clone.py`)**: WebAuthn / Passkey `signCount` rollback clone bypass vs. strict monotonic counter enforcement.
- **C997 (`c997_ntlm_relay_missing_mic_channel_binding.py`)**: NTLMv2 relay across TLS sessions without CBT vs. EPA TLS Channel-Binding Token verification.
- **C385 (`c385_smart_anomalous_curve_padic_dlog.py`)**: Smart's p-adic Hensel-lift attack solving ECDLP in O(log p) on anomalous curves (`#E(F_p) = p`) vs. non-anomalous validation.
- **C315 (`c315_merkle_hellman_knapsack_lll_recovery.py`)**: Merkle-Hellman low-density (`d < 0.941`) superincreasing knapsack inversion vs. modern lattice KEMs.
- **C316 (`c316_rsa_boneh_glenn_partial_key_exposure_lsb.py`)**: RSA partial key exposure (known LSBs of `d` factoring `N` via Boneh-Durfee-Frankel relation).
- **C386 (`c386_ecdsa_polynonce_quadratic_relation_recovery.py`)**: ECDSA affine/polynonce recurrence algebraic key recovery vs. RFC 6979 deterministic nonces.
- **C29 (`c29_aes_impossible_differential_4round_distinguisher.py`)**: Reduced-round AES MDS impossible-zero differential distinguisher vs. random/full-round AES.
- **C60 (`c60_salsa20_differential_bias_3round_distinguisher.py`)**: Reduced-round Salsa20/1 differential bias distinguisher (`200/200`) vs. full Salsa20/20 (`0/200`).
- **C268 (`c268_rsa_wiener_large_e_continued_fractions.py`)**: Small-`d` 1024-bit RSA continued-fraction factoring (Wiener) vs. standard `e=65537`.
- **C147 (`c147_pedersen_commitment_discrete_log_trapdoor_break.py`)**: Pedersen commitment known `log_g(h)` trapdoor equivocation vs. NUMS hash-to-group generator.
- **C269 (`c269_pollard_kangaroo_bounded_dlog.py`)**: Pollard's Kangaroo (Lambda) bounded-range DLOG recovery in `O(sqrt(W))` vs. full-range 256-bit scalars.
- **C387 (`c387_babystep_giantstep_ecdlp_small_subgroup.py`)**: Shanks Baby-Step Giant-Step (BSGS) exact ECDLP solver on `E(F_65537)` vs. 256-bit curves.
- **C270 (`c270_williams_p_plus_1_lucas_factoring.py`)**: Williams' `p+1` Lucas-sequence factoring of RSA modulus with smooth `p+1` vs. strong primes.
- **C61 (`c61_berlekamp_massey_lfsr_keystream_recovery.py`)**: Berlekamp-Massey exact degree-16 LFSR synthesis from `2L` bits predicting `100/100` future bits.
- **C62 (`c62_rc4_fluhrer_mantin_shamir_key_bias.py`)**: RC4 Mantin-Shamir second-byte bias (`P(Z_2=0) ~ 2/256`) distinguisher vs. uniform stream.
- **C640 (`c640_elgamal_malleable_ciphertext_homomorphism.py`)**: ElGamal multiplicative ciphertext malleability CCA decryption vs. ECIES MAC authentication.
- **C271 (`c271_rsa_rabin_chosen_ciphertext_root_factoring.py`)**: Rabin cryptosystem CCA square-root factoring via `gcd(r - s, N)` vs. Rabin-OAEP padding.
- **C388 (`c388_ecdsa_lattice_biased_msb_hnp_2d.py`)**: ECDSA Hidden Number Problem (HNP) 2D Lagrange-Gauss lattice reduction key recovery from MSB-biased nonces.
- **C389 (`c389_ecdsa_psychic_signature_zero_r_cve_2022_21449.py`)**: Java Psychic Signatures (CVE-2022-21449) forging ANY ECDSA signature with `(0, 0)` vs. strict `1 <= r, s < n`.
- **C272 (`c272_rsa_bleichenbacher_06_cube_root_forge.py`)**: Bleichenbacher '06 forging RSA-2048 `e=3` signatures via integer cube root (zero key knowledge) vs. strict PKCS#1 v1.5.
- **C700 (`c700_crime_breach_compression_oracle_secret_recovery.py`)**: CRIME / BREACH decrypting AES-256-GCM traffic byte-by-byte via ciphertext length alone vs. disabling compression.
- **C390 (`c390_dsks_ecdsa_public_key_recovery_claim.py`)**: Duplicate-Signature Key Selection (DSKS) crafting `pk_bob != pk_alice` verifying Alice's exact `(r, s)` vs. `H(pk || m)`.
- **C92 (`c92_merkle_damgard_herding_nostradamus.py`)**: Kelsey-Kohno Nostradamus/Herding attack funneling post-event prefix into a pre-committed hash via 16-leaf diamond.
- **C93 (`c93_polyglot_collision_dual_execution_branch.py`)**: Polyglot hash collision executing opposite payloads under the exact same weak-MD digest vs. SHA-256.
- **C641 (`c641_shamir_blind_homomorphic_secret_mutation.py`)**: Shamir blind homomorphic share transformation mutating `S -> 2S+777` without reconstructing `S` vs. Feldman VSS.
- **C507 (`c507_quantum_grover_amplitude_amplification_sqrt_search.py`)**: Grover's quantum amplitude amplification finding a 10-bit key in 25 queries (`p > 0.999` vs. `0.024` classical).
- **C51 (`c51_aes_ecb_penguin_structural_leak.py`)**: The ECB Penguin leaking 64/64 silhouette pixels through unbroken AES-256 vs. randomized-IV CTR.
- **C273 (`c273_rsa_parity_lsb_binary_search_decrypt.py`)**: 1-bit RSA parity oracle decrypting 256-bit RSA ciphertext via binary search vs. RSA-OAEP.
- **C94 (`c94_joux_multicollision_2k_collisions_in_k_steps.py`)**: Joux's multicollision building `2^16 = 65,536` colliding messages in 16 steps vs. SHA-256.
- **C111 (`c111_sha1_shambles_chosen_prefix_cert_collision.py`)**: Chosen-prefix certificate collision with predictable CA serials vs. 64-bit CSPRNG serials + SHA-256.
- **C198 (`c198_aes_gcm_short_tag_truncation_forgery.py`)**: Truncated 12-bit AES-GCM tag forgery (Ferguson principle) vs. full 128-bit tags.
- **C391 (`c391_ecdh_twist_security_invalid_curve_leak.py`)**: Quadratic-twist CRT private-key extraction using off-curve points vs. on-curve/twist-secure validation.
- **C822 (`c822_bellcore_single_bit_fault_factors_rsa.py`)**: Single-bit RAM fault in `sq` factoring 512-bit RSA in 1 GCD (Bellcore) vs. verify-before-release.
- **C998 (`c998_zip_crc32_known_plaintext_key_recovery.py`)**: Legacy PKZIP Biham-Kocher backward CRC32+LCG 96-bit key-state inversion from 12 known bytes.
- **C317 (`c317_rsa_coppersmith_franklin_reiter_affine_gcd.py`)**: Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD.
- **C866 (`c866_quincentennial_milestone_gate.py`)**: Quincentennial Milestone Integrity & Coverage Gate (C1-C500).
- **C461 (`c461_fhe_bgv_noise_flooding_overflow_wrap.py`)**: BGV/BFV FHE Noise-Budget Overflow Wraparound Decryption Corruption.
- **C543 (`c543_zk_snark_underconstrained_iszero_gadget.py`)**: ZK-SNARK Underconstrained IsZero Gadget Witness Forgery.
- **C544 (`c544_zk_stark_fri_low_degree_grinding_weak_pow.py`)**: STARK FRI Low-Degree Proof Grinding Without PoW Nonce.
- **C442 (`c442_pairing_bls12_381_subgroup_check_missing.py`)**: Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery.
- **C333 (`c333_ecdsa_sighash_single_bug_bitcoin_zero_hash.py`)**: Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug.
- **C326 (`c326_rsa_roca_coppersmith_primorial_fingerprint.py`)**: ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting.
- **C733 (`c733_aes_cbc_lucky13_mac_then_encrypt_timing.py`)**: Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing.
- **C274 (`c274_tls_drown_sslv2_bleichenbacher_cross_protocol.py`)**: DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack.
- **C392 (`c392_tls_logjam_512bit_export_dh_downgrade.py`)**: Logjam (CVE-2015-4000) 512-bit Export DH Downgrade & Precomputation.
- **C275 (`c275_tls_freak_export_rsa_512_factoring.py`)**: FREAK (CVE-2015-0204) Export RSA-512 Key-Exchange Downgrade.
- **C999 (`c999_jwt_kid_sql_injection_key_confusion.py`)**: JWT `kid` Header Path-Traversal / SQLi Key Confusion.
- **C1055 (`c1055_jwt_jku_untrusted_jwks_ssrf_forgery.py`)**: JWT `jku` Untrusted JWKS URL Forgery.
- **C52 (`c52_pgp_efail_cfb_malleability_exfiltration.py`)**: EFAIL OpenPGP CFB Gadget Malleability Exfiltration.
- **C30 (`c30_ssh_cbc_plaintext_recovery_cpni_2008.py`)**: SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle.
- **C792 (`c792_hmac_truncated_1byte_timing_oracle.py`)**: 8-Bit Truncated MAC Online Forgery (1/256 Success).
- **C871 (`c871_x509_null_byte_cn_spoofing_moxie.py`)**: X.509 Null-Byte CommonName Spoofing (`bank.com.evil.com`).
- **C810 (`c810_ecdsa_minerva_bitlength_timing_hnp.py`)**: Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing Leak.
- **C793 (`c793_tpm_fail_ecdsa_timing_leak.py`)**: TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel.
- **C794 (`c794_kyber_slash_division_timing_oracle.py`)**: KyberSlash Variable-Time Division in ML-KEM Decapsulation.
- **C795 (`c795_rsa_marvin_pkcs1_v15_timing_oracle.py`)**: Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression.
- **C199 (`c199_aes_xts_sector_tweak_reuse_malleability.py`)**: Disk Encryption AES-XTS Snapshot-Diff Malleability.
- **C334 (`c334_ecdsa_secp256k1_endomorphism_glv_check.py`)**: secp256k1 GLV Endomorphism Cube-Root-of-Unity Verification.
- **C335 (`c335_ed25519_zip215_cofactor_ambiguity_split.py`)**: Ed25519 ZIP-215 vs. Strict Consensus Chain-Split Edge Case.
- **C393 (`c393_schnorr_taproot_tweak_missing_even_y.py`)**: BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch.
- **C701 (`c701_post_quantum_hybrid_combiner_downgrade.py`)**: Hybrid PQ+Classical KEM Combiner Missing Transcript Binding.
- **C224 (`c224_rsa_bleichenbacher_million_msg_interval_shrink.py`)**: Bleichenbacher Million-Message Interval Shrinkage.
- **C734 (`c734_ecdsa_ladderleak_1bit_nonce_fourier.py`)**: ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery.
- **C200 (`c200_chacha20_poly1305_r_clamp_verification.py`)**: RFC 8439 Poly1305 Key-Clamping Bitmask Verification.
- **C394 (`c394_x25519_all_zero_shared_secret_check.py`)**: RFC 7748 X25519 All-Zero Low-Order Shared Secret Rejection.
- **C336 (`c336_ed448_goldilocks_cofactor_4_validation.py`)**: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection.
- **C337 (`c337_secp256r1_invalid_point_infinity_bypass.py`)**: NIST P-256 Point-at-Infinity Public Key Verification Bypass.
- **C702 (`c702_tls13_0rtt_replay_anti_replay_cache.py`)**: TLS 1.3 0-RTT Early-Data Replay Attack vs. Single-Use Ticket Cache.
- **C703 (`c703_quic_initial_packet_amplification_3x_cap.py`)**: QUIC (RFC 9000) Anti-Amplification 3x Limit Bypass.
- **C662 (`c662_dtls_cookie_exchange_stateless_dos.py`)**: DTLS 1.3 Stateless HelloRetryRequest Cookie DoS Protection.
- **C704 (`c704_http3_qpack_compression_breach_sidechannel.py`)**: HTTP/3 QPACK Dynamic-Table Compression Side-Channel.
- **C705 (`c705_grpc_mtls_missing_san_uri_verification.py`)**: mTLS / SPIFFE Missing SAN URI Identity Verification.
- **C1000 (`c1000_ocsp_stapling_expired_response_replay.py`)**: OCSP Stapling Expired `nextUpdate` Revoked-Cert Replay.
- **C706 (`c706_crl_missing_crl_number_rollback.py`)**: X.509 CRL Rollback Attack via Ignored `cRLNumber`.
- **C796 (`c796_ct_gossip_split_view_sth_equivocation.py`)**: Certificate Transparency Split-View STH Equivocation Detection.
- **C1056 (`c1056_sigstore_fulcio_rekor_missing_inclusion.py`)**: Sigstore / Rekor Missing Transparency-Log Inclusion Proof.
- **C1057 (`c1057_tuf_freeze_attack_missing_timestamp_exp.py`)**: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry.
- **C1001 (`c1001_tuf_mix_and_match_snapshot_mismatch.py`)**: TUF Mix-and-Match Attack Without Snapshot Metadata Binding.
- **C1002 (`c1002_slsa_provenance_unpinned_builder_id.py`)**: SLSA Build Provenance Unpinned `builder.id` Spoofing.
- **C1003 (`c1003_cosign_keyless_missing_oidc_issuer_pin.py`)**: Keyless Cosign Missing OIDC Issuer & Subject Pinning.
- **C276 (`c276_hsm_pkcs11_cka_extractable_wrap_leak.py`)**: PKCS#11 HSM `CKA_WRAP` + `CKA_DECRYPT` Key-Extraction Conflict.
- **C1004 (`c1004_sgx_enclave_missing_mrenclave_check.py`)**: TEE / SGX Remote Attestation Missing `MRENCLAVE` Pinning.
- **C1005 (`c1005_amd_sev_snp_missing_tcb_version_check.py`)**: AMD SEV-SNP Attestation Missing Minimum `TCB_VERSION` Check.
- **C812 (`c812_smartcard_emv_pin_verify_mitm_bypass.py`)**: EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify Spoofing.
- **C663 (`c663_bluetooth_ble_knob_entropy_downgrade.py`)**: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade.
- **C867 (`c867_milestone_integrity_gate.py`)**: 550-Challenge Milestone Integrity & Coverage Gate (C1-C550).
- **C797 (`c797_wpa3_dragonblood_timing_sidechannel.py`)**: WPA3 Dragonblood (CVE-2019-9494) SAE Hunt-and-Peck Timing Leak.
- **C1006 (`c1006_wpa2_krack_ptk_nonce_reinstall_zero.py`)**: WPA2 KRACK (CVE-2017-13077) 4-Way Handshake Message-3 Nonce Reset.
- **C201 (`c201_macsec_pn_exhaustion_sak_rotation.py`)**: MACsec (802.1AE) 32-Bit Packet-Number Exhaustion Without XPN/SAK Rotation.
- **C707 (`c707_ipsec_ikev2_null_auth_downgrade.py`)**: IPsec IKEv2 Missing `AUTH` Payload Method Pinning.
- **C708 (`c708_bgpsec_rpki_roa_missing_maxlength.py`)**: RPKI ROA `maxLength` Sub-Prefix Hijack Validation.
- **C735 (`c735_tor_onion_v3_key_blinding_unlinkability.py`)**: Tor v3 Onion Service Periodic Key Blinding Unlinkability.
- **C1007 (`c1007_zcash_sapling_diversified_base_check.py`)**: Zcash Sapling Diversified Generator Non-Identity Check.
- **C592 (`c592_monero_bulletproof_plus_transcript_sep.py`)**: Monero Bulletproofs+ Multi-Output Transcript Domain Separation.
- **C872 (`c872_ethereum_ecrecover_zero_address_bypass.py`)**: Ethereum `ecrecover` Returning `0x0` Address Bypass.
- **C1008 (`c1008_eip712_missing_chainid_cross_chain_replay.py`)**: EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay.
- **C873 (`c873_erc2612_permit_missing_nonce_replay.py`)**: ERC-2612 `permit()` Missing Nonce Increment Replay.
- **C395 (`c395_solana_ed25519_sysvar_missing_program_id.py`)**: Solana Ed25519 Precompile Missing Instruction Program-ID Check.
- **C508 (`c508_cosmos_ibc_light_client_untrusted_header.py`)**: IBC Light Client Missing Trust-Period Expiry Check.
- **C114 (`c114_starknet_cairo_pedersen_shift_point.py`)**: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding.
- **C338 (`c338_circom_eddsa_babyjubjub_cofactor_8.py`)**: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA.
- **C593 (`c593_halo2_ipa_missing_blind_zero_knowledge.py`)**: Halo2 / IPA Polynomial Commitment Missing Blinding Factor.
- **C594 (`c594_nova_folding_missing_cross_term_commit.py`)**: Nova IVC Folding Scheme Missing Cross-Term `T` Commitment.
- **C545 (`c545_groth16_malleability_r_s_rescaling.py`)**: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling.
- **C595 (`c595_plonk_permutation_copy_constraint_missing.py`)**: PLONK Missing Copy-Constraint Wiring Forgery.
- **C609 (`c609_lookup_plookup_missing_table_commitment.py`)**: Plookup / Caulk Missing Preprocessed Table Commitment Binding.
- **C509 (`c509_dilithium_mldsa_hint_weight_overflow.py`)**: ML-DSA (FIPS 204) Signature Hint-Vector Weight Overflow Forgery.
- **C462 (`c462_falcon_ffsampling_floating_point_drift.py`)**: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift.
- **C510 (`c510_sphincs_slh_dsa_fors_few_time_reuse.py`)**: SLH-DSA (FIPS 205) FORS Few-Time Signature Index Reuse.
- **C538 (`c538_xmss_stateful_ots_index_rollback_vm.py`)**: XMSS / LMS Stateful Hash-Based Signature VM-Snapshot Index Rollback.
- **C531 (`c531_classic_mceliece_goppa_support_leak.py`)**: Classic McEliece Secret Goppa Support Permutation Leakage.
- **C511 (`c511_hqc_decryption_failure_amplification.py`)**: HQC Code-Based KEM Multi-Ciphertext Decoding Failure Check.
- **C452 (`c452_sqisign_isogeny_backtracking_leak.py`)**: SQIsign Isogeny Signature Backtracking-Step Leakage.
- **C512 (`c512_fhe_tfhe_bootstrapping_lut_noise.py`)**: TFHE Programmable Bootstrapping Test-Polynomial Rounding Margin.
- **C642 (`c642_mpc_spdz_missing_mac_check_active_cheat.py`)**: SPDZ Dishonest-Majority MPC Missing Global MAC Check.
- **C612 (`c612_garbled_circuits_free_xor_delta_lsb.py`)**: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement.
- **C643 (`c643_oblivious_ram_path_oram_stash_overflow.py`)**: Path ORAM Stash-Size Side-Channel Leakage.
- **C31 (`c31_differential_privacy_laplace_float_snap.py`)**: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov).
- **C1009 (`c1009_federated_learning_gradient_inversion_dlg.py`)**: Federated Learning Deep Leakage from Gradients (Single-Batch Inversion).
- **C339 (`c339_blind_ecdsa_ros_concurrent_sessions.py`)**: Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions).
- **C396 (`c396_vdf_wesolowski_small_order_element_forgery.py`)**: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery.
- **C225 (`c225_accumulators_rsa_missing_coprime_poe.py`)**: RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check.
- **C644 (`c644_verifiable_encryption_missing_dleq_binding.py`)**: Verifiable Encryption Missing Ciphertext-to-Commitment Binding.
- **C645 (`c645_group_signature_revocation_list_bypass.py`)**: Group Signature Missing Revocation-List Check.
- **C646 (`c646_attribute_based_encryption_collusion_test.py`)**: ABE (CP-ABE) User Collusion Resistance Randomization Check.
- **C647 (`c647_proxy_reencryption_bidirectional_abuse.py`)**: Proxy Re-Encryption (PRE) Unintended Bidirectional Key Reversal.
- **C648 (`c648_timelock_puzzle_rsw_missing_phi_wipe.py`)**: RSW Time-Lock Puzzle Leaked `phi(N)` Trapdoor Bypass.
- **C649 (`c649_commit_reveal_front_running_missing_salt.py`)**: Commit-Reveal Auction Front-Running Without High-Entropy Salt.
- **C650 (`c650_sealed_bid_auction_missing_deposit_abort.py`)**: Sealed-Bid Commit-Reveal Free-Option Abort Attack.
- **C651 (`c651_randomness_beacon_last_revealer_bias.py`)**: Commit-Reveal Randomness Beacon Last-Revealer 1-Bit Bias.
- **C453 (`c453_threshold_bls_dkg_missing_complaint_phase.py`)**: Threshold BLS DKG Missing Complaint / Qualification Phase.
- **C613 (`c613_secret_sharing_proactive_refresh_zero_poly.py`)**: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug.
- **C798 (`c798_hw_aes_cache_evict_reload_t_table.py`)**: AES T-Table Cache-Timing Side-Channel vs. Constant-Time Bit-Sliced / AES-NI.
- **C1010 (`c1010_spectre_v1_bounds_check_bypass_mask.py`)**: Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking.
- **C513 (`c513_quantum_shor_period_finding_modular_order.py`)**: Shor's Algorithm Exact Modular Order Finding (`a^r == 1 mod N`) & Factoring.
- **C868 (`c868_sexcentennial_milestone_gate.py`)**: Sexcentennial Milestone Integrity & Coverage Gate (C1-C600).

## Frontier Wave: Advanced ZK, PQC/Quantum & Cryptographic Engineering (`C601`–`C615`)

| ID | Challenge | Domain | Root Cause | Remediation |
|---|---|---|---|---|
| **C596** | `c596_zk_r1cs_underconstrained_num2bits_alias.py` | Advanced ZK | `Num2Bits` missing `< p` range check allows `x + p` field-wrap aliasing | Use canonical `Num2Bits_strict` (`< p` comparator) |
| **C610** | `c610_zk_fri_low_degree_proximity_gap_forgery.py` | Advanced ZK | Fixed/predictable FRI folding challenge `alpha` lets high-deg poly cancel | Derive `alpha` via Fiat-Shamir over committed Merkle root |
| **C597** | `c597_zk_stark_air_missing_boundary_constraint.py` | Advanced ZK | STARK AIR omits final boundary constraint, accepting forged public output | Enforce initial, transition, and final boundary constraints |
| **C598** | `c598_zk_logup_multiplicity_overflow_soundness.py` | Advanced ZK | LogUp multiplicity wrap-around mod `p` cancels bogus witness entries | Enforce `witness_len < p` and range-check `0 <= m_j <= witness_len` |
| **C202** | `c202_zk_recursive_snark_frozen_heart_fiat_shamir.py` | Advanced ZK | Recursive SNARK Fiat-Shamir omits `pub_in`, allowing statement replay | Absorb `VK || pub_in || R` into Fiat-Shamir transcript |
| **C514** | `c514_pqc_uov_kipnis_shamir_oil_subspace.py` | PQC / Algebraic | Balanced OV (`v = o`) leaves oil subspace invariant under `P1^-1 * P2` | Use unbalanced UOV (`v >= 2*o`) |
| **C515** | `c515_pqc_ntru_overstretched_subfield_norm_leak.py` | PQC / Algebraic | Overstretched NTRU modulus `q >> N^2` leaks short vector via subfield norm | Keep NTRU modulus tight (`q ~ O(N)`) |
| **C516** | `c516_pqc_rlwe_non_spherical_error_bias_distinguisher.py` | PQC / Algebraic | Non-zero-mean LWE error distribution creates trivial distinguisher | Sample noise from zero-mean Centered Binomial Distribution (CBD) |
| **C32** | `c32_quantum_simon_even_mansour_period_recovery.py` | Quantum | 1-round Even-Mansour has hidden XOR period `k1` recoverable in `O(n)` Simon queries | Use multi-round Q2-secure constructions / larger block sizes |
| **C463** | `c463_pqc_qrom_fiat_shamir_rewinding_trapdoor.py` | PQC / Quantum | Non-collapsing / truncated commitment breaks QROM Fiat-Shamir binding | Use full-width collapsing hash commitments (SHA-256) |
| **C709** | `c709_asn1_ber_vs_der_signature_malleability.py` | Crypto Eng | Lax BER parser accepts redundant leading `0x00` in ECDSA signatures | Enforce strict canonical DER (BIP-66) |
| **C1011** | `c1011_x509_name_constraints_san_cn_bypass.py` | Crypto Eng | Checking Name Constraints only against `CN` misses rogue `SAN` dNSNames | Validate every `SAN` dNSName per RFC 5280 §4.2.1.10 |
| **C33** | `c33_openpgp_efail_cfb_malleability_gadget.py` | Crypto Eng | Unauthenticated OpenPGP CFB allows known-plaintext XOR gadget injection | Mandate AEAD or strict MDC verification |
| **C63** | `c63_dual_ec_drbg_backdoor_state_recovery.py` | Crypto Eng | Kleptographic `P = e * Q` trapdoor recovers next Dual_EC_DRBG state from `r0` | Use NIST SP 800-90A `CTR_DRBG` or `Hash_DRBG` |
| **C277** | `c277_pkcs11_hsm_wrap_key_attribute_oracle.py` | Crypto Eng | `CKA_EXTRACTABLE=True` + untrusted `CKA_WRAP` key leaks `CKA_SENSITIVE` key | Set `CKA_EXTRACTABLE=False` or `CKA_WRAP_WITH_TRUSTED=True` |

## Frontier Wave 2: Hardware/Silicon, MPC/Threshold/FHE & E2EE/Identity (`C616`–`C630`)

| ID | Challenge | Domain | Root Cause | Remediation |
|---|---|---|---|---|
| **C823** | `c823_hw_aes_dfa_piret_quisquater_last_round_fault.py` | Hardware / Silicon | Last-round AES byte fault collapses 256 key candidates to unique byte | Redundant computation / fault-detection before output |
| **C824** | `c824_hw_ed25519_deterministic_nonce_fault_recovery.py` | Hardware / Silicon | Single fault on Ed25519 hash `h` with deterministic `r` leaks scalar `a` | Verify-after-sign (`S*B == R + h*A`) before release |
| **C799** | `c799_hw_hertzbleed_dvfs_frequency_throttling_leak.py` | Hardware / Silicon | DVFS frequency throttling leaks Hamming weight via wall-clock timing | Dual-rail / constant-Hamming-weight masking |
| **C825** | `c825_hw_masked_b2a_glitch_probing_leak.py` | Hardware / Silicon | Combinational glitch recombines 1st-order masked shares `(x0, x1)` | Pipeline register barrier (DOM / TI) |
| **C826** | `c826_hw_second_order_cpa_masked_aes_sbox.py` | Hardware / Silicon | 2nd-order centered-product CPA breaks 1st-order Boolean masking | 2nd-order (3-share) masking |
| **C397** | `c397_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py` | MPC / Threshold | Small-factor Paillier modulus `N` without `fac` ZK proof leaks share via CRT | CGGMP21 Paillier-Blum + no-small-factors ZK proofs |
| **C652** | `c652_mpc_frost_musig2_rogue_key_aggregation.py` | MPC / Threshold | Naive Schnorr multisig `X1 * X2` allows rogue-key cancellation `g^d * X1^-1` | MuSig2/FROST KeyAgg coefficients `a_i = H(L || X_i)` |
| **C517** | `c517_fhe_ckks_ind_cpad_approximate_key_recovery.py` | FHE | CKKS approximate decryption leaks exact noise `e`, recovering `s` in 1 query | Statistical noise-flooding (smudging) before decryption |
| **C653** | `c653_mpc_ot_chou_orlandi_malleability_check.py` | MPC / OT | Chou-Orlandi OT without subgroup check accepts `B = 1` collapsing `k0` | Enforce `1 < B < p` and `B^q == 1` + transcript KDF |
| **C614** | `c614_mpc_psi_ca_malicious_receiver_size_probe.py` | MPC / PSI | Undeduplicated PSI-CA receiver multiset amplifies membership signal | Deduplicate receiver inputs / OPRF set-uniqueness |
| **C710** | `c710_e2ee_mls_treekem_blank_node_epoch_fork.py` | E2EE / MLS | MLS epoch derivation omitting `tree_hash` allows Delivery Service group fork | Bind full RFC 9420 `GroupContext` (`tree_hash`, `epoch`) |
| **C398** | `c398_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py` | E2EE / PQXDH | Naive `H(ss1 || ss2)` hybrid KEM combiner fails IND-CCA2 on malleable `ct1` | X-Wing combiner `H(ss1 || ss2 || ct1 || ct2 || pk)` |
| **C1012** | `c1012_auth_webauthn_fido2_rpid_origin_confusion.py` | Identity / FIDO2 | WebAuthn verifier skipping `rpIdHash` and `origin` accepts phishing replay | Verify `rpIdHash == SHA256(rpId)`, `origin`, and `UP` bit |
| **C711** | `c711_auth_oauth2_pkce_downgrade_plain_bypass.py` | Identity / OAuth2 | PKCE server accepting `plain` downgrade lets intercepted challenge redeem code | Mandate `S256` and reject `plain` / missing verifier |
| **C712** | `c712_auth_opaque_pake_error_oracle_enumeration.py` | Identity / PAKE | Distinct `USER_NOT_FOUND` error in OPAQUE enables account enumeration | Return deterministic fake-envelope response from server seed |

## Multi-Stage Exploit-Chain Suite (`C631`–`C638`)

| ID | Challenge | Chain | Defense-in-Depth Gate |
|---|---|---|---|
| **C838** | `c838_chain_enterprise_sso_identity_takeover.py` | `C712 → C711 → C999 → C1012` | Fixing any stage 1..4 breaks SSO takeover |
| **C839** | `c839_chain_pki_tls_downgrade_replay.py` | `C1011 → C224 → C702` | Fixing any stage 1..3 breaks PKI/TLS replay |
| **C840** | `c840_chain_silicon_to_hsm_key_extraction.py` | `C799 → C824 → C277` | Fixing any stage 1..3 breaks HSM extraction |
| **C841** | `c841_chain_zk_rollup_l2_bridge_drain.py` | `C596 → C202 → C597 → C1008` | Fixing any stage 1..4 breaks L2 bridge drain |
| **C842** | `c842_chain_threshold_custody_wallet_drain.py` | `C397 → C652 → C709` | Fixing any stage 1..3 breaks custody drain |
| **C843** | `c843_chain_e2ee_group_messaging_silent_wiretap.py` | `C398 → C710 → C698` | Fixing any stage 1..3 breaks silent wiretap |
| **C844** | `c844_chain_kleptographic_rng_pqc_compromise.py` | `C63 → C516 → C514` | Fixing any stage 1..3 breaks RNG→PQC chain |
| **C845** | `c845_chain_encrypted_mail_storage_exfiltration.py` | `C33 → C189 → C792` | Fixing any stage 1..3 breaks exfiltration |
| **C846** | `c846_chain_classic_rsa_key_recovery_forgery.py` | `C285 → C816 → C287 → C36` | Fixing any stage 1..4 breaks RSA/CBC chain |
| **C847** | `c847_chain_classic_ecdsa_nonce_to_wallet.py` | `C55/C418 → C415 → C346` | Fixing any stage 1..3 breaks ECDSA wallet chain |
| **C848** | `c848_chain_classic_aead_mac_collapse.py` | `C105 → C215 → C14 → C807` | Fixing any stage 1..4 breaks AEAD/MAC collapse |
| **C849** | `c849_chain_classic_dh_subgroup_ssh_hijack.py` | `C416 → C419/C417 → C682` | Fixing any stage 1..3 breaks DH/SSH hijack |
| **C850** | `c850_chain_classic_lattice_coppersmith_exposure.py` | `C237 → C319 → C320` | Fixing any stage 1..3 breaks RSA-lattice chain |
| **C851** | `c851_chain_classic_sidechannel_to_ecdsa_key.py` | `C806 → C811 → C774` | Fixing any stage 1..3 breaks side-channel HNP chain |
| **C852** | `c852_chain_web_jwt_cose_kerberos_escalation.py` | `C146 → C991 → C27 → C999` | Fixing any stage 1..4 breaks enterprise auth chain |
| **C853** | `c853_chain_aead_stream_compression_oracle.py` | `C186 → C194 → C704 → C703` | Fixing any stage 1..4 breaks transport/QPACK chain |
| **C854** | `c854_chain_supply_chain_sigstore_tuf_takeover.py` | `C1056 → C1057 → C1001` | Fixing any stage 1..3 breaks supply-chain takeover |
| **C855** | `c855_chain_wireless_ble_wpa_emv_downgrade.py` | `C812 → C663 → C797 → C1006` | Fixing any stage 1..4 breaks wireless/EMV chain |
| **C856** | `c856_chain_web3_ecrecover_permit_groth16_exploit.py` | `C872 → C873 → C545 → C609` | Fixing any stage 1..4 breaks Web3/Groth16 chain |
| **C857** | `c857_chain_ai_dp_mpc_beacon_manipulation.py` | `C642 → C31 → C1009 → C651` | Fixing any stage 1..4 breaks AI/DP/MPC/beacon chain |

## Next-Horizon Wave: TEEs, Code/Isogeny PQC, KZG/Folding, Cloud/SAML/C2PA & Compiler CT (`C651`–`C660`)

| ID | Challenge | Domain | Root Cause | Remediation |
|---|---|---|---|---|
| **C1013** | `c1013_hw_tee_sgx_sev_attestation_quote_replay.py` | Hardware / TEE | TEE quote verifier omits fresh challenge `nonce` in `report_data` | Verify `report_data == SHA256(nonce)` + `MRENCLAVE` |
| **C813** | `c813_hw_tee_cipherleaks_deterministic_aes_xts_leak.py` | Hardware / TEE | Deterministic GPA memory encryption leaks plaintext equality | Per-write randomized tweak / memory-oblivious access |
| **C464** | `c464_pqc_mceliece_gjs_reaction_decoding_failure.py` | PQC / Code | Non-negligible DFR leaks secret parity-check distances (GJS) | FO-transform IND-CCA2 + negligible DFR (`< 2^-128`) |
| **C441** | `c441_pqc_sidh_castryck_decru_torsion_hint_leak.py` | PQC / Isogeny | Auxiliary torsion-point hints leak secret isogeny (Castryck–Decru) | Torsion-free PQC (ML-KEM FIPS 203, CSIDH, SQIsign) |
| **C454** | `c454_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py` | Advanced ZK | Leaked KZG trusted-setup `tau` forges arbitrary opening proofs | Multi-party Powers-of-Tau or transparent FRI/IPA |
| **C599** | `c599_zk_hypernova_folding_missing_slack_error_term.py` | Advanced ZK | Folding verifier omits cross-term `T` check, accepting forged `E'` | Commit to `T` before `r` and verify `E' == E1 + rT + r^2 E2` |
| **C1014** | `c1014_cloud_kms_envelope_confused_deputy_aad.py` | Cloud / KMS | Shared KMS key without `EncryptionContext` leaks cross-tenant data | Mandatory tenant-bound `EncryptionContext` AAD |
| **C1015** | `c1015_auth_saml_xml_signature_wrapping_xsw.py` | Identity / SAML | SP verifies signed `<Assertion>` by ID but reads first unsigned node | Bind claim extraction to exact verified DOM node |
| **C1016** | `c1016_provenance_c2pa_metadata_stripping_rebinding.py` | Provenance | Verifying C2PA manifest sig without recomputing asset hash | Recompute and verify hard-binding SHA-256 asset hash |
| **C736** | `c736_ct_compiler_cmov_to_jcc_value_barrier.py` | Compiler / CT | `-O3` compiler turns branchless logic into secret `jcc` | Automated `objdump` `0 jcc` CT-ASM gate across all 28 kernels |

## Real-Library Conformance: Project Wycheproof & RFC 5869 (`C661`–`C665`)

| ID | Challenge | Domain | Verified Edge Cases |
|---|---|---|---|
| **C399** | `c399_wycheproof_ecdsa_p256_strict_der.py` | Wycheproof / ECC | OpenSSL ECDSA P-256 valid DER, trailing-garbage & `(0,0)` rejection |
| **C203** | `c203_wycheproof_aes_gcm_edge_cases.py` | Wycheproof / AEAD | OpenSSL AES-256-GCM empty-PT AAD, 1-bit tag flip, AAD mismatch, 0-byte IV |
| **C400** | `c400_wycheproof_x25519_low_order_points.py` | Wycheproof / ECC | OpenSSL X25519 RFC 7748 low-order point rejection |
| **C148** | `c148_rfc5869_hkdf_sha256_test_vector.py` | RFC 5869 / KDF | OpenSSL HKDF-SHA256 byte-for-byte Appendix A.1 conformance |
| **C204** | `c204_wycheproof_chacha20_poly1305_rfc8439.py` | Wycheproof / AEAD | OpenSSL ChaCha20-Poly1305 RFC 8439 §2.8.2 tag + tamper rejection |

## Septingentennial Conformance & Protocol Wave (`C666`–`C700`)

| ID | Challenge | Domain | Verified Standard / Invariant |
|---|---|---|---|
| **C401** | `c401_wycheproof_ed25519_rfc8032_conformance.py` | Wycheproof / ECC | OpenSSL Ed25519 RFC 8032 §7.1 vector + tamper rejection |
| **C95** | `c95_wycheproof_rsa_pss_sha256_conformance.py` | Wycheproof / RSA | OpenSSL RSA-2048 PSS-SHA256 verification + tamper rejection |
| **C96** | `c96_wycheproof_rsa_oaep_sha256_conformance.py` | Wycheproof / RSA | OpenSSL RSA-2048 OAEP-SHA256 round-trip + flip rejection |
| **C149** | `c149_rfc7914_scrypt_kdf_conformance.py` | RFC 7914 / KDF | OpenSSL Scrypt §12 vector 1 byte-for-byte |
| **C115** | `c115_rfc6070_pbkdf2_hmac_sha1_conformance.py` | RFC 6070 / KDF | PBKDF2-HMAC-SHA1 §2 vector byte-for-byte |
| **C402** | `c402_rfc7748_x448_conformance.py` | RFC 7748 / ECC | OpenSSL X448 DH agreement + all-zero point rejection |
| **C403** | `c403_rfc8032_ed448_conformance.py` | RFC 8032 / ECC | OpenSSL Ed448 sign/verify + 1-bit tamper rejection |
| **C205** | `c205_wycheproof_aes_ccm_conformance.py` | Wycheproof / AEAD | OpenSSL AES-128-CCM AAD binding + tag rejection |
| **C206** | `c206_wycheproof_aes_ocb3_conformance.py` | Wycheproof / AEAD | OpenSSL AES-128-OCB3 round-trip + tag flip rejection |
| **C207** | `c207_wycheproof_aes_gcmsiv_conformance.py` | Wycheproof / AEAD | OpenSSL AES-256-GCM-SIV round-trip + tag flip rejection |
| **C76** | `c76_fips202_sha3_shake256_conformance.py` | FIPS 202 / Hash | SHA3-256 & SHAKE256 empty-string reference digests |
| **C77** | `c77_rfc7693_blake2b_blake2s_conformance.py` | RFC 7693 / Hash | BLAKE2b-512 & BLAKE2s-256 `'abc'` reference digests |
| **C116** | `c116_rfc4231_hmac_sha256_conformance.py` | RFC 4231 / MAC | HMAC-SHA256 Test Case 1 byte-for-byte |
| **C150** | `c150_rfc4493_aes_cmac_conformance.py` | RFC 4493 / MAC | OpenSSL AES-128-CMAC Example 1 byte-for-byte |
| **C208** | `c208_rfc3394_aes_keywrap_conformance.py` | RFC 3394 / KEK | OpenSSL AES-128 Key Wrap §4.1 byte-for-byte |
| **C874**–**C800** | `c681`–`c699` | Protocols / HW / ZK / PQC | ACME HTTP-01 (`C874`), DNSSEC NSEC3 (`C875`), OCSP Must-Staple (`C876`), CT SCT (`C737`), BFT Equivocation (`C738`), RFC 9381 ECVRF (`C117`), RFC 9180 HPKE (`C664`), Noise IK KCI (`C665`), WireGuard MAC2 (`C666`), SSH-CA Principals (`C667`), TPM 2.0 PCR (`C877`), FIDO2 `signCount` (`C878`), FIPS 140-3 HSM Zeroize (`C814`), Hybrid TLS Downgrade Binder (`C465`), Lasso/Jolt (`C546`), PLONK Grand Product (`C547`), Beaver Triple Reuse (`C615`), BGV ModSwitch (`C466`), CT GF(2^8) (`C800`) |
| **C869** | `c869_septingentennial_milestone_gate.py` | Meta-Gate | Septingentennial 700-challenge integrity, docstring, registry & `v12.0.0` version-sync gate |
| **C527**–**C880** | `c701`–`c716` | Next-Gen Core & Agentic | ML-KEM FO (`C527`), FROST Nonce Reuse (`C223`), PlonK Lookup (`C548`), TEE TCB (`C668`), Hybrid PQC-TLS (`C467`), FHE Noise (`C468`), WebAuthn `uv`/`rpId` (`C1017`), MCP Replay (`C879`), ZK Fiat–Shamir (`C549`), ML-DSA ACVP Conformance (`C318`), OAuth2 DPoP (`C1018`), COSE/CBOR Dup-Key (`C151`), Masked AES Glitch+CPA (`C827`), KZG SRS (`C458`), HPKE Seq (`C209`), C2PA Strip (`C880`) |
| **C828**–**C472** | `c717`–`c724` | PQC & Lattice | SLH-DSA WOTS+ Fault (`C828`), Falcon CDT (`C801`), FrodoKEM (`C528`), HQC (`C469`), ML-KEM Noise Reuse (`C470`), XMSS/LMS Index (`C542`), BIKE QC-MDPC (`C471`), NTRU Prime (`C472`) |
| **C550**–**C556** | `c725`–`c732` | ZK & Verifiable Compute | Nova IVC (`C550`), PlonK Permutation (`C551`), STARK FRI (`C552`), Circom Div-Zero (`C553`), zkVM Alignment (`C554`), Groth16 Malleability (`C555`), Recursive SNARK Limbs (`C163`), ZK AliasCheck (`C556`) |
| **C611**–**C617** | `c733`–`c738` | MPC, Threshold & FHE | GG20 Paillier Range (`C611`), Threshold EdDSA (`C616`), CKKS Scale (`C473`), TFHE PBS LUT (`C474`), Beaver Triple (`C661`), DKG PoP (`C617`) |
| **C881**–**C829** | `c739`–`c744` | Hardware & Microarch | Spectre-v1 (`C881`), PortSmash (`C882`), ECC EM Template (`C1019`), RSA-CRT Laser (`C837`), Rowhammer Key (`C1059`), 2nd-Order DPA (`C829`) |
| **C669**–**C886** | `c745`–`c750` | Protocols, Supply-Chain & A2A | MLS Epoch Fork (`C669`), OIDC `at_hash` (`C883`), Sigstore Rekor Time (`C884`), TUF Freeze (`C885`), SAML Comment-Split (`C1020`), MCP/A2A Capability (`C886`) |
| **C475**–**C34** | `c751`–`c754` | NIST Additional PQC Signature Guards (`KIND = "model"`) | MAYO oil-space/whipped-rank parameter guard (`C475`), CROSS salt & seed-tree domain separation (`C529`), HAWK Gram-matrix & norm verifier (`C476`), FAEST AES-VOLE consistency over GF(2^128) (`C34`) |
| **C557**–**C888** | `c755`–`c762` | ZK Folding & IETF 2025–2026 Guards (`KIND = "model"`) | LogUp pole soundness (`C557`), Binius binary-tower (`C558`), HyperNova folding degree (`C559`), RISC-V zkVM ecall (`C560`), PQ3 ratchet (`C670`), TLS ECH `retry_configs` (`C671`), Privacy Pass (`C887`), OHTTP encap replay (`C888`) |
| **C739**–**C892** | `c763`–`c770` | Microarch, PQC CT & Confidential AI (`KIND = "model"`) | GoFetch/DMP pointer blinding (`C739`), KyberSlash CT div (`C740`), ML-DSA CT norm (`C741`), Confidential GPU DMA (`C1021`), zkML quantization (`C889`), Bridge finality (`C890`), Passkey MDS CA (`C891`), Agentic attenuation (`C892`) |
| **C533**–**C743** | `c771`–`c780` | PQC, ZK & TEE Guards (`KIND = "model"`) | LMS/HSS exhaustion (`C533`), Classic McEliece syndrome (`C530`), Jolt/Lasso subtable (`C561`), Spartan sum-check (`C562`), UltraHonk permutation (`C563`), SEV-SNP/TDX nonce (`C893`), TPM 2.0 quote (`C894`), TEE model weights (`C895`), BIKE CT decoder (`C742`), HQC FO CT (`C743`) |
| **C534**–**C897** | `c781`–`c790` | PQC, ZK & Identity Guards (`KIND = "model"`) | XMSS^MT state (`C534`), SQIsign norm (`C443`), FN-DSA norm (`C477`), ProtoGalaxy fold (`C564`), Plonky3 FRI (`C565`), SHPlonk (`C566`), SD-JWT-VC (`C118`), OpenID4VP (`C896`), Signal PQXDH (`C340`), Arm CCA (`C897`) |
| **C898**–**C870** | `c791`–`c800` | Hardware, AI & Protocol Guards (`KIND = "model"`) | CXL 3.0 IDE (`C898`), AI KV-cache (`C1022`), WebAuthn PRF (`C899`), OIDC logout (`C900`), SSH PQ KEX (`C478`), QUIC 0-RTT (`C672`), Cosign bundle (`C901`), KMS envelope (`C902`), MPC presig (`C341`), Octingentennial gate (`C870`) |
| **C479**–**C909** | `c801`–`c810` | Quantum, TEE, AI & Web3 Guards (`KIND = "model"`) | Surface-code threshold (`C479`), Intel TDX MRTD/RTMR (`C903`), RISC-V PMP (`C904`), PCIe 6.0 IDE (`C905`), zkML ONNX ops (`C906`), DP-SGD RDP (`C907`), FL SecAgg (`C908`), ERC-4337 low-s (`C53`), EIP-4844 KZG (`C444`), Intent replay (`C909`) |
| **C910**–**C916** | `c811`–`c820` | Microarch, PQC & Cloud/Identity Guards (`KIND = "model"`) | Downfall/GDS (`C910`), Spectre-v2/Retbleed (`C911`), Zenbleed/Inception (`C912`), X-Wing combiner (`C342`), SLH-DSA FORS (`C78`), NTRU CT poly mul (`C744`), SPIFFE SVID (`C913`), SLSA v1.0 (`C914`), AWS Nitro PCR (`C915`), FIDO2 crossOrigin (`C916`) |
| **C567**–**C480** | `c821`–`c830` | ZK, Messaging & Cloud/AI Guards (`KIND = "model"`) | Halo2 custom gate (`C567`), zkVM Groth16 journal (`C568`), FRI Merkle-cap (`C569`), MLS external proposal (`C673`), Megolm ratchet (`C674`), Sealed-Sender cert (`C917`), Confidential Space (`C918`), TPM NV counter (`C919`), MCP schema pin (`C920`), TLS PQ HRR (`C480`) |
| **C481**–**C923** | `c831`–`c840` | PQC, Web3 & Enterprise Guards (`KIND = "model"`) | ML-KEM ek modulus (`C481`), ML-DSA hedged rnd (`C482`), SLH-DSA HT root (`C483`), ERC-4337 time range (`C54`), BLS12-381 subgroup (`C445`), L1-to-L2 nonce (`C921`), Fulcio OIDC SAN (`C922`), SPIFFE JWT-SVID (`C119`), SSH KRL serial (`C675`), Cosign keyless (`C923`) |
| **C924**–**C745** | `c841`–`c850` | Confidential Compute, Web & PQC/ZK Guards (`KIND = "model"`) | SEV-SNP `POLICY.DEBUG` (`C924`), SGX `MRSIGNER` (`C925`), PUF helper MAC (`C926`), RFC 9421 HTTP sig (`C927`), OAuth 2.1 PAR (`C928`), ACME `keyAuthorization` (`C929`), FrodoKEM matrix-A (`C484`), PlonK `public_inputs` (`C570`), Verkle IPA (`C446`), CT `memzero` (`C745`) |
| **C930**–**C226** | `c851`–`c860` | `web3_supply_ai` & `hardware_faults` Guards (`KIND = "model"`) | Sigstore SBOM (`C930`), TUF delegation (`C931`), EIP-712 contract (`C932`), DP clipping (`C12`), FL median (`C933`), Clock-glitch dual-rail (`C830`), Laser FI redundant (`C831`), SGX DCAP TCB (`C934`), SEV-SNP launch (`C935`), PKCS#11 policy (`C226`) |

<!-- BEGIN GENERATED REGISTRY INDEX -->
## Auto-Generated Registry Index (`C1`–`C1380`: `851` attack, `529` model; strength: `17` vector, `318` library, `1045` self-built; evidence: `17` external vector, `13` published constant, `1350` self-check)

*Generated by `scripts/generate_weaknesses_doc.py` from `challenges/registry.py`.*

| ID | Script | Category | Kind | Strength | Evidence | Summary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C1` | `c1_caesar_chi_squared_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C1: Caesar / Byte-Shift Cipher Automated Chi-Squared Break |
| `C2` | `c2_atbash_involution_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C2: Atbash / Fixed-Involution Cipher Automated Recovery |
| `C3` | `c3_rot13_self_inverse_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C3: ROT13 Self-Inverse Substitution Automated Recovery |
| `C4` | `c4_polybius_square_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C4: Polybius Square Coordinate Substitution Automated Recovery |
| `C5` | `c5_hill_cipher_kpa_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C5: Hill Cipher (4x4 mod 251) Known-Plaintext Matrix Inversion Attack |
| `C6` | `c6_affine_cipher_kpa_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C6: Affine Cipher (C = a*P + b mod 256) Known-Plaintext Key Recovery |
| `C7` | `c7_vigenere_ic_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C7: Vigenere Cipher Index-of-Coincidence & Chi-Squared Break |
| `C8` | `c8_columnar_transposition_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C8: Columnar Transposition Cipher Automated Crib Break |
| `C9` | `c9_rail_fence_cipher_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C9: Rail-Fence Transposition Cipher Automated Crib Break |
| `C10` | `c10_substitution_cipher_bigram_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C10: Monoalphabetic Substitution Cipher Frequency-Order Break |
| `C11` | `c11_playfair_digraph_symmetry_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C11: Playfair Cipher Reverse-Digraph Symmetry Distinguisher |
| `C12` | `c12_enigma_bombe_rotor_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C12: Enigma Bombe Rotor Recovery (NCLS01) |
| `C13` | `c13_adfgvx_fractionation_break.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C13: ADFGVX Fractionation Break (NCLS02) |
| `C14` | `c14_bifid_trifid_period_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C14: Bifid Trifid Period Recovery (NCLS03) |
| `C15` | `c15_bacon_null_cipher.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C15: Bacon Null Cipher (NCLS04) |
| `C16` | `c16_double_transposition_anagramming.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C16: Double Transposition Anagramming (NCLS05) |
| `C17` | `c17_porta_beaufort_gronsfeld.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C17: Porta Beaufort Gronsfeld (NCLS06) |
| `C18` | `c18_running_key_book_cipher.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C18: Running Key Book Cipher (NCLS07) |
| `C19` | `c19_vic_cipher_chain.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C19: Vic Cipher Chain (NCLS08) |
| `C20` | `c20_nihilist_null_detection.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C20: Nihilist Cipher Null-Symbol Detection & Key-Period Recovery |
| `C21` | `c21_hill_gf29_matrix_solve.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C21: Hill Gf29 Matrix Solve (NCLS10) |
| `C22` | `c22_differential_privacy_clip_norm_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C22 [MODEL]: Differential Privacy Per-Sample Gradient L2-Norm Clipping Guard. |
| `C23` | `c23_mxss_parser_differential.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C23: mXSS parser differential vs canonical DOM + CSP hash guard. |
| `C24` | `c24_cbc_bitflip.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C24: AES-CBC Bit-Flipping / Malleability Attack. |
| `C25` | `c25_aes_ecb_distinguisher.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C25: AES-ECB IND-CPA Distinguisher (Block-Repetition Leak). |
| `C26` | `c26_aes_ctr_bitflip_privilege.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C26: AES-CTR Unauthenticated Bit-Flipping Attack (Cryptopals #26) |
| `C27` | `c27_ecb_block_reordering.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C27: AES-ECB Ciphertext Block-Reordering Forgery |
| `C28` | `c28_cbc_tail_truncation_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C28: AES-CBC Unauthenticated Tail-Truncation Forgery |
| `C29` | `c29_xtea_reduced_round_diff.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C29: Reduced-Round (2-Round) XTEA Differential Distinguisher |
| `C30` | `c30_feistel_slide_attack_distinguisher.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C30: Identical-Round-Key Feistel Slide-Attack Distinguisher |
| `C31` | `c31_speck_reduced_round_diff.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C31: Reduced-Round (1-Round) Speck32/64 Differential Distinguisher |
| `C32` | `c32_aes_cbc_iv_reuse_prefix_leak.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C32: AES-CBC Static-IV Common-Prefix Distinguisher |
| `C33` | `c33_aes_ecb_known_block_dictionary.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C33: AES-ECB Known-Block Dictionary Attack on Status Tokens |
| `C34` | `c34_openpgp_efail_cfb_malleability.py` | `symmetric_hash` | `model` | `library` | `self_check` | C34: OpenPGP EFAIL (CVE-2017-17688) — CFB Malleability Without MDC Integrity |
| `C35` | `c35_aes128_related_key_1r.py` | `symmetric_hash` | `model` | `library` | `self_check` | C35: AES-128 1-Round Related-Key Cancellation vs. Full 10-Round Key Schedule |
| `C36` | `c36_aes_cbc_zero_iv_prefix_leak.py` | `symmetric_hash` | `model` | `library` | `self_check` | C36: AES-CBC Static Zero-IV Multi-Message Prefix Equality Leak |
| `C37` | `c37_ecb_cookie_block_splicing.py` | `symmetric_hash` | `model` | `library` | `self_check` | C37: Unauthenticated AES-ECB Session-Cookie Block-Splicing Privilege Escalation |
| `C38` | `c38_format_preserving_ff1_small_domain_cycle.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C38: Format-Preserving Encryption (FF1/Feistel) Small-Domain Codebook Attack |
| `C39` | `c39_aes_impossible_differential_4round_distinguisher.py` | `symmetric_hash` | `model` | `library` | `self_check` | C39: 4-Round AES Impossible Differential Distinguisher |
| `C40` | `c40_ssh_cbc_plaintext_recovery_cpni_2008.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C40: SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle (CPNI-2008) |
| `C41` | `c41_differential_privacy_laplace_float_snap.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C41: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov) |
| `C42` | `c42_quantum_simon_even_mansour_period_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C42: Simon's Quantum Algorithm on 1-Round Even-Mansour (Exact Period Recovery) |
| `C43` | `c43_openpgp_efail_cfb_malleability_gadget.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C43: OpenPGP EFAIL CFB Malleability Exfiltration Gadget |
| `C44` | `c44_faest_vole_consistency_guard.py` | `symmetric_hash` | `model` | `library` | `self_check` | C44 [MODEL]: FAEST MPC-in-the-Head AES-VOLE Consistency Check Verifier. |
| `C45` | `c45_aes_cbc_bit_flipping_iv_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C45: AES-CBC IV bit-flipping attack vs authenticated AES-GCM. |
| `C46` | `c46_cbc_padding_oracle.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C46: AES-CBC PKCS#7 Padding Oracle Attack (20 seeded messages). |
| `C47` | `c47_aes_ecb_byte_at_a_time.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C47: AES-ECB Byte-at-a-Time Chosen-Plaintext Oracle Attack (Cryptopals #12) |
| `C48` | `c48_aes_cbc_iv_equals_key.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C48: AES-CBC IV == Key Key-Recovery Attack (Cryptopals #27) |
| `C49` | `c49_aes_ecb_cut_and_paste.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C49: AES-ECB Cut-and-Paste Block-Splicing Attack (Cryptopals #13) |
| `C50` | `c50_aes_ecb_random_prefix_oracle.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C50: AES-ECB Byte-at-a-Time with Unknown Random Prefix (Cryptopals #14) |
| `C51` | `c51_ctr_many_time_pad_crack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C51: AES-CTR Fixed-Nonce Many-Time-Pad Attack (Cryptopals #20) |
| `C52` | `c52_mitm_double_aes.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C52: Meet-in-the-Middle Attack on Double-AES (12-Bit Reduced Keys) |
| `C53` | `c53_aes_cfb_bitflip_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C53: AES-128-CFB Unauthenticated Bit-Flipping Forgery |
| `C54` | `c54_aes_ofb_iv_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C54: AES-128-OFB IV-Reuse Keystream Recovery |
| `C55` | `c55_feistel_2round_kpa_break.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C55: 2-Round Feistel Cipher Chosen-Plaintext Key Recovery |
| `C56` | `c56_aes_cbc_chosen_iv_distinguisher.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C56: AES-CBC Predictable-IV IND-CPA Distinguisher (BEAST-Style) |
| `C57` | `c57_des_weak_key_involution.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C57: Feistel / DES Weak-Key Involution Property (E_K(E_K(P)) = P) |
| `C58` | `c58_aes_cbc_iv_first_block_forge.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C58: AES-CBC First-Block Arbitrary Forgery via IV Manipulation |
| `C59` | `c59_tea_equivalent_keys_property.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C59: TEA (Tiny Encryption Algorithm) Equivalent-Key Collision |
| `C60` | `c60_aes128_4round_square_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C60: AES-128 4-Round Square / Integral Key-Recovery Attack |
| `C61` | `c61_aes_ecb_penguin_structural_leak.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C61: The "ECB Penguin" — Seeing a Secret 2D Pattern Through Unbroken AES-256 |
| `C62` | `c62_pgp_efail_cfb_malleability_exfiltration.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C62: EFAIL OpenPGP CFB Gadget Malleability Exfiltration |
| `C63` | `c63_aes128_4round_integral_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C63: Aes128 4Round Integral Key Recovery (NBLK01) |
| `C64` | `c64_aes128_5round_impossible_differential.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C64: Aes128 5Round Impossible Differential (NBLK02) |
| `C65` | `c65_aes256_biclique_related_key.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C65: AES-256 Related-Key Differential / Biclique Distinguisher |
| `C66` | `c66_aes_invariant_subspace_trail.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C66: Aes Invariant Subspace Trail (NBLK04) |
| `C67` | `c67_aes_yoyo_distinguisher.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C67: AES-128 1-Round Truncated Differential Distinguisher (NBLK05) |
| `C68` | `c68_aes_exchange_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C68: Aes Exchange Attack (NBLK06) |
| `C69` | `c69_aes128_dfa_piret_quisquater.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C69: Aes128 Dfa Piret Quisquater (NBLK07) |
| `C70` | `c70_aes128_dfa_round8_unknown_plaintext.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C70: Aes128 Dfa Round8 Unknown Plaintext (NBLK08) |
| `C71` | `c71_aes256_key_schedule_inversion.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C71: Aes256 Key Schedule Inversion (NBLK09) |
| `C72` | `c72_des_2key_3des_meet_in_middle.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C72: Des 2Key 3Des Meet In Middle (NBLK10) |
| `C73` | `c73_des_6round_differential.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C73: Des 6Round Differential (NBLK11) |
| `C74` | `c74_des_8round_linear_matsui.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C74: Des 8Round Linear Matsui (NBLK12) |
| `C75` | `c75_des_weak_and_semiweak_orbits.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C75: Des Weak And Semiweak Orbits (NBLK13) |
| `C76` | `c76_present80_differential_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C76: Present80 Differential Key Recovery (NBLK14) |
| `C77` | `c77_gift64_division_property_integral.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C77: Gift64 Division Property Integral (NBLK15) |
| `C78` | `c78_kasumi_6round_impossible_differential.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C78: Kasumi 6Round Impossible Differential (NBLK16) |
| `C79` | `c79_simon32_64_milp_trail_search.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C79: Simon32 64 Milp Trail Search (NBLK17) |
| `C80` | `c80_speck32_64_rotational_xor.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C80: Speck32 64 Rotational Xor (NBLK18) |
| `C81` | `c81_sm4_linear_hull_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C81: Sm4 Linear Hull Key Recovery (NBLK19) |
| `C82` | `c82_camellia_7round_impossible_differential.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C82: Camellia 7Round Impossible Differential (NBLK20) |
| `C83` | `c83_blowfish_weak_key_class_detection.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C83: Blowfish Weak Key Class Detection (NBLK21) |
| `C84` | `c84_tea_xtea_related_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C84: Tea Xtea Related Key Recovery (NBLK22) |
| `C85` | `c85_feistel_slide_attack_period2.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C85: Feistel Slide Attack Period2 (NBLK23) |
| `C86` | `c86_xts_tweak_collision_key_recovery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C86: Xts Tweak Collision Key Recovery (NBLK24) |
| `C87` | `c87_ff31_tweak_recovery_forgery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C87: Ff31 Tweak Recovery Forgery (NBLK25) |
| `C88` | `c88_mmo_hash_fixed_point_collision.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C88: Mmo Hash Fixed Point Collision (NBLK26) |
| `C89` | `c89_erc4337_paymaster_malleability_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C89 [MODEL]: ERC-4337 Account-Abstraction UserOp Paymaster Signature-Malleability Guard. |
| `C90` | `c90_erc4337_valid_until_after_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C90 [MODEL]: ERC-4337 EntryPoint `validAfter` / `validUntil` Time-Range Guard. |
| `C91` | `c91_mt19937_clone.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C91: MT19937 State Cloning (Weak Randomness, 100/100 future outputs predicted). |
| `C92` | `c92_rc4_second_byte_bias.py` | `symmetric_hash` | `model` | `library` | `self_check` | C92: RC4 Mantin-Shamir Second-Byte Zero Bias Attack |
| `C93` | `c93_otp_crib_drag_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C93: Two-Time-Pad (OTP Key Reuse) Automated Crib-Dragging Attack |
| `C94` | `c94_chacha20_counter_overlap_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C94: ChaCha20 Overlapping Block-Counter Keystream Reuse |
| `C95` | `c95_chacha20_2round_diff.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C95: ChaCha20 Reduced-Round (2-Round) ARX Differential Distinguisher |
| `C96` | `c96_salsa20_differential_bias_3round_distinguisher.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C96: Reduced-Round Salsa20/2 Differential Bias Distinguisher |
| `C97` | `c97_berlekamp_massey_lfsr_keystream_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C97: Berlekamp-Massey Exact LFSR Synthesis & Keystream Prediction |
| `C98` | `c98_rc4_fluhrer_mantin_shamir_key_bias.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C98: RC4 Mantin-Shamir Second-Byte Bias Distinguisher (P(Z_2=0) ~ 2/256) |
| `C99` | `c99_dual_ec_drbg_backdoor_state_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C99: Dual_EC_DRBG Kleptographic Backdoor (`P = e * Q`) State Recovery |
| `C100` | `c100_erc4337_paymaster_domain_guard.py` | `symmetric_hash` | `model` | `library` | `self_check` | C100: ERC-4337 Paymaster domain-separated UserOperation ECDSA verification. |
| `C101` | `c101_csprng_fork_pid_prediction_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C101: CSPRNG fork/PID-seeded state prediction attack. |
| `C102` | `c102_chacha20_nonce_reuse_xor_stream_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C102: ChaCha20-Poly1305 nonce-reuse XOR keystream leak attack. |
| `C103` | `c103_truncated_lcg_crack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C103: Truncated 48-Bit LCG (java.util.Random-Style) State Recovery |
| `C104` | `c104_repeating_key_xor_crack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C104: Repeating-Key XOR / Vigenere Cryptanalysis (Cryptopals #6) |
| `C105` | `c105_xorshift32_state_inversion.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C105: Xorshift32 Bijective State Inversion Attack |
| `C106` | `c106_lfsr_berlekamp_massey.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C106: LFSR Stream Cipher Break via Berlekamp-Massey Algorithm |
| `C107` | `c107_rc4_weak_iv_fms_bias.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C107: RC4 Fluhrer-Mantin-Shamir (FMS) Weak-IV Key-Byte Recovery |
| `C108` | `c108_erc4626_first_depositor_inflation.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C108: ERC-4626 first-depositor vault share inflation attack. |
| `C109` | `c109_rc4_systematic_bias_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C109: Rc4 Systematic Bias Key Recovery (NSTR01) |
| `C110` | `c110_rc4_nomore_cookie_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C110: Rc4 Nomore Cookie Recovery (NSTR02) |
| `C111` | `c111_chacha20_3round_pnb_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C111: Chacha20 3Round Pnb Key Recovery (NSTR03) |
| `C112` | `c112_chacha20_rotational_xor_distinguisher.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C112: Chacha20 Rotational Xor Distinguisher (NSTR04) |
| `C113` | `c113_salsa20_pnb_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C113: Salsa20 Pnb Key Recovery (NSTR05) |
| `C114` | `c114_salsa_chacha_differential_linear.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C114: Salsa Chacha Differential Linear (NSTR06) |
| `C115` | `c115_trivium_cube_attack_iv_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C115: Trivium Cube Attack Iv Recovery (NSTR07) |
| `C116` | `c116_grain128a_correlation_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C116: Grain128A Correlation Attack (NSTR08) |
| `C117` | `c117_a5_1_tmto_state_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C117: A5 1 Tmto State Recovery (NSTR09) |
| `C118` | `c118_a5_2_ciphertext_only_break.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C118: A5 2 Ciphertext Only Break (NSTR10) |
| `C119` | `c119_mt19937_truncated_output_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C119: Mt19937 Truncated Output Recovery (NSTR11) |
| `C120` | `c120_pcg_xoshiro_state_recovery_smt.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C120: Pcg Xoshiro State Recovery Smt (NSTR12) |
| `C121` | `c121_filter_generator_correlation_walsh.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C121: Filter Generator Correlation Walsh (NSTR13) |
| `C122` | `c122_zuc128_fsm_differential.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C122: Zuc128 Fsm Differential (NSTR14) |
| `C123` | `c123_shrinking_generator_state_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C123: Shrinking Generator State Recovery (NSTR15) |
| `C124` | `c124_dual_ec_drbg_state_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C124: Dual Ec Drbg State Recovery (NSTR16) |
| `C125` | `c125_birthday_collision.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C125: Birthday Collision Attack on Truncated Hash (32-bit SHA-256 Prefix). |
| `C126` | `c126_shake256_xof_domain_sep.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C126: SHAKE256 XOF Prefix-Collision vs Domain Separation |
| `C127` | `c127_sha512_256_distinct_iv.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C127: FIPS 180-4 SHA-512/256 Distinct IVs vs Naive Truncated SHA-512 |
| `C128` | `c128_fips202_sha3_shake256_conformance.py` | `symmetric_hash` | `model` | `self-built` | `published_constant` | C128: FIPS 202 SHA3-256 & SHAKE256 Official Empty-Input Vectors |
| `C129` | `c129_rfc7693_blake2b_blake2s_conformance.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C129: RFC 7693 BLAKE2b & BLAKE2s Official Vector Conformance |
| `C130` | `c130_slhdsa_fors_tree_collision_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C130 [MODEL]: SLH-DSA (FIPS 205) FORS Tree-Index Domain-Separation Guard. |
| `C131` | `c131_sha1_space_probes.py` | `symmetric_hash` | `model` | `library` | `self_check` | C131: Three Cryptanalytic Space Probes on SHA-1 (Differential, Algebraic, Grover). |
| `C132` | `c132_sha3_sponge_immunity.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C132: SHA-3 (Keccak Sponge) Length-Extension Immunity vs SHA-256. |
| `C133` | `c133_merkle_inclusion_proof.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C133: RFC 6962 Domain-Separated Merkle Inclusion Proofs |
| `C134` | `c134_blake2b_keyed_mac.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C134: BLAKE2b Keyed MAC & Personalization Domain Separation |
| `C135` | `c135_hmac_sha3_256_integrity.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C135: HMAC-SHA3-256 Message Authentication & Tamper Rejection |
| `C136` | `c136_cbcmac_length_extension.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C136: CBC-MAC Variable-Length Message Extension Forgery |
| `C137` | `c137_md_chosen_prefix_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C137: Toy Merkle-Damgard Chosen-Prefix Collision Attack |
| `C138` | `c138_sha256_xor_mac_forgery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C138: Naive XOR-of-Block-Hashes MAC Forgery |
| `C139` | `c139_sha256_concat_field_confusion.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C139: SHA-256 Flat-Concatenation Multi-Field Hash Ambiguity |
| `C140` | `c140_nonce_birthday_collision_bound.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C140: Random Nonce Birthday Collision Bound vs. Extended 192-Bit / Counter Nonces |
| `C141` | `c141_handshake_transcript_downgrade.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C141: TLS / SSH Cipher-Suite Downgrade via Missing Handshake Transcript Hash |
| `C142` | `c142_lattice_sis_small_modulus_collision.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C142: Post-Quantum Lattice SIS (Short Integer Solution) Collision on Small Modulus |
| `C143` | `c143_poseidon_sponge_capacity_overwrite_collision.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C143: ZK-Friendly Sponge (Poseidon-Style) Capacity-Lane Overwrite Collision |
| `C144` | `c144_merkle_damgard_herding_nostradamus.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C144: Kelsey-Kohno "Nostradamus / Herding" Attack — Predicting the Future with a Hash |
| `C145` | `c145_polyglot_collision_dual_execution_branch.py` | `symmetric_hash` | `model` | `self-built` | `published_constant` | C145: Polyglot Hash Collision — Two Opposite Payloads with the EXACT Same Digest |
| `C146` | `c146_joux_multicollision_2k_collisions_in_k_steps.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C146: Joux's Multicollision — 2^16 = 65,536 Colliding Messages for the Cost of 16 Collisions |
| `C147` | `c147_wycheproof_rsa_pss_sha256_conformance.py` | `symmetric_hash` | `model` | `library` | `self_check` | C147: Wycheproof RSA-PSS SHA-256 Real-Library Conformance |
| `C148` | `c148_wycheproof_rsa_oaep_sha256_conformance.py` | `symmetric_hash` | `model` | `library` | `published_constant` | C148: Wycheproof RSA-OAEP SHA-256 Real-Library Conformance |
| `C149` | `c149_eip712_salt_domain_collision_guard.py` | `symmetric_hash` | `model` | `library` | `self_check` | C149: EIP-712 domain separator with salt and cross-chain ECDSA verification. |
| `C150` | `c150_aes_gcm_non96_iv_collision_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C150: AES-GCM non-96-bit IV length policy and GHASH J0 guard. |
| `C151` | `c151_hash_domain_suffix_extension_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C151: Hash domain concatenation ambiguity (suffix-extension) attack. |
| `C152` | `c152_delegatecall_storage_collision_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C152: EVM delegatecall proxy storage-slot collision attack. |
| `C153` | `c153_cbc_mac_variable_length_extension_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C153: CBC-MAC variable-length extension attack vs HMAC-SHA256. |
| `C154` | `c154_blake2s_tree_node_depth_confusion_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C154: BLAKE2s tree-hashing node_depth/node_offset confusion + RFC 7693 KAT. |
| `C155` | `c155_hashdos_bucket_collision_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C155: HashDoS bucket collision attack vs keyed HMAC-SHA256 hashing. |
| `C156` | `c156_sha256_merkle_second_preimage_attack.py` | `symmetric_hash` | `attack` | `self-built` | `published_constant` | C156: SHA-256 Merkle tree second-preimage attack + RFC 6962 MTH. |
| `C157` | `c157_hash_length_extension.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C157: SHA-256 Hash Length-Extension Attack on H(key \|\| msg) (20 seeded trials). |
| `C158` | `c158_joux_multicollision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C158: Joux's Merkle-Damgard 2^k Multicollision Attack |
| `C159` | `c159_crc32_linearity_forgery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C159: CRC32 Linearity / Unkeyed Integrity Forgery |
| `C160` | `c160_crc16_linearity_patch.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C160: CRC-16/CCITT Linearity Forgery (Arbitrary Payload Patching) |
| `C161` | `c161_merkle_tree_odd_leaf_duplication.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C161: Bitcoin Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459) |
| `C162` | `c162_frozen_heart_fiat_shamir.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C162: Frozen Heart — Fiat-Shamir Weak Transcript Forgery in Schnorr ZK Proofs |
| `C163` | `c163_sha1_shambles_chosen_prefix_cert_collision.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C163: Chosen-Prefix Certificate Collision with Predictable CA Serial Numbers |
| `C164` | `c164_sha1_shattered_verify_and_extend.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C164: Sha1 Shattered Verify And Extend (NHSH01) |
| `C165` | `c165_sha1_chosen_prefix_40round.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C165: Sha1 Chosen Prefix 40Round (NHSH02) |
| `C166` | `c166_md5_wang_collision_full.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C166: Md5 Wang Collision Full (NHSH03) |
| `C167` | `c167_md5_chosen_prefix_48round.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C167: Md5 Chosen Prefix 48Round (NHSH04) |
| `C168` | `c168_ripemd160_36round_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C168: Ripemd160 36Round Collision (NHSH05) |
| `C169` | `c169_sha256_40round_chosen_prefix.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C169: Sha256 40Round Chosen Prefix (NHSH06) |
| `C170` | `c170_sha3_keccak_6round_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C170: Sha3 Keccak 6Round Collision (NHSH07) |
| `C171` | `c171_sha3_zero_sum_distinguisher.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C171: Sha3 Zero Sum Distinguisher (NHSH08) |
| `C172` | `c172_blake2b_boomerang_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C172: Blake2B Boomerang Collision (NHSH09) |
| `C173` | `c173_blake3_compression_differential.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C173: Blake3 Compression Differential (NHSH10) |
| `C174` | `c174_ascon_hash_6round_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C174: Ascon Hash 6Round Collision (NHSH11) |
| `C175` | `c175_groestl_rebound_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C175: Groestl Rebound Collision (NHSH12) |
| `C176` | `c176_whirlpool_5round_rebound.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C176: Whirlpool 5Round Rebound (NHSH13) |
| `C177` | `c177_merkle_hellman_commitment_ambiguity.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C177: Merkle Hellman Commitment Ambiguity (NHSH14) |
| `C178` | `c178_crc32_linearity_signature_bypass.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C178: Crc32 Linearity Signature Bypass (NHSH15) |
| `C179` | `c179_hash_dos_bucket_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C179: Hash Dos Bucket Collision (NHSH16) |
| `C180` | `c180_multicollision_concatenated_hash.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C180: Multicollision Concatenated Hash (NHSH17) |
| `C181` | `c181_scrypt_vs_sha256.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C181: Memory-Hard Scrypt KDF vs Unsalted SHA-256 Rainbow-Table Precomputation. |
| `C182` | `c182_truncated_kdf_key_collision.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C182: Truncated KDF Output Multi-User Key Collision vs. Full 256-Bit HKDF |
| `C183` | `c183_starknet_cairo_pedersen_shift_point.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C183: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding |
| `C184` | `c184_rfc6070_pbkdf2_hmac_sha1_conformance.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C184: RFC 6070 PBKDF2-HMAC-SHA1 Official Vector Conformance |
| `C185` | `c185_rfc4231_hmac_sha256_conformance.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C185: RFC 4231 HMAC-SHA256 Official Test Case 1 Conformance |
| `C186` | `c186_vrf_ecvrf_uniqueness_determinism_check.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C186: RFC 9381 ECVRF Output Uniqueness & Grinding Prevention |
| `C187` | `c187_sd_jwt_vc_sd_hash_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C187 [MODEL]: SD-JWT-VC (IETF) Selective-Disclosure Salt & `sd_hash` Binding Guard. |
| `C188` | `c188_spiffe_jwt_svid_aud_exp_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C188 [MODEL]: SPIFFE JWT-SVID `aud` & `exp` Validation Guard. |
| `C189` | `c189_weak_kdf_vs_pbkdf2.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C189: Weak Unsalted SHA-256 KDF Brute-Force vs PBKDF2-HMAC-SHA256 Stretch. |
| `C190` | `c190_merkle_second_preimage.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C190: Merkle Tree Second-Preimage / Leaf-Node Confusion Attack. |
| `C191` | `c191_jwt_key_confusion.py` | `symmetric_hash` | `model` | `library` | `self_check` | C191: JWT alg:none & RS256-to-HS256 Key-Confusion Forgery. |
| `C192` | `c192_hkdf_domain_separation.py` | `symmetric_hash` | `model` | `library` | `self_check` | C192: HKDF-SHA256 Domain-Separation & Key-Reuse Collision Demo. |
| `C193` | `c193_cbcmac_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C193: CBC-MAC Variable-Length Message Forgery vs Length-Prefixed / HMAC Control. |
| `C194` | `c194_hkdf_entropy_extract.py` | `symmetric_hash` | `model` | `library` | `self_check` | C194: HKDF-Extract Entropy Extraction from Biased IKM. |
| `C195` | `c195_hmac_short_key_bruteforce.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C195: Weak 16-Bit HMAC Key Exhaustive Search vs 256-Bit Key Control |
| `C196` | `c196_pbkdf2_salt_reuse.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C196: Password-Hash Salt Reuse Collision vs Per-User Random Salt |
| `C197` | `c197_hkdf_expand_limit.py` | `symmetric_hash` | `model` | `library` | `self_check` | C197: RFC 5869 HKDF-SHA256 Output Length Limit (255 * HashLen) |
| `C198` | `c198_hmac_truncation_forgery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C198: 8-Bit Truncated HMAC-SHA512 Blind Forgery vs Full 512-Bit Tag |
| `C199` | `c199_hkdf_expand_equivalence.py` | `symmetric_hash` | `model` | `library` | `self_check` | C199: RFC 5869 HKDFExpand Equivalence vs Full HKDF |
| `C200` | `c200_scrypt_cost_scaling.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C200: RFC 7914 Scrypt Cost-Parameter Scaling (n=2^12 vs n=2^14) |
| `C201` | `c201_hkdf_sha512_ceiling.py` | `symmetric_hash` | `model` | `library` | `self_check` | C201: RFC 5869 HKDF-SHA512 vs HKDF-SHA256 & 16,320-Byte Ceiling |
| `C202` | `c202_hmac_equivalent_keys.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C202: HMAC-SHA256 Equivalent-Key Collisions |
| `C203` | `c203_pbkdf2_hmac_key_wrap_equiv.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C203: PBKDF2-HMAC-SHA256 Long-Password Equivalence Collision |
| `C204` | `c204_hmac_prefix_oracle_forgery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C204: Byte-by-Byte HMAC Forgery via Early-Exit Prefix-Length Oracle |
| `C205` | `c205_hkdf_salt_zero_vs_empty.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C205: HKDF-SHA256 RFC 5869 `salt=None` vs All-Zero Salt Equivalence |
| `C206` | `c206_pbkdf2_iter1_pin_crack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C206: PBKDF2-HMAC-SHA256 Single-Iteration (iter=1) Low-Entropy PIN Crack |
| `C207` | `c207_oprf_missing_dleq_tagging.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C207: OPRF / PrivacyPass Missing DLEQ Proof Key-Mismatch Tagging Attack |
| `C208` | `c208_pedersen_trapdoor_equivocation.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C208: Pedersen Commitment Binding Break via Known Discrete-Log Trapdoor |
| `C209` | `c209_rainbow_table_vs_salted_scrypt.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C209: Unsalted Fast-Hash Rainbow-Table Precomputation vs. Salted Memory-Hard scrypt |
| `C210` | `c210_hkdf_low_entropy_pin_misuse.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C210: HKDF-Extract Low-Entropy PIN Misuse vs. Memory-Hard scrypt Pre-Stretching |
| `C211` | `c211_hmac_long_key_equivalence.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C211: HMAC-SHA256 Long-Key (`len(K) > 64`) Equivalence to `SHA256(K)` (RFC 2104) |
| `C212` | `c212_wots_missing_checksum_forgery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C212: WOTS+ Missing Checksum-Chain Verification — Forward-Hash Forgery |
| `C213` | `c213_hkdf_expand_info_ambiguity_confusion.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C213: HKDF-Expand `info` Concatenation Ambiguity & Cross-Context Key Confusion |
| `C214` | `c214_siphash_key_recovery_short_rounds.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C214: Reduced-Round SipHash (c=1, d=0) Differential Bias & HashDoS Fix |
| `C215` | `c215_cose_cbor_duplicate_map_key_bypass.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C215: COSE / CBOR (RFC 9052) Duplicate Map-Key Header Smuggling |
| `C216` | `c216_pedersen_commitment_discrete_log_trapdoor_break.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C216: Pedersen Commitment Known-Trapdoor (log_g h) Binding Break |
| `C217` | `c217_rfc5869_hkdf_sha256_test_vector.py` | `symmetric_hash` | `model` | `library` | `self_check` | C217: RFC 5869 Official Test Vector Conformance — HKDF-SHA256 |
| `C218` | `c218_rfc7914_scrypt_kdf_conformance.py` | `symmetric_hash` | `model` | `library` | `self_check` | C218: RFC 7914 Scrypt Password KDF Official Vector Conformance |
| `C219` | `c219_rfc4493_aes_cmac_conformance.py` | `symmetric_hash` | `model` | `library` | `self_check` | C219: RFC 4493 AES-128-CMAC Official Test Vector Conformance |
| `C220` | `c220_cose_cbor_duplicate_key.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C220 [MODEL]: COSE/CBOR (RFC 9052 / RFC 8949) Binary Duplicate Map-Key Differential. |
| `C221` | `c221_jwt_kid_traversal_key_confusion_guard.py` | `symmetric_hash` | `model` | `library` | `self_check` | C221: JWT kid allowlist and asymmetric EdDSA verification (no HS256 confusion). |
| `C222` | `c222_frost_commitment_reuse_binding_guard.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C222: FROST threshold Schnorr commitment binding and nonce-reuse guard. |
| `C223` | `c223_kdf_memory_cost_downgrade_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C223: KDF memory/iteration cost downgrade attack. |
| `C224` | `c224_hmac_long_key_prehash_skip_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C224: HMAC long-key (> block_size) prehash-skip attack + RFC 4231 Case 6. |
| `C225` | `c225_slhdsa_wots_checksum_omission_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C225: SLH-DSA (SPHINCS+) WOTS+ checksum omission forgery attack. |
| `C226` | `c226_jwt_jku_ssrf_jwk_injection_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C226: JWT jku SSRF and embedded jwk header injection attack. |
| `C227` | `c227_hkdf_extract_salt_omission_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C227: HKDF-Extract salt omission vs RFC 5869 Test Case 1. |
| `C228` | `c228_cbc_mac_iv_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C228: CBC-MAC Attacker-Controlled IV Forgery (Cryptopals #49) |
| `C229` | `c229_jwt_alg_none_bypass.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C229: JWT `alg: none` Signature-Stripping Authentication Bypass |
| `C230` | `c230_argon2_zero_salt_lane_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C230: Memory-Hard KDF Static-Salt & Low-Cost TMTO Precomputation Attack |
| `C231` | `c231_k8s_sa_jwt_audience_confusion_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C231: Kubernetes ServiceAccount JWT audience confusion attack. |
| `C232` | `c232_hmac_inner_state_leak_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C232: Hmac Inner State Leak Key Recovery (NMAC01) |
| `C233` | `c233_hmac_truncated_8bit_forgery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C233: Hmac Truncated 8Bit Forgery (NMAC02) |
| `C234` | `c234_kmac_shake_domain_extension.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C234: Kmac Shake Domain Extension (NMAC03) |
| `C235` | `c235_poly1305_r_reuse_lattice.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C235: Poly1305 R Reuse Lattice (NMAC04) |
| `C236` | `c236_poly1305_r_clamp_omission.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C236: Poly1305 R Clamp Omission (NMAC05) |
| `C237` | `c237_gmac_h_recovery_nonce_reuse.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C237: Gmac H Recovery Nonce Reuse (NMAC06) |
| `C238` | `c238_cbc_mac_variable_length_extension.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C238: Cbc Mac Variable Length Extension (NMAC07) |
| `C239` | `c239_cmac_subkey_collision.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C239: Cmac Subkey Collision (NMAC08) |
| `C240` | `c240_pbkdf2_gpu_cost_crack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C240: Pbkdf2 Gpu Cost Crack (NMAC09) |
| `C241` | `c241_scrypt_tmto_downgrade.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C241: Scrypt Tmto Downgrade (NMAC10) |
| `C242` | `c242_argon2i_cache_timing_trace.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C242: Argon2I Cache Timing Trace (NMAC11) |
| `C243` | `c243_hkdf_salt_omission_cross_protocol.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C243: Hkdf Salt Omission Cross Protocol (NMAC12) |
| `C244` | `c244_hkdf_expand_info_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C244: Hkdf Expand Info Collision (NMAC13) |
| `C245` | `c245_ecvrf_cofactor_grinding_uniqueness.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C245: Ecvrf Cofactor Grinding Uniqueness (NMAC14) |
| `C246` | `c246_pedersen_small_order_binding_break.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C246: Pedersen Small Order Binding Break (NMAC15) |
| `C247` | `c247_jwt_alg_confusion_real_forgery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C247: Jwt Alg Confusion Real Forgery (NMAC16) |
| `C248` | `c248_recursive_snark_limb_overflow.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C248 [MODEL]: Recursive SNARK Verifier Public-Input Limb Overflow. |
| `C249` | `c249_aes_ctr_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C249: AES-CTR Nonce-Reuse Keystream Recovery (Many-Time Pad). |
| `C250` | `c250_aes_gcm_non96_iv.py` | `symmetric_hash` | `model` | `library` | `self_check` | C250: AES-GCM Non-96-bit IV GHASH Collision Demo. |
| `C251` | `c251_chacha20_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C251: ChaCha20 Stream-Cipher Nonce-Reuse Keystream Recovery (Two-Time Pad). |
| `C252` | `c252_siv_nonce_misuse_resistant.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C252: Nonce-Misuse-Resistant Synthetic-IV (SIV) AEAD Concept Demo. |
| `C253` | `c253_chacha20_aad_tag_integrity.py` | `symmetric_hash` | `model` | `library` | `self_check` | C253: ChaCha20-Poly1305 AAD Tampering & Tag-Corruption Rejection. |
| `C254` | `c254_aes_gcm_tag_truncation.py` | `symmetric_hash` | `model` | `library` | `self_check` | C254: AES-GCM Tag Truncation Blind Forgery |
| `C255` | `c255_aead_key_commitment.py` | `symmetric_hash` | `model` | `library` | `self_check` | C255: AEAD Key Commitment (SHA-256 Key-Commitment Tag) |
| `C256` | `c256_aes_gcm_zero_iv_leak.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C256: AES-GCM Fixed/Zero-IV Deterministic Ciphertext Equality Leak |
| `C257` | `c257_aes_gmac_aad_only.py` | `symmetric_hash` | `model` | `library` | `self_check` | C257: AES-GMAC (AAD-Only Authentication with Empty Plaintext) |
| `C258` | `c258_aes_key_wrap_rfc3394.py` | `symmetric_hash` | `model` | `library` | `self_check` | C258: RFC 3394 AES Key Wrap Integrity & Tamper Rejection |
| `C259` | `c259_poly1305_mac_standalone.py` | `symmetric_hash` | `model` | `library` | `self_check` | C259: Standalone Poly1305 One-Time MAC Integrity & Tamper Rejection |
| `C260` | `c260_aes_key_wrap_with_padding.py` | `symmetric_hash` | `model` | `library` | `self_check` | C260: RFC 5649 AES Key Wrap with Padding (Non-Aligned Key Lengths) |
| `C261` | `c261_aes_ccm_aead.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C261: RFC 3610 AES-256-CCM Authenticated Encryption |
| `C262` | `c262_aes_gcmsiv_nonce_misuse.py` | `symmetric_hash` | `model` | `library` | `self_check` | C262: RFC 8452 AES-256-GCM-SIV Nonce-Misuse Resistance |
| `C263` | `c263_aes_ocb3_aead.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C263: RFC 7253 AES-256-OCB3 Authenticated Encryption |
| `C264` | `c264_aes_gcm_siv_vs_gcm_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C264: AES-GCM Nonce-Reuse Keystream Recovery vs AES-GCM-SIV Resistance |
| `C265` | `c265_chacha20_poly1305_poly_key_reuse.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C265: Poly1305 One-Time Key Reuse MAC Forgery |
| `C266` | `c266_aes_ctr_counter_wrap_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C266: AES-CTR Small-Counter (8-bit) Wraparound Keystream Reuse |
| `C267` | `c267_aes_gcm_zero_ghash_key_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C267: AES-GCM Zero GHASH Subkey (H = 0) Universal Tag Forgery |
| `C268` | `c268_mldsa_nonce_reuse_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C268: Dilithium / ML-DSA Masking-Nonce Reuse Secret-Key Recovery |
| `C269` | `c269_aes_gcm_gf2_128_root_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C269: AES-GCM Forbidden Attack — Exact GF(2^128) GHASH Key Recovery |
| `C270` | `c270_aead_partitioning_oracle.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C270: AEAD Multi-Key Partitioning-Oracle Key Recovery (Len-Grubbs-Ristenpart'21) |
| `C271` | `c271_aead_stream_reorder_truncation.py` | `symmetric_hash` | `model` | `library` | `self_check` | C271: Streaming AEAD Chunk Reordering & Truncation vs. STREAM AAD Binding |
| `C272` | `c272_aead_counter_wrap_rekey.py` | `symmetric_hash` | `model` | `library` | `self_check` | C272: AEAD Transport 16-Bit Sequence-Counter Nonce Wrap-Around vs. Rekey Limit |
| `C273` | `c273_aead_tag_truncation_amp.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C273: AEAD Tag-Truncation Forgery Amplification (12-Bit Tag vs. 128-Bit Tag) |
| `C274` | `c274_aes_xts_sector_swap_malleability.py` | `symmetric_hash` | `model` | `library` | `self_check` | C274: AES-XTS Disk-Encryption Tweak-Reuse Block-Swapping Malleability vs. AEAD |
| `C275` | `c275_bidirectional_aead_nonce_clash.py` | `symmetric_hash` | `model` | `library` | `self_check` | C275: Bidirectional AEAD Shared-Key Counter Nonce Clash vs. Directional HKDF |
| `C276` | `c276_aead_aad_omission_replay.py` | `symmetric_hash` | `model` | `library` | `self_check` | C276: AEAD Unauthenticated Associated-Data (AAD) Omission Cross-Tenant Replay |
| `C277` | `c277_aes_gcm_forged_tag_from_h.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C277: AES-GCM Arbitrary Tag Forgery After Nonce-Reuse GHASH Key (`H`) Recovery |
| `C278` | `c278_aead_multimsg_crib_drag.py` | `symmetric_hash` | `model` | `library` | `self_check` | C278: Multi-Message AEAD Nonce-Reuse Keystream Crib-Dragging Recovery |
| `C279` | `c279_aes_gcm_siv_polyval_key_reuse_forgery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C279: AES-GCM-SIV / POLYVAL Auth-Key Reuse Forgery |
| `C280` | `c280_aes_ocb2_minimal_block_forgery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C280: AES-OCB2 Minimal-Block Forgery (Inoue-Minematsu Attack) |
| `C281` | `c281_chacha20_poly1305_invisible_salamanders.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C281: AEAD Key-Committing Failure ("Invisible Salamanders") |
| `C282` | `c282_acorn_ascon_nonce_misuse_state_recovery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C282: Ascon / Duplex-Sponge AEAD Nonce-Reuse Keystream Leak |
| `C283` | `c283_aes_gcm_short_tag_truncation_forgery.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C283: Truncated AES-GCM Tag Forgery (Ferguson's Attack Principle) |
| `C284` | `c284_aes_xts_sector_tweak_reuse_malleability.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C284: Disk Encryption AES-XTS Snapshot-Diff Block-Splicing Malleability |
| `C285` | `c285_chacha20_poly1305_r_clamp_verification.py` | `symmetric_hash` | `attack` | `library` | `published_constant` | C285: RFC 8439 Poly1305 Unclamped Key-Forging vs Clamped Key Control |
| `C286` | `c286_macsec_pn_exhaustion_sak_rotation.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C286: MACsec (802.1AE) 32-Bit Packet-Number Exhaustion Without XPN/SAK Rotation |
| `C287` | `c287_zk_recursive_snark_frozen_heart_fiat_shamir.py` | `symmetric_hash` | `model` | `self-built` | `self_check` | C287: Recursive SNARK "Frozen Heart" Fiat-Shamir Missing Public-Input Absorption |
| `C288` | `c288_wycheproof_aes_gcm_edge_cases.py` | `symmetric_hash` | `model` | `library` | `self_check` | C288: Project Wycheproof Real-Library Conformance — AES-GCM Edge Cases |
| `C289` | `c289_wycheproof_chacha20_poly1305_rfc8439.py` | `symmetric_hash` | `model` | `library` | `self_check` | C289: Project Wycheproof Real-Library Conformance — ChaCha20-Poly1305 RFC 8439 |
| `C290` | `c290_wycheproof_aes_ccm_conformance.py` | `symmetric_hash` | `model` | `library` | `published_constant` | C290: Wycheproof AES-128-CCM Conformance & Tag Rejection |
| `C291` | `c291_wycheproof_aes_ocb3_conformance.py` | `symmetric_hash` | `model` | `library` | `published_constant` | C291: Wycheproof AES-128-OCB3 Conformance & Tag Rejection |
| `C292` | `c292_wycheproof_aes_gcmsiv_conformance.py` | `symmetric_hash` | `model` | `library` | `published_constant` | C292: Wycheproof AES-256-GCM-SIV Conformance & Tag Rejection |
| `C293` | `c293_rfc3394_aes_keywrap_conformance.py` | `symmetric_hash` | `model` | `library` | `self_check` | C293: RFC 3394 AES-128 Key Wrap Official Vector Conformance |
| `C294` | `c294_hpke_nonce_reuse_export.py` | `symmetric_hash` | `model` | `library` | `self_check` | C294 [MODEL]: HPKE (RFC 9180) Encryption Context, Vector Conformance & Seq Overflow Guard. |
| `C295` | `c295_aead_invisible_salamanders_key_commit_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C295: AEAD Invisible Salamanders key-commitment failure attack. |
| `C296` | `c296_aes_gcm_siv_nonce_misuse_ghash_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C296: AES-GCM nonce-reuse XOR leak vs AES-GCM-SIV synthetic nonce guard. |
| `C297` | `c297_aes_xts_sector_tweak_reuse_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C297: AES-XTS sector tweak reuse attack. |
| `C298` | `c298_poly1305_s_carry_wrap_attack.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C298: Poly1305 final (a + s) mod 2^128 carry-wrap bug + RFC 8439 vector. |
| `C299` | `c299_ascon_sponge_nonce_misuse_state_attack.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C299: Ascon sponge nonce-misuse keystream XOR leak attack. |
| `C300` | `c300_aes_gcm_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C300: AES-GCM Nonce-Reuse (Joux's Forbidden Attack). |
| `C301` | `c301_chacha20_poly1305_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C301: ChaCha20-Poly1305 Nonce-Reuse Poly1305 Key Recovery & Forgery. |
| `C302` | `c302_aes_gcm_multiblock_aad.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C302: AES-GCM Forbidden-Attack Multi-Block + Non-Empty AAD Forgery. |
| `C303` | `c303_aes_gcm_short_nonce_collision.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C303: AES-GCM Short (20-bit) Nonce Birthday Collision & Keystream Recovery |
| `C304` | `c304_aead_invisible_salamander_commitment.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C304: AEAD Key-Commitment (Invisible Salamander) vs. Committing Tag Binding |
| `C305` | `c305_sponge_mac_state_continuation.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C305: Unpadded Sponge-Hash MAC State-Continuation Forgery vs. Keyed BLAKE2b |
| `C306` | `c306_aes_cbcr_arbitrary_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C306: AES-CBC-R — Arbitrary Ciphertext Forgery via Padding Oracle |
| `C307` | `c307_aes128_2r_structural_diff.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C307: AES-128 2-Round Structural Zero-Difference (Impossible-Differential) Distinguisher |
| `C308` | `c308_frost_nonce_reuse.py` | `symmetric_hash` | `attack` | `vector` | `external_vector` | C308: 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Control. |
| `C309` | `c309_gcm_multiblock_forgery_from_h.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C309: Gcm Multiblock Forgery From H (NAEAD01) |
| `C310` | `c310_gcm_non96_iv_collision.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C310: Gcm Non96 Iv Collision (NAEAD02) |
| `C311` | `c311_gcm_siv_polyval_key_reuse.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C311: Gcm Siv Polyval Key Reuse (NAEAD03) |
| `C312` | `c312_ccm_counter_overflow_reuse.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C312: Ccm Counter Overflow Reuse (NAEAD04) |
| `C313` | `c313_ocb3_offset_collision_forgery.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C313: Ocb3 Offset Collision Forgery (NAEAD05) |
| `C314` | `c314_aes_xts_sector_tweak_reuse.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C314: Aes Xts Sector Tweak Reuse (NAEAD06) |
| `C315` | `c315_aead_partitioning_oracle_key_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C315: Aead Partitioning Oracle Key Recovery (NAEAD07) |
| `C316` | `c316_invisible_salamander_commitment_break.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C316: Invisible Salamander Commitment Break (NAEAD08) |
| `C317` | `c317_ascon_nonce_misuse_state_recovery.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C317: Ascon Nonce Misuse State Recovery (NAEAD09) |
| `C318` | `c318_sponge_mac_state_continuation.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C318: Sponge Mac State Continuation (NAEAD10) |
| `C319` | `c319_tag_truncation_amplification.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C319: Tag Truncation Amplification (NAEAD11) |
| `C320` | `c320_aead_aad_omission_replay.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C320: Aead Aad Omission Replay (NAEAD12) |
| `C321` | `c321_aead_stream_reorder_truncation.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C321: Aead Stream Reorder Truncation (NAEAD13) |
| `C322` | `c322_key_commitment_multi_key_confusion.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C322: Key Commitment Multi Key Confusion (NAEAD14) |
| `C323` | `c323_aead_rekey_counter_wrap.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C323: Aead Rekey Counter Wrap (NAEAD15) |
| `C324` | `c324_siv_nonce_misuse_resistance_test.py` | `symmetric_hash` | `attack` | `library` | `self_check` | C324: Siv Nonce Misuse Resistance Test (NAEAD16) |
| `C325` | `c325_poly1305_poly_key_reuse_gcm.py` | `symmetric_hash` | `attack` | `self-built` | `self_check` | C325: Poly1305 Poly Key Reuse Gcm (NAEAD17) |
| `C326` | `c326_rsa_bleichenbacher_million_msg_interval_shrink.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C326: Bleichenbacher Million-Message Interval Shrinkage |
| `C327` | `c327_accumulators_rsa_missing_coprime_poe.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C327: RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check |
| `C328` | `c328_pkcs11_cka_extractable_policy_guard.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C328 [MODEL]: PKCS#11 HSM `CKA_EXTRACTABLE=False` & `CKA_SENSITIVE=True` Policy Guard. |
| `C329` | `c329_rsa_pkcs1_padding_oracle.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C329: RSA PKCS#1 v1.5 Bleichenbacher padding oracle attack. |
| `C330` | `c330_rsa_sliding_window_flush_reload.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C330: RSA sliding-window Flush+Reload side-channel attack. |
| `C331` | `c331_utf8_overlong_encoding_traversal.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C331: UTF-8 overlong encoding path-traversal attack. |
| `C332` | `c332_roca_weak_prime_fingerprint.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C332: ROCA (CVE-2017-15361) weak-prime fingerprint detection. |
| `C333` | `c333_rsa_partial_key_exposure.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C333: RSA partial key exposure (d LSBs) attack. |
| `C334` | `c334_manger_oaep_b_oracle.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C334: Manger's RSA-OAEP B-oracle attack vs constant-time uniform error. |
| `C335` | `c335_rsa_small_crt_dp_exponent.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C335: RSA small CRT exponent dp factoring attack. |
| `C336` | `c336_c2a_verify.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C336 (RSA-896) and C2A (RSA-250) Published Factorization Verification. |
| `C337` | `c337_factoring_ladder.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C337: Scaled RSA Factoring Ladder (Pollard's rho + Brent) across 35-bit, 48-bit, and 60-bit semiprimes. |
| `C338` | `c338_batch_gcd.py` | `rsa_factoring` | `model` | `library` | `self_check` | C338: Shared-Prime Key Corpus (Batch GCD via Product Tree & Remainder Tree). |
| `C339` | `c339_wiener_sweep.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C339: Wiener Small-d Attack Sweep across delta in {0.20, 0.25, 0.28, 0.30, 0.33, 0.40}. |
| `C340` | `c340_rsa_pss_vs_pkcs1v15.py` | `rsa_factoring` | `model` | `library` | `self_check` | C340: RSA-PSS Randomized Salt vs PKCS#1 v1.5 Deterministic Signature Comparison. |
| `C341` | `c341_wiener_vs_bd_boundary.py` | `rsa_factoring` | `model` | `library` | `self_check` | C341: RSA Small-d Boundary Summary (Wiener 0.25 vs Boneh-Durfee 0.292). |
| `C342` | `c342_pollard_rho_dlog.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C342: Pollard's Rho Discrete-Log Attack (Floyd Cycle-Finding). |
| `C343` | `c343_rsa_cross_mode_confusion.py` | `rsa_factoring` | `model` | `library` | `self_check` | C343: RSA PKCS#1 v1.5 Cross-Mode Padding Confusion (0x00 0x02 vs 0x00 0x01). |
| `C344` | `c344_rsa_e3_low_msg.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C344: RSA e=3 Low-Message Cube-Root Attack (Single Ciphertext, No Broadcast). |
| `C345` | `c345_rsa_pss_salt_length.py` | `rsa_factoring` | `model` | `library` | `self_check` | C345: RSA-PSS Salt Length (salt_length=0 Deterministic vs MAX_LENGTH) |
| `C346` | `c346_rsa_oaep_label_binding.py` | `rsa_factoring` | `model` | `library` | `self_check` | C346: RSA-OAEP Label Context Binding |
| `C347` | `c347_rsa_oaep_ind_cpa.py` | `rsa_factoring` | `model` | `library` | `self_check` | C347: RSA-2048 OAEP IND-CPA Randomization & Ciphertext Tamper Rejection |
| `C348` | `c348_dixon_random_squares.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C348: Dixon's Random Squares Factoring Attack |
| `C349` | `c349_rsa_common_prime_multi_target.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C349: Multi-Target RSA Shared-Prime GCD Corpus Attack (50 Keys) |
| `C350` | `c350_rsa_degenerate_e1.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C350: RSA Degenerate Exponent (e = 1) Trivial Encryption & Signature Forgery |
| `C351` | `c351_rsa_multi_prime_shared_factor.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C351: Multi-Prime RSA (N = p*q*r) Shared-Factor GCD Corpus Recovery |
| `C352` | `c352_rsa_reused_prime_different_e.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C352: RSA Shared-Prime Cross-Key Private-Exponent Recovery |
| `C353` | `c353_roca_primorial_factoring.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C353: ROCA (CVE-2017-15361) Primorial-Structured RSA Prime Factoring |
| `C354` | `c354_noisy_robot_bleichenbacher_oracle.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C354: Noise-Resilient Bleichenbacher / ROBOT Padding Oracle Attack |
| `C355` | `c355_rsa_small_crt_dp_gcd.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C355: RSA Small CRT Exponent (d_p) Factorization via Fermat-GCD Search |
| `C356` | `c356_rsa_partial_key_msb_d.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C356: RSA Partial Key Exposure — Recovering Private Exponent `d` from Top Half of `d` |
| `C357` | `c357_blind_rsa_factor_reuse_link.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C357: Blind-RSA (RFC 9474) Unlinkability Break on Blinding-Factor Reuse |
| `C358` | `c358_drown_cross_protocol_rsa.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C358: TLS 1.2 DROWN Cross-Protocol Shared-RSA-Key Oracle Decryption |
| `C359` | `c359_noisy_manger_oaep_oracle.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C359: RSA-OAEP Manger's Attack with Noisy (>= B) Timing Oracle |
| `C360` | `c360_pss_zero_constant_refresh.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C360: Proactive Secret Sharing (PSS) Missing Zero-Constant Refresh Check |
| `C361` | `c361_rsa_sign_decrypt_key_reuse.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C361: RSA Key Reuse Across Signing & Decryption — Blinding Decryption Oracle |
| `C362` | `c362_iot_batch_gcd_shared_prime.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C362: Embedded IoT Shared-Entropy RSA Multi-Target Batch-GCD Recovery |
| `C363` | `c363_bleichenbacher_si_narrowing.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C363: RSA-PKCS#1 v1.5 Bleichenbacher Adaptive `s_i` Interval-Narrowing Step |
| `C364` | `c364_rsa_d_to_pq_miller_rabin.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C364: RSA Factoring `(N, e, d) -> (p, q)` via Miller-Rabin Square-Root Extraction |
| `C365` | `c365_rsa_oaep_label_confusion.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C365: RSA-OAEP Ignored Label (`lHash`) Cross-Context Ciphertext Confusion |
| `C366` | `c366_rsa_imbalanced_prime_rho.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C366: Imbalanced RSA Primes (`p << q`) Fast Pollard-Rho Factoring Exposure |
| `C367` | `c367_rsa_pkcs1_short_ps_check.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C367: RSA-PKCS#1 v1.5 Missing Minimum Padding-Length Check (`len(PS) >= 8`) |
| `C368` | `c368_rsa_common_modulus_bezout.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C368: RSA Multi-Recipient Common-Modulus Bezout Recovery (`gcd(e_1, e_2) = 1`) |
| `C369` | `c369_blind_rsa_unblinded_factor_oracle_forgery.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C369: Blind RSA Homomorphic Multiplicative Forgery vs. RFC 9474 RSABSSA |
| `C370` | `c370_rsa_wiener_large_e_continued_fractions.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C370: RSA 2048-bit Small-d Continued-Fraction Factoring (Wiener) |
| `C371` | `c371_pollard_kangaroo_bounded_dlog.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C371: Pollard's Kangaroo (Lambda) Bounded-Range Discrete Logarithm |
| `C372` | `c372_williams_p_plus_1_lucas_factoring.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C372: Williams' p+1 Factoring via Lucas Sequences |
| `C373` | `c373_rsa_rabin_chosen_ciphertext_root_factoring.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C373: Rabin Cryptosystem Chosen-Ciphertext Square-Root Factoring |
| `C374` | `c374_rsa_bleichenbacher_06_cube_root_forge.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C374: Bleichenbacher '06 — Forging RSA-2048 Signatures with Just a Cube Root |
| `C375` | `c375_rsa_parity_lsb_binary_search_decrypt.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C375: Decrypting RSA Using ONLY a 1-Bit "Is Plaintext Even or Odd?" Oracle |
| `C376` | `c376_tls_drown_sslv2_bleichenbacher_cross_protocol.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C376: DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack |
| `C377` | `c377_tls_freak_export_rsa_512_factoring.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C377: FREAK (CVE-2015-0204) Export RSA Downgrade & Ephemeral Key Factoring |
| `C378` | `c378_hsm_pkcs11_cka_extractable_wrap_leak.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C378: PKCS#11 HSM CKA_WRAP + CKA_DECRYPT Key-Extraction Conflict |
| `C379` | `c379_pkcs11_hsm_wrap_key_attribute_oracle.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C379: PKCS#11 HSM `C_WrapKey` Attribute-Conflict Key Extraction Oracle |
| `C380` | `c380_rsa_crt_qinv_sign_leak_attack.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C380: RSA-CRT qinv fault leak (gcd(sig^e - m, n) -> p) vs post-sign verify. |
| `C381` | `c381_pkcs1_digestinfo_null_injection_attack.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C381: PKCS#1 v1.5 DigestInfo ASN.1 NULL-parameter injection attack. |
| `C382` | `c382_rsa_multiprime_unbalanced_factor_attack.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C382: RSA multi-prime unbalanced factor attack. |
| `C383` | `c383_rsa_pss_zero_salt_deterministic_attack.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C383: RSA-PSS zero-salt deterministic signature vs random-salt PSS guard. |
| `C384` | `c384_iot_batch_gcd_shared_prime_attack.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C384: IoT batch-GCD shared-prime RSA factoring attack. |
| `C385` | `c385_rsa_shared_prime_weak_rng_attack.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C385: RSA shared-prime weak RNG factoring attack. |
| `C386` | `c386_rsa_e3_cube_root_unpadded_attack.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C386: RSA e=3 unpadded cube-root attack vs RSA-OAEP padding. |
| `C387` | `c387_common_modulus.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C387: RSA Common Modulus Attack (2048-bit, 200 seeded trials). |
| `C388` | `c388_fermat_close_primes.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C388: Fermat's Close-Prime RSA Factorization (2048-bit, \|p - q\| < 2^520, 20 seeded trials). |
| `C389` | `c389_e3_sig_forgery.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C389: Bleichenbacher e=3 Signature Forgery (Lax PKCS#1 v1.5 Verifier, 2048-bit). |
| `C390` | `c390_weak_prng_rsa.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C390: Weak-PRNG RSA Shared-Prime Keygen Attack. |
| `C391` | `c391_textbook_rsa_homomorphism.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C391: Textbook RSA Multiplicative Homomorphism & Existential Signature Forgery. |
| `C392` | `c392_manger_oracle.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C392: RSA-OAEP Manger's Attack (1-Bit >= B Oracle) vs Uniform-Error Control. |
| `C393` | `c393_rsa_leaked_dp.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C393: RSA-CRT Prime Recovery from Leaked d_p Only. |
| `C394` | `c394_pollard_p_minus_1.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C394: Pollard's p - 1 Smooth-Prime RSA Factoring. |
| `C395` | `c395_williams_p_plus_1.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C395: Williams' p + 1 Smooth-Order RSA Factoring (Lucas Sequences). |
| `C396` | `c396_lenstra_ecm.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C396: Lenstra Elliptic-Curve Method (ECM) Small-Factor Extraction. |
| `C397` | `c397_rsa_blind_sig_forgery.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C397: Textbook RSA Unconstrained Blind-Signature Forgery |
| `C398` | `c398_rsa_leaked_d_factoring.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C398: RSA Factoring from Leaked (N, e, d) via Square-Root of Unity |
| `C399` | `c399_rabin_cca_factoring.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C399: Rabin (e = 2) Chosen-Ciphertext Factoring Attack |
| `C400` | `c400_rsa_leaked_phi_factoring.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C400: RSA-2048 Closed-Form Factoring from Leaked phi(N) |
| `C401` | `c401_pollard_pm1_factoring.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C401: Pollard's p-1 Factoring on B-Smooth RSA Primes |
| `C402` | `c402_pollard_rho_dlog.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C402: Pollard's Rho Discrete Logarithm (Floyd Cycle Detection) |
| `C403` | `c403_rsa_small_m_cuberoot.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C403: RSA e=3 Unpadded Small-Message Cube-Root Recovery |
| `C404` | `c404_rsa_crt_dp_dq_mismatch.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C404: RSA-CRT dp/dq Fault-Injection Key Recovery |
| `C405` | `c405_rsa_small_crt_dp.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C405: RSA Small CRT Exponent (dp) Factoring Attack |
| `C406` | `c406_rsa_pkcs1v15_bleichenbacher_06_cube.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C406: Bleichenbacher '06 RSA e=3 Signature Forgery (Trailing Garbage) |
| `C407` | `c407_rsa_malleable_unpadded_multiply.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C407: Unpadded RSA Chosen-Ciphertext Multiplicative Blinding Attack |
| `C408` | `c408_rsa_fermat_imbalanced_shift.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C408: Generalized Fermat Factoring on Small-Ratio Primes (p ~ k*q) |
| `C409` | `c409_rsa_wiener_small_d_512.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C409: RSA Wiener Continued-Fraction Recovery on 512-bit Small-d Keys |
| `C410` | `c410_rsa_e3_bleichenbacher_suffix.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C410: RSA e=3 Bleichenbacher'06 Cube-Root Signature Forgery with Trailing Garbage |
| `C411` | `c411_rsa_oaep_mgf1_truncation_attack.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C411: RSA-OAEP MGF1 label/truncation mismatch attack. |
| `C412` | `c412_bleichenbacher.py` | `rsa_factoring` | `model` | `library` | `self_check` | C412: Bleichenbacher (1998) PKCS#1 v1.5 Padding-Oracle Attack (1024-bit RSA). |
| `C413` | `c413_rsa_lsb_oracle.py` | `rsa_factoring` | `model` | `library` | `self_check` | C413: RSA LSB / Parity Oracle Attack (1024-bit RSA). |
| `C414` | `c414_fermat_imbalance_2pow20.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C414: Fermat Imbalance 2Pow20 (NRSA01) |
| `C415` | `c415_lehman_40digit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C415: Lehman 40Digit (NRSA02) |
| `C416` | `c416_squfof_50digit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C416: Squfof 50Digit (NRSA03) |
| `C417` | `c417_cfrac_60digit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C417: Cfrac 60Digit (NRSA04) |
| `C418` | `c418_mpqs_100digit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C418: Mpqs 100Digit (NRSA05) |
| `C419` | `c419_pollard_rho_brent_80digit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C419: Pollard Rho Brent 80Digit (NRSA06) |
| `C420` | `c420_pollard_pm1_stage2_sweep.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C420: Pollard Pm1 Stage2 Sweep (NRSA07) |
| `C421` | `c421_williams_pp1_lucas.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C421: Williams Pp1 Lucas (NRSA08) |
| `C422` | `c422_ecm_stage2_120bit_factor.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C422: Ecm Stage2 120Bit Factor (NRSA09) |
| `C423` | `c423_gnfs_cost_model_60digit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C423: Gnfs Cost Model 60Digit (NRSA10) |
| `C424` | `c424_index_calculus_gf_p_40bit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C424: Index Calculus Gf P 40Bit (NRSA11) |
| `C425` | `c425_nfs_polynomial_selection_murphy.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C425: Nfs Polynomial Selection Murphy (NRSA12) |
| `C426` | `c426_incremental_batch_gcd_1e5.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C426: Incremental Batch Gcd 1E5 (NRSA13) |
| `C427` | `c427_implicit_factorization_msb.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C427: Implicit Factorization Msb (NRSA14) |
| `C428` | `c428_implicit_factorization_lsb.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C428: Implicit Factorization Lsb (NRSA15) |
| `C429` | `c429_approximate_common_divisor_dghv.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C429: Approximate Common Divisor Dghv (NRSA16) |
| `C430` | `c430_common_modulus_linear_padding.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C430: Common Modulus Linear Padding (NRSA17) |
| `C431` | `c431_hastad_linear_padding_multivariate.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C431: Hastad Linear Padding Multivariate (NRSA18) |
| `C432` | `c432_coppersmith_unknown_prefix_suffix.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C432: Coppersmith Unknown Prefix Suffix (NRSA19) |
| `C433` | `c433_boneh_durfee_herrmann_may_sublattice.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C433: Boneh Durfee Herrmann May Sublattice (NRSA20) |
| `C434` | `c434_takagi_multipower_rsa.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C434: Takagi Multipower Rsa (NRSA21) |
| `C435` | `c435_multiprime_unbalanced_r4.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C435: Multiprime Unbalanced R4 (NRSA22) |
| `C436` | `c436_shared_prime_sign_encrypt_ca.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C436: Shared Prime Sign Encrypt Ca (NRSA23) |
| `C437` | `c437_boneh_durfee_frankel_partial_d.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C437: Boneh Durfee Frankel Partial D (NRSA24) |
| `C438` | `c438_partial_key_exposure_lsb_p.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C438: Partial Key Exposure Lsb P (NRSA25) |
| `C439` | `c439_rsa_crt_glitch_unknown_message.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C439: Rsa Crt Glitch Unknown Message (NRSA26) |
| `C440` | `c440_bleichenbacher_06_nonzero_prefix.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C440: Bleichenbacher 06 Nonzero Prefix (NRSA27) |
| `C441` | `c441_roca_fingerprint_bloom_1e5.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C441: Roca Fingerprint Bloom 1E5 (NRSA28) |
| `C442` | `c442_boneh_durfee_lattice_bound.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C442: Boneh-Durfee small private exponent (d < N^0.292) attack. |
| `C443` | `c443_franklin_reiter_linear_pad.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C443: Franklin-Reiter related-message attack (e=3, m2 = m1 + 1). |
| `C444` | `c444_pqc_acvp.py` | `rsa_factoring` | `model` | `vector` | `external_vector` | C444: Post-Quantum Cryptography (FIPS 203 ML-KEM & FIPS 204 ML-DSA) ACVP Verification. |
| `C445` | `c445_merkle_hellman_knapsack_lll_recovery.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C445: Merkle-Hellman Superincreasing Knapsack Trapdoor Break |
| `C446` | `c446_rsa_boneh_glenn_partial_key_exposure_lsb.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C446: RSA Partial Key Exposure (Known LSBs of `d` Recover `p, q`) |
| `C447` | `c447_rsa_coppersmith_franklin_reiter_affine_gcd.py` | `rsa_factoring` | `model` | `self-built` | `self_check` | C447: Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD |
| `C448` | `c448_dilithium_acvp_keygen_conformance.py` | `rsa_factoring` | `model` | `vector` | `external_vector` | C448 [MODEL]: ML-DSA (FIPS 204) ACVP KeyGen & Sign/Verify Conformance via dilithium_py. |
| `C449` | `c449_franklin_reiter.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C449: Franklin-Reiter Related-Message RSA Attack (e=3, 2048-bit, 50 seeded trials). |
| `C450` | `c450_babai_cvp.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C450: Babai's Nearest Plane CVP & LLL Orthogonality Defect. |
| `C451` | `c451_lwe_babai_cvp.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C451: LWE-to-CVP Reduction via Babai's Nearest Plane & LLL/BKZ. |
| `C452` | `c452_hastad_e5.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C452: Hastad Broadcast Attack (e = 5, 1024-bit RSA). |
| `C453` | `c453_hastad_linear_scale.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C453: Hastad Broadcast Attack with Known Scaling (m_i = a_i * m, e = 3). |
| `C454` | `c454_knapsack_lll_break.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C454: Merkle-Hellman Knapsack Cryptosystem Break via fpylll LLL |
| `C455` | `c455_rsa_small_e_coppersmith_pad.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C455: RSA e=3 Known-Prefix Short-Suffix Recovery |
| `C456` | `c456_rsa_roca_coppersmith_primorial_fingerprint.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C456: ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting |
| `C457` | `c457_hastad_broadcast.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C457: Hastad Broadcast Attack (e=3, k=3 recipients, 2048-bit moduli, 200 seeds) |
| `C458` | `c458_coppersmith_stereotyped.sage` | `rsa_factoring` | `attack` | `library` | `self_check` | """ |
| `C459` | `c459_hnp_fpylll_grid.py` | `rsa_factoring` | `model` | `library` | `self_check` | C459: ECDSA Biased-Nonce HNP Grid (P-256 & P-384) using fpylll LLL. |
| `C460` | `c460_coppersmith.sage` | `rsa_factoring` | `attack` | `library` | `self_check` | """ |
| `C461` | `c461_lwe_bkz_ladder.py` | `rsa_factoring` | `attack` | `library` | `self_check` | C461: LWE / SIS Scaling Ladder with fpylll BKZ (n = 20, 30, 40; q = 3329). |
| `C462` | `c462_boneh_durfee.sage` | `rsa_factoring` | `attack` | `library` | `self_check` | """ |
| `C463` | `c463_howgrave_graham_approximate_divisor_sweep.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C463: Howgrave Graham Approximate Divisor Sweep (NCOP01) |
| `C464` | `c464_coppersmith_bivariate_resultant_vs_groebner.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C464: Coppersmith Bivariate Resultant Vs Groebner (NCOP02) |
| `C465` | `c465_coppersmith_gf2n_small_root.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C465: Coppersmith Gf2N Small Root (NCOP03) |
| `C466` | `c466_coppersmith_unknown_modulus_divisor.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C466: Coppersmith Unknown Modulus Divisor (NCOP04) |
| `C467` | `c467_bkz_blocksize_sweep_coppersmith.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C467: Bkz Blocksize Sweep Coppersmith (NCOP05) |
| `C468` | `c468_lll_delta_sweep_root_boundary.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C468: LLL Delta-Parameter Sweep & Coppersmith Root Boundary |
| `C469` | `c469_simultaneous_diophantine_lagrange.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C469: Simultaneous Diophantine Lagrange (NCOP07) |
| `C470` | `c470_hnp_boneh_venkatesan_8bit.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C470: Hnp Boneh Venkatesan 8Bit (NCOP08) |
| `C471` | `c471_hnp_lsb_leakage_dimension_sweep.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C471: Hnp Lsb Leakage Dimension Sweep (NCOP09) |
| `C472` | `c472_hidden_subset_sum_nguyen_stern.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C472: Hidden Subset Sum Nguyen Stern (NCOP10) |
| `C473` | `c473_lagarias_odlyzko_knapsack_density.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C473: Lagarias Odlyzko Knapsack Density (NCOP11) |
| `C474` | `c474_truncated_lcg_cvp_state_recovery.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C474: Truncated Lcg Cvp State Recovery (NCOP12) |
| `C475` | `c475_truncated_lcg_frieze_3outputs.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C475: Truncated Lcg Frieze 3Outputs (NCOP13) |
| `C476` | `c476_bdd_enumeration_vs_babai.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C476: Bdd Enumeration Vs Babai (NCOP14) |
| `C477` | `c477_usvp_0292_transition.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C477: Usvp 0292 Transition (NCOP15) |
| `C478` | `c478_ntru_overstretched_dimension_sweep.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C478: Ntru Overstretched Dimension Sweep (NCOP16) |
| `C479` | `c479_noisy_knapsack_denser.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C479: Noisy Knapsack Denser (NCOP17) |
| `C480` | `c480_coppersmith_composite_gcd_obstruction.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C480: Coppersmith Composite Gcd Obstruction (NCOP18) |
| `C481` | `c481_schnorr_partial_nonce_coppersmith.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C481: Schnorr Partial Nonce Coppersmith (NCOP19) |
| `C482` | `c482_lll_basis_quality_metric_benchmark.py` | `rsa_factoring` | `attack` | `self-built` | `self_check` | C482: Lll Basis Quality Metric Benchmark (NCOP20) |
| `C483` | `c483_ecdsa_sighash_single_bug_bitcoin_zero_hash.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C483: Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug |
| `C484` | `c484_ecdsa_secp256k1_endomorphism_glv_check.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C484: secp256k1 GLV Endomorphism Cube-Root-of-Unity Verification |
| `C485` | `c485_ed25519_zip215_cofactor_ambiguity_split.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C485: Ed25519 ZIP-215 vs. Strict Consensus Chain-Split Edge Case |
| `C486` | `c486_ed448_goldilocks_cofactor_4_validation.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C486: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection |
| `C487` | `c487_secp256r1_invalid_point_infinity_bypass.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C487: NIST P-256 Point-at-Infinity Public Key Verification Bypass |
| `C488` | `c488_circom_eddsa_babyjubjub_cofactor_8.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C488: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA |
| `C489` | `c489_blind_ecdsa_ros_concurrent_sessions.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C489: Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions) |
| `C490` | `c490_signal_pqxdh_pqopk_guard.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C490 [MODEL]: Signal PQXDH One-Time Post-Quantum Prekey (`PQOPK`) Consumption Guard. |
| `C491` | `c491_mpc_ecdsa_presignature_single_use_guard.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C491 [MODEL]: Threshold ECDSA Presignature Single-Use Consumption Guard. |
| `C492` | `c492_xwing_mlkem_x25519_combiner_guard.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C492 [MODEL]: X-Wing (ML-KEM-768 + X25519) Ciphertext-Binding Combiner Guard. |
| `C493` | `c493_pqxdh_opk_exhaustion_downgrade.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C493: PQXDH one-time prekey (OPK) exhaustion downgrade attack. |
| `C494` | `c494_weierstrass_quadratic_twist_dlog.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C494: Weierstrass quadratic-twist invalid-curve point validation attack. |
| `C495` | `c495_ecdsa_lcg_nonce_prediction.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C495: ECDSA LCG nonce prediction key-recovery attack vs RFC 6979. |
| `C496` | `c496_ecdsa_malleability.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C496: ECDSA Signature Malleability (s vs n - s) & Low-s Canonicalization. |
| `C497` | `c497_x25519_small_order.py` | `ecc_dlog` | `model` | `library` | `self_check` | C497: X25519 / Ed25519 Small-Order Point (Cofactor-8 Torsion) Check. |
| `C498` | `c498_dh_mitm_vs_signed_ecdhe.py` | `ecc_dlog` | `model` | `library` | `self_check` | C498: Unauthenticated Diffie-Hellman MitM vs Signed-Ephemeral ECDHE. |
| `C499` | `c499_ed25519_context_sep.py` | `ecc_dlog` | `model` | `library` | `self_check` | C499: Ed25519 Deterministic Signing & Domain-Separation Context Check. |
| `C500` | `c500_x25519_clamping.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C500: X25519 Scalar Clamping & Bit-Masking Invariants (RFC 7748). |
| `C501` | `c501_forward_secrecy_ecdhe.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C501: Static-Static DH Forward-Secrecy Failure vs Ephemeral ECDHE. |
| `C502` | `c502_ed25519_batch_verify.py` | `ecc_dlog` | `model` | `library` | `self_check` | C502: Ed25519 Batch Verification & Single-Invalid-Signature Detection. |
| `C503` | `c503_dh_generator_validation.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C503: Diffie-Hellman Malicious Peer Public Key (pub=1 / pub=p-1) Collapse |
| `C504` | `c504_ecdsa_rfc6979_determinism.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C504: RFC 6979 Deterministic ECDSA Nonce Derivation (HMAC-DRBG) |
| `C505` | `c505_ed25519_canonical_s_check.py` | `ecc_dlog` | `model` | `library` | `self_check` | C505: Ed25519 RFC 8032 Canonical S < L Malleability Rejection |
| `C506` | `c506_p256_offcurve_point_rejection.py` | `ecc_dlog` | `model` | `library` | `self_check` | C506: NIST P-256 ECDH Off-Curve Public Key Point Rejection |
| `C507` | `c507_x448_key_agreement.py` | `ecc_dlog` | `model` | `library` | `self_check` | C507: RFC 7748 X448 (Curve448) 56-Byte ECDH Key Agreement |
| `C508` | `c508_ed448_sign_verify.py` | `ecc_dlog` | `model` | `library` | `self_check` | C508: RFC 8032 Ed448 (114-Byte Signature) Sign/Verify & Tamper Rejection |
| `C509` | `c509_ecdsa_secp256k1_low_s.py` | `ecc_dlog` | `model` | `library` | `self_check` | C509: secp256k1 ECDSA Sign/Verify & BIP-62 Low-S Canonicalization |
| `C510` | `c510_x509_ed25519_cert_verify.py` | `ecc_dlog` | `model` | `library` | `self_check` | C510: X.509 v3 Ed25519 Self-Signed Certificate Verification & TBS Tamper Check |
| `C511` | `c511_ecdsa_zero_sig_bypass.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C511: ECDSA r=0 / s=0 Signature Verification Bypass (Psychic Signatures) |
| `C512` | `c512_ecdh_twist_security_leak.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C512: Elliptic Curve Quadratic-Twist ECDH Small-Subgroup Key-Bit Leak |
| `C513` | `c513_ed25519_small_order_pubkey_bypass.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C513: Ed25519 Cofactor / Identity Public-Key Verification Bypass |
| `C514` | `c514_ecdsa_hash_truncation_confusion.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C514: ECDSA Raw-Message Truncation Confusion Forgery |
| `C515` | `c515_ecdsa_low_r_grinding_distinguisher.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C515: ECDSA Low-r Signature Grinding Bias Distinguisher |
| `C516` | `c516_smart_anomalous_ecdlp.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C516: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p) |
| `C517` | `c517_mov_supersingular_ecdlp.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C517: MOV / Low-Embedding-Degree Supersingular ECDLP Reduction |
| `C518` | `c518_dh_subgroup_pohlig_crt.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C518: Diffie-Hellman Small-Subgroup Confinement + Pohlig-Hellman CRT Recovery |
| `C519` | `c519_curveball_cve_2020_0601.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C519: Curveball (CVE-2020-0601) — ECC Custom Generator Spoofing |
| `C520` | `c520_ecvrf_cofactor_uniqueness.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C520: ECVRF Non-Unique Output Grinding via Cofactor Torsion vs. RFC 9381 |
| `C521` | `c521_sidh_torsion_aux.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C521: SIDH / Isogeny Torsion-Point Auxiliary-Information Attack (Castryck-Decru Model) |
| `C522` | `c522_jwe_invalid_curve_cve_2017_11424.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C522: JWE ECDH-ES Invalid-Curve Key Recovery (CVE-2017-11424) |
| `C523` | `c523_dh_logjam_precomputation.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C523: Diffie-Hellman Logjam (CVE-2015-4000) — Shared-Prime Precomputation |
| `C524` | `c524_ecdh_twist_confinement.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C524: x-Only ECDH Quadratic-Twist Confinement Attack vs. Twist-Secure Curve25519 |
| `C525` | `c525_ed25519_unclamped_identity_key.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C525: Ed25519 / Schnorr Unclamped Zero/Order-Multiple Scalar Small-Subgroup Key |
| `C526` | `c526_ecdsa_public_only_nonce.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C526: ECDSA Public-Input-Only Nonce (`k = H(msg)`) Total Key Recovery vs. RFC 6979 |
| `C527` | `c527_vm_fork_prng_ecdsa_reuse.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C527: Forked-VM PRNG State Reuse — Cross-Process ECDSA Nonce Collision |
| `C528` | `c528_ed25519_noncanonical_r_encoding.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C528: Ed25519 / Schnorr Non-Canonical Field Encoding (`x + p`) Malleability |
| `C529` | `c529_schnorr_identity_point_bypass.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C529: Schnorr / EdDSA Missing Identity-Point Rejection (`R = O`, `pk = O`, `s = 0`) |
| `C530` | `c530_vrf_ecvrf_nonunique_cofactor_grinding.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C530: ECVRF Non-Unique Output Grinding via Low-Order Torsion Point |
| `C531` | `c531_threshold_ecdsa_gg18_missing_paillier_range_proof.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C531: Threshold ECDSA (GG18 / BitForge-Style) Missing Paillier MtA Range Proof |
| `C532` | `c532_signal_x3dh_missing_opk_replay.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C532: Signal X3DH Missing One-Time Prekey (OPK) Handshake Replay |
| `C533` | `c533_frost_threshold_schnorr_drijvers_parallel.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C533: FROST / MuSig1 Parallel-Session Nonce-Linearity Forgery |
| `C534` | `c534_eddsa_batch_verify_small_weight_cancellation.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C534: EdDSA / Schnorr Batch Verification Missing Random Weights |
| `C535` | `c535_smart_anomalous_curve_padic_dlog.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C535: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p) |
| `C536` | `c536_ecdsa_polynonce_quadratic_relation_recovery.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C536: ECDSA Polynonce / Affine Nonce Recurrence Key Recovery |
| `C537` | `c537_babystep_giantstep_ecdlp_small_subgroup.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C537: Shanks Baby-Step Giant-Step (BSGS) Exact ECDLP Solver |
| `C538` | `c538_ecdsa_lattice_biased_msb_hnp_2d.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C538: ECDSA Hidden Number Problem (HNP) 2D Gauss Lattice Reduction |
| `C539` | `c539_ecdsa_psychic_signature_zero_r_cve_2022_21449.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C539: Java "Psychic Signatures" (CVE-2022-21449) — Forging ANY ECDSA Signature with (0, 0) |
| `C540` | `c540_dsks_ecdsa_public_key_recovery_claim.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C540: Duplicate-Signature Key Selection (DSKS) — Stealing Ownership of an ECDSA Signature |
| `C541` | `c541_ecdh_twist_security_invalid_curve_leak.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C541: Extracting an ECC Private Key Using Points NOT on the Curve (Quadratic Twist) |
| `C542` | `c542_tls_logjam_512bit_export_dh_downgrade.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C542: Logjam (CVE-2015-4000) Export DH Downgrade & Small-Prime DLOG Recovery |
| `C543` | `c543_schnorr_taproot_tweak_missing_even_y.py` | `ecc_dlog` | `model` | `library` | `self_check` | C543: BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch |
| `C544` | `c544_x25519_all_zero_shared_secret_check.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C544: X25519 All-Zero Shared Secret Low-Order Point Check |
| `C545` | `c545_solana_ed25519_sysvar_missing_program_id.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C545: Solana Ed25519 Precompile Missing Instruction Program-ID Check |
| `C546` | `c546_vdf_wesolowski_small_order_element_forgery.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C546: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery |
| `C547` | `c547_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C547: Threshold ECDSA BitForge (CVE-2023-33241) Small-Factor Paillier Attack |
| `C548` | `c548_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C548: PQXDH / Hybrid KEM Combiner Non-IND-CCA2 Ciphertext-Swap Flaw |
| `C549` | `c549_wycheproof_ecdsa_p256_strict_der.py` | `ecc_dlog` | `model` | `library` | `self_check` | C549: Project Wycheproof Real-Library Conformance — ECDSA P-256 Strict DER |
| `C550` | `c550_wycheproof_x25519_low_order_points.py` | `ecc_dlog` | `model` | `library` | `self_check` | C550: Project Wycheproof Real-Library Conformance — X25519 Low-Order Points |
| `C551` | `c551_wycheproof_ed25519_rfc8032_conformance.py` | `ecc_dlog` | `model` | `library` | `self_check` | C551: RFC 8032 / Wycheproof Ed25519 Real-Library Conformance |
| `C552` | `c552_rfc7748_x448_conformance.py` | `ecc_dlog` | `model` | `library` | `self_check` | C552: RFC 7748 X448 Key Exchange Conformance & Low-Order Rejection |
| `C553` | `c553_rfc8032_ed448_conformance.py` | `ecc_dlog` | `model` | `library` | `self_check` | C553: RFC 8032 Ed448 Signature Conformance & Tamper Rejection |
| `C554` | `c554_threshold_ecdsa_mta_abort_guard.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C554: Threshold ECDSA MtA share conversion and abort-on-fault guard. |
| `C555` | `c555_branchy_montgomery_ladder_leak_attack.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C555: Branchy square-and-multiply exponentiation timing/power leak attack. |
| `C556` | `c556_ed25519_small_order_malleability_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C556: Ed25519 signature malleability (S >= L) attack. |
| `C557` | `c557_x25519_all_zero_shared_secret_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C557: X25519 all-zero shared secret (low-order point) attack. |
| `C558` | `c558_curve25519_cofactor8_torsion_leak_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C558: Curve25519 cofactor-8 torsion leak vs RFC 7748 clamped X25519 guard. |
| `C559` | `c559_sm2_ecdsa_cross_curve_key_reuse.py` | `ecc_dlog` | `model` | `library` | `self_check` | C559: SM2 / ECDSA cross-curve key reuse guard. |
| `C560` | `c560_ed25519ph_pure_domain_confusion_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C560: Ed25519ph vs pure Ed25519 domain separation attack. |
| `C561` | `c561_ecdsa_zero_r_s_check_omission_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C561: ECDSA r=0 / s=0 range-check omission attack. |
| `C562` | `c562_ed448_cofactor4_torsion_injection_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C562: Ed448 cofactor-4 torsion injection and signature verification. |
| `C563` | `c563_ecdh_point_at_infinity_zero_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C563: ECDH point-at-infinity / all-zero public key rejection + RFC 7748 vector. |
| `C564` | `c564_schnorr_rogue_key_musig_attack.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C564: Schnorr MuSig rogue-key attack vs MuSig2 key-aggregation coefficients. |
| `C565` | `c565_ecdsa_nonce_reuse.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C565: ECDSA Nonce Reuse on P-256 and P-384 (1,000 pairs per curve + 1,000 negative controls). |
| `C566` | `c566_pohlig_hellman.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C566: Pohlig-Hellman Discrete Log on Smooth-Order Multiplicative Group (50 seeded trials). |
| `C567` | `c567_invalid_curve_ecdh.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C567: Invalid-Curve Attack on ECDH (Weierstrass curve without point-on-curve validation). |
| `C568` | `c568_ecdsa_lcg_nonces.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C568: ECDSA with Linear-Congruential (LCG) Nonces k_i = (a*k_{i-1} + c) mod n. |
| `C569` | `c569_dh_small_subgroup.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C569: Diffie-Hellman Small-Subgroup Confinement Attack. |
| `C570` | `c570_schnorr_rogue_key.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C570: Schnorr Nonce-Reuse Key Recovery & Naive Multi-Sig Rogue-Key Attack. |
| `C571` | `c571_hybrid_x25519_mlkem.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C571: Post-Quantum Hybrid KEM (X25519 + ML-KEM-768 via HKDF-SHA256). |
| `C572` | `c572_hybrid_ed25519_mldsa.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C572: Post-Quantum Hybrid Signature (Ed25519 + ML-DSA-65). |
| `C573` | `c573_ecdsa_related_nonce_offset.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C573: ECDSA P-256 Related-Nonce Key Recovery (k2 = k1 + delta) |
| `C574` | `c574_ecdsa_small_k_bruteforce.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C574: ECDSA P-256 16-Bit Nonce (k < 65536) Single-Signature Key Recovery |
| `C575` | `c575_bsgs_dlog_32bit.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C575: Baby-Step Giant-Step (BSGS) O(sqrt(q)) Discrete-Log Attack |
| `C576` | `c576_ecdsa_cross_user_nonce_reuse.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C576: ECDSA Cross-User Nonce Reuse Attack |
| `C577` | `c577_elgamal_small_order_gen.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C577: ElGamal Small-Order Generator (q = 257) Key Recovery |
| `C578` | `c578_dsa_nonce_reuse_recovery.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C578: Classic DSA (Z_p*) Nonce-Reuse Private Key Recovery |
| `C579` | `c579_ecdsa_partial_nonce_search.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C579: ECDSA Single-Signature Partial-Nonce Suffix Search |
| `C580` | `c580_schnorr_nonce_reuse_recovery.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C580: Schnorr Signature Nonce-Reuse Private Key Recovery |
| `C581` | `c581_ecdsa_sighash_single_bug.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C581: Bitcoin SIGHASH_SINGLE Constant-Hash (0x01...00) Replay Forgery |
| `C582` | `c582_ecdsa_pubkey_recovery_ambiguity.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C582: ECDSA Public-Key Recovery Ambiguity (Missing Recovery ID `v`) |
| `C583` | `c583_dh_composite_modulus_crt.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C583: Diffie-Hellman Composite-Modulus CRT Discrete Log Reduction |
| `C584` | `c584_ecdsa_cross_domain_k_reuse.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C584: ECDSA Cross-Domain Deterministic-Nonce Reuse Key Recovery |
| `C585` | `c585_ed25519ph_domain_confusion.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C585: Ed25519 vs. Ed25519ph Domain-Separation Confusion |
| `C586` | `c586_ed25519_cofactor_malleability.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C586: Ed25519 Cofactor (h = 8) Torsion-Component Signature Malleability |
| `C587` | `c587_psychic_signatures_cve_2022_21449.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C587: Psychic Signatures (CVE-2022-21449) — ECDSA (r=0, s=0) Bypass |
| `C588` | `c588_batch_verify_rogue_cancellation.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C588: Schnorr / EdDSA Batch-Verification Rogue Cancellation (Missing Random Weights) |
| `C589` | `c589_bleichenbacher_fft_ecdsa.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C589: Bleichenbacher-Style Fourier / Bias Attack on ECDSA Nonces. |
| `C590` | `c590_secp256k1_glv_endomorphism_fault.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C590: secp256k1 GLV endomorphism parameter verification. |
| `C591` | `c591_pqc_sidh_castryck_decru_torsion_hint_leak.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C591: SIDH Auxiliary Torsion-Point Hint Leakage (Castryck-Decru Model) |
| `C592` | `c592_pollard_rho_dp_parallel_60bit.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C592: Pollard Rho Dp Parallel 60Bit (NECC01) |
| `C593` | `c593_kangaroo_interval_dlp.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C593: Kangaroo Interval Dlp (NECC02) |
| `C594` | `c594_bsgs_rho_crossover_48bit.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C594: Bsgs Rho Crossover 48Bit (NECC03) |
| `C595` | `c595_pohlig_hellman_200bit_smooth.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C595: Pohlig Hellman 200Bit Smooth (NECC04) |
| `C596` | `c596_ecdsa_hnp_4bit_leakage_sweep.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C596: Ecdsa Hnp 4Bit Leakage Sweep (NECC05) |
| `C597` | `c597_ecdsa_bitlength_sidechannel_bayes_lll.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C597: Ecdsa Bitlength Sidechannel Bayes Lll (NECC06) |
| `C598` | `c598_ecdsa_gamma_biased_nonce_fourier.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C598: Ecdsa Gamma Biased Nonce Fourier (NECC07) |
| `C599` | `c599_ecdsa_cross_curve_k_reuse.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C599: Ecdsa Cross Curve K Reuse (NECC08) |
| `C600` | `c600_ecdsa_hash_truncation_mismatch.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C600: Ecdsa Hash Truncation Mismatch (NECC09) |
| `C601` | `c601_ecdsa_pubkey_recovery_parity_cache.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C601: Ecdsa Pubkey Recovery Parity Cache (NECC10) |
| `C602` | `c602_ecdsa_rfc6979_fault_lattice.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C602: Ecdsa Rfc6979 Fault Lattice (NECC11) |
| `C603` | `c603_schnorr_ros_concurrent.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C603: Schnorr Ros Concurrent (NECC12) |
| `C604` | `c604_musig2_partial_nonce_cancel.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C604: Musig2 Partial Nonce Cancel (NECC13) |
| `C605` | `c605_ed25519_small_order_table_bypass.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C605: Ed25519 Small Order Table Bypass (NECC14) |
| `C606` | `c606_ed25519_zip215_split_decision.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C606: Ed25519 Zip215 Split Decision (NECC15) |
| `C607` | `c607_x25519_zero_shared_twist.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C607: X25519 Zero Shared Twist (NECC16) |
| `C608` | `c608_x448_low_order_cofactor4.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C608: X448 Low Order Cofactor4 (NECC17) |
| `C609` | `c609_invalid_curve_param_recovery.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C609: Invalid-Curve ECDH Parameter Recovery Attack |
| `C610` | `c610_twist_crt_multi_order.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C610: Twist Crt Multi Order (NECC19) |
| `C611` | `c611_dpa_scalar_mul_leakage_model.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C611: Dpa Scalar Mul Leakage Model (NECC20) |
| `C612` | `c612_secp256k1_glv_fault.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C612: Secp256K1 Glv Fault (NECC21) |
| `C613` | `c613_bn254_subgroup_check_small_order.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C613: Bn254 Subgroup Check Small Order (NECC22) |
| `C614` | `c614_bls_rogue_key_no_pop.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C614: Bls Rogue Key No Pop (NECC23) |
| `C615` | `c615_pairing_miller_loop_fault.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C615: Pairing Miller Loop Fault (NECC24) |
| `C616` | `c616_ecdsa_batch_verify_weight_cancellation.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C616: Ecdsa Batch Verify Weight Cancellation (NECC25) |
| `C617` | `c617_ecdsa_der_leniency_accept.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C617: Ecdsa Der Leniency Accept (NECC26) |
| `C618` | `c618_x25519_clamp_omission_key_recovery.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C618: X25519 Clamp Omission Key Recovery (NECC27) |
| `C619` | `c619_curve25519_torsion_component_leak.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C619: Curve25519 Torsion Component Leak (NECC28) |
| `C620` | `c620_ecdh_static_key_reuse_cross_protocol.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C620: Ecdh Static Key Reuse Cross Protocol (NECC29) |
| `C621` | `c621_ecdsa_zero_r_omission.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C621: Ecdsa Zero R Omission (NECC30) |
| `C622` | `c622_ecdsa_low_s_malleability_chain.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C622: Ecdsa Low S Malleability Chain (NECC31) |
| `C623` | `c623_dlog_interval_leakage_hnp_binary.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C623: Dlog Interval Leakage Hnp Binary (NECC32) |
| `C624` | `c624_pairing_bls12_381_subgroup_check_missing.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C624: Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery |
| `C625` | `c625_sqisign_quaternion_norm_guard.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C625: SQIsign Quaternion Norm-Equation & Backtracking Guard |
| `C626` | `c626_eip4844_kzg_blob_versioned_hash_guard.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C626: EIP-4844 KZG Blob Versioned-Hash Binding Guard |
| `C627` | `c627_bls12381_sync_committee_subgroup_guard.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C627: BLS12-381 Sync-Committee Aggregate Pubkey Subgroup & Infinity Guard |
| `C628` | `c628_verkle_ipa_update_binding_guard.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C628: Verkle-Tree IPA Commitment-Update Binding Guard |
| `C629` | `c629_eip4844_blob_kzg_versioned_hash.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C629: EIP-4844 Blob KZG Versioned Hash Binding Attack |
| `C630` | `c630_kzg_toxic_waste_forgery.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C630: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (tau) Forgery |
| `C631` | `c631_bls_rogue_key_pop_missing.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C631: BLS Aggregate / Multi-Signature Rogue-Key Attack |
| `C632` | `c632_kzg_missing_trusted_setup_tau_leak.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C632: KZG Polynomial Commitment Toxic-Waste Tau Trapdoor Forgery |
| `C633` | `c633_verkle_tree_ipa_missing_domain_sep.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C633: Verkle Tree / IPA Inner-Product Argument Missing Domain Separation |
| `C634` | `c634_sqisign_isogeny_backtracking_leak.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C634: SQIsign Isogeny Signature Backtracking-Step Leakage |
| `C635` | `c635_threshold_bls_dkg_missing_complaint_phase.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C635: Threshold BLS DKG Missing Complaint / Qualification Phase |
| `C636` | `c636_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py` | `ecc_dlog` | `model` | `self-built` | `self_check` | C636: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (`tau`) Forgery |
| `C637` | `c637_bls12_381_naive_rogue_key_attack.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C637: BLS12-381 Naive Rogue-Key Aggregation vs Hash-Coefficient Weighting |
| `C638` | `c638_brainpool_a_minus3_jacobian_mismatch_attack.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C638: Brainpool a != -3 Jacobian Doubling Formula Mismatch Attack |
| `C639` | `c639_bls_rogue_key_aggregate_forgery.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C639: BLS Aggregate Signature Rogue-Key Forgery vs. Proof-of-Possession (PoP) |
| `C640` | `c640_kzg_trusted_setup_tau_leak.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C640: KZG Trusted-Setup Leaked Toxic-Waste (tau) Opening Forgery vs MPC Ceremony Control. |
| `C641` | `c641_kzg_degree_bound_forge_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C641: KZG polynomial commitment degree-bound forge attack over BLS12-381. |
| `C642` | `c642_bls12_381_dst_collision_attack.py` | `ecc_dlog` | `attack` | `library` | `self_check` | C642: BLS12-381 domain separation tag (DST) collision attack. |
| `C643` | `c643_sidh_castryck_decru_full.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C643: SIDH / SIKE Castryck-Decru Full Key Recovery (NPAIR01) |
| `C644` | `c644_sidh_aux_point_validation.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C644: SIDH Auxiliary Torsion-Point Validation Bypass (GPST Attack) |
| `C645` | `c645_csidh_class_group_action_recovery.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C645: CSIDH Class-Group Action Timing / Dummy-Free Key Recovery |
| `C646` | `c646_mov_degree6_pairing_dlog.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C646: MOV / Frey-Ruck Embedding-Degree-6 Pairing DLog Reduction |
| `C647` | `c647_frey_ruck_trace_zero.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C647: Frey-Ruck Trace-Zero / k=1 Tate Pairing ECDLP Reduction |
| `C648` | `c648_smart_anomalous_padic.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C648: Smart's p-Adic Anomalous Curve Attack (#E(F_p) == p) |
| `C649` | `c649_ghs_weil_descent_genus4.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C649: GHS Weil Descent Attack on Genus-4 Extension Field E(F_{2^{4m}}) |
| `C650` | `c650_index_calculus_gf2n_40.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C650: Index Calculus in Small-Factor-Base Multiplicative Group |
| `C651` | `c651_bls12_pairing_subgroup_confusion.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C651: BLS12-381 Pairing Subgroup Confusion Attack |
| `C652` | `c652_kzg_toxic_waste_tau_recovery.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C652: KZG Toxic-Waste Tau Recovery & Arbitrary Opening Forgery |
| `C653` | `c653_kzg_degree_bound_forgery.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C653: KZG Degree-Bound Forgery (Missing Shift Pairing Check) |
| `C654` | `c654_pairing_final_exponentiation_skip.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C654: Pairing Final Exponentiation Skip Attack |
| `C655` | `c655_genus2_hyperelliptic_index_calculus.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C655: Genus-2 Hyperelliptic Curve Jacobian Index Calculus |
| `C656` | `c656_class_group_dlog_imaginary_quadratic.py` | `ecc_dlog` | `attack` | `self-built` | `self_check` | C656: Imaginary Quadratic Class-Group Cl(Delta) DLog Recovery |
| `C657` | `c657_fhe_bgv_noise_flooding_overflow_wrap.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C657: FHE BGV/BFV Noise-Flooding Overflow / Wrap-Around Key Recovery |
| `C658` | `c658_falcon_ffsampling_floating_point_drift.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C658: Falcon ffSampling Floating-Point Drift Key-Recovery Bias |
| `C659` | `c659_pqc_qrom_fiat_shamir_rewinding_trapdoor.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C659: PQC QROM Fiat-Shamir Rewinding / Missing-Binding Forgery |
| `C660` | `c660_pqc_mceliece_gjs_reaction_decoding_failure.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C660: Classic McEliece / QC-MDPC GJS Reaction Decoding-Failure Attack |
| `C661` | `c661_pqc_hybrid_tls_downgrade_binder.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C661: PQC Hybrid TLS 1.3 Downgrade Binder Attack |
| `C662` | `c662_fhe_bgv_modulus_switching_noise_scale.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C662: FHE BGV Modulus-Switching Noise-Scale Congruence Attack |
| `C663` | `c663_hybrid_pqc_tls_downgrade.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C663: Hybrid PQC TLS Combiner Domain-Separation Downgrade |
| `C664` | `c664_fhe_noise_flooding.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C664: FHE Insufficient Noise-Flooding Key Recovery |
| `C665` | `c665_hqc_decryption_failure_oracle.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C665: HQC Decryption-Failure Oracle Reaction Attack |
| `C666` | `c666_mlkem_eta_noise_reuse.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C666: ML-KEM Ephemeral Eta-Noise / Randomness Reuse Attack |
| `C667` | `c667_bike_qc_mdpc_decoding_failure.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C667: BIKE QC-MDPC Decoding-Failure Reaction Attack |
| `C668` | `c668_ntru_prime_round_trip_check.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C668: NTRU Prime Missing FO Re-Encryption Round-Trip Check |
| `C669` | `c669_ckks_rescaling_precision_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C669: CKKS Rescaling / Approximate-FHE Decryption Key-Recovery Leak |
| `C670` | `c670_tfhe_pbs_lut_overflow.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C670: TFHE Programmable Bootstrapping (PBS) LUT Negacyclic Overflow |
| `C671` | `c671_mayo_oil_subspace_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C671: MAYO Oil-Subspace Rank / Whipping-Parameter Guard |
| `C672` | `c672_hawk_gram_norm_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C672: HAWK Lattice Signature Gram-Norm Bound Guard |
| `C673` | `c673_fndsa_falcon_ntru_norm_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C673: FN-DSA (Falcon) NTRU Signature l2-Norm Guard |
| `C674` | `c674_ssh_pq_hybrid_sntrup761_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C674: SSH PQ-Hybrid sntrup761x25519-sha512 All-Zero & Downgrade Guard |
| `C675` | `c675_surface_code_syndrome_threshold_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C675: Quantum Surface-Code Syndrome-Decoding Threshold Guard |
| `C676` | `c676_pqc_hybrid_tls_keyshare_order_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C676: PQC Hybrid TLS 1.3 KeyShare Concatenation Order Guard |
| `C677` | `c677_mlkem_ek_modulus_check_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C677: ML-KEM (FIPS 203) Encapsulation-Key Modulus Check Guard |
| `C678` | `c678_mldsa_hedged_randomness_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C678: ML-DSA (FIPS 204) Hedged-Randomness Guard |
| `C679` | `c679_slhdsa_ht_root_binding_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C679: SLH-DSA (FIPS 205) Hypertree PK.root Binding Guard |
| `C680` | `c680_frodokem_matrix_a_domain_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C680: FrodoKEM Matrix A Row-Index Domain-Separation Guard |
| `C681` | `c681_dilithium_sampleinball_bias.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C681: Dilithium / ML-DSA SampleInBall Modulo-Bias Guard |
| `C682` | `c682_shor_and_resources.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C682: Shor's Period-Finding Semiprime Factorization |
| `C683` | `c683_cayley_tensor_qubit.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C683: Cayley-Tensor Quantum LDPC Stabilizer Commutation Guard |
| `C684` | `c684_mlkem_fo_implicit_rejection.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C684: ML-KEM Fujisaki-Okamoto Implicit Rejection vs Explicit Error Oracle |
| `C685` | `c685_rlwe_decryption_failure_reaction.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C685: RLWE Decryption-Failure Reaction Key Recovery |
| `C686` | `c686_sphincs_fors_fts_degradation.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C686: SPHINCS+ FORS Few-Time Signature (FTS) Reuse Degradation |
| `C687` | `c687_ntru_odlyzko_mitm_sparse.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C687: NTRU Odlyzko Meet-in-the-Middle Sparse Ternary Key Recovery |
| `C688` | `c688_ckks_li_micciancio_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C688: CKKS Li-Micciancio IND-CPA-D Key Recovery |
| `C689` | `c689_uov_oil_subspace_linearization.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C689: UOV Oil-Subspace Linearization (Kipnis-Shamir) |
| `C690` | `c690_falcon_gaussian_skew_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C690: Falcon Discrete-Gaussian Skew Key Recovery |
| `C691` | `c691_mlkem_fips203_modulus_check.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C691: ML-KEM FIPS 203 Encapsulation Key Modulus Check Bypass |
| `C692` | `c692_mldsa_norm_check_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C692: ML-DSA (Dilithium) Infinity-Norm Check Omission Forgery |
| `C693` | `c693_lwe_cpa_bitflip_vs_fo_cca.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C693: LWE CPA Bit-Flip Malleability vs Fujisaki-Okamoto CCA2 |
| `C694` | `c694_mlkem_cbd_noise_bias.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C694: ML-KEM CBD Noise-Bias Key Recovery |
| `C695` | `c695_ring_lwe_cyclic_eval_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C695: Ring-LWE Cyclic X^N - 1 Evaluation-at-1 Leak |
| `C696` | `c696_mldsa_missing_ctilde_check.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C696: ML-DSA Missing c_tilde == H(mu \|\| w_1) Check Forgery |
| `C697` | `c697_ntru_noninvertible_f_ntt.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C697: NTRU Non-Invertible f in NTT Slot Key-Leakage Guard |
| `C698` | `c698_kyber_fo_implicit_rejection_oracle.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C698: Kyber / ML-KEM FO Implicit-Rejection Oracle |
| `C699` | `c699_ckks_fhe_li_micciancio_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C699: CKKS FHE Li-Micciancio Key Recovery |
| `C700` | `c700_falcon_ggh_parallelepiped_signature_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C700: GGH / NTRUSign Parallelepiped Signature Key-Leakage (Nguyen-Regev) |
| `C701` | `c701_bike_qc_mdpc_decoding_failure_gjs_oracle.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C701: BIKE QC-MDPC Decoding-Failure GJS Oracle Attack |
| `C702` | `c702_uov_multivariate_oil_subspace_linear_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C702: UOV Multivariate Oil-Subspace Linearization Leak |
| `C703` | `c703_quantum_grover_amplitude_amplification_sqrt_search.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C703: Quantum Grover Amplitude Amplification O(sqrt(N)) Search |
| `C704` | `c704_cosmos_ibc_light_client_untrusted_header.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C704: Cosmos IBC Light Client Untrusted Header Forgery |
| `C705` | `c705_dilithium_mldsa_hint_weight_overflow.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C705: Dilithium / ML-DSA Hint-Weight Overflow Guard |
| `C706` | `c706_sphincs_slh_dsa_fors_few_time_reuse.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C706: SPHINCS+ / SLH-DSA FORS Few-Time Reuse Degradation |
| `C707` | `c707_hqc_decryption_failure_amplification.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C707: HQC Decryption-Failure Amplification Reaction Attack |
| `C708` | `c708_fhe_tfhe_bootstrapping_lut_noise.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C708: FHE TFHE Bootstrapping LUT Noise-Drift Overflow |
| `C709` | `c709_quantum_shor_period_finding_modular_order.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C709: Quantum Shor Period-Finding Modular Order Factorization |
| `C710` | `c710_pqc_uov_kipnis_shamir_oil_subspace.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C710: PQC UOV Kipnis-Shamir Oil-Subspace Recovery |
| `C711` | `c711_pqc_ntru_overstretched_subfield_norm_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C711: PQC NTRU Overstretched-Modulus Subfield Norm Leak |
| `C712` | `c712_pqc_rlwe_non_spherical_error_bias_distinguisher.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C712: PQC Ring-LWE Non-Spherical Error-Bias Distinguisher |
| `C713` | `c713_fhe_ckks_ind_cpad_approximate_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C713: FHE CKKS IND-CPA-D Approximate Key Recovery |
| `C714` | `c714_hybrid_kem_combiner_confusion_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C714: Hybrid KEM Combiner Confusion Attack |
| `C715` | `c715_ml_dsa_context_stripping_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C715: ML-DSA (FIPS 204) Context-String Stripping Attack |
| `C716` | `c716_ckks_approx_decryption_key_recovery_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C716: CKKS Approximate-Decryption Key Recovery |
| `C717` | `c717_bfv_noise_budget_overflow_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C717: BFV Noise-Budget Overflow Attack |
| `C718` | `c718_mlkem_fo_reencryption_skip_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C718: ML-KEM FO Re-Encryption Skip Attack |
| `C719` | `c719_mldsa_z_norm_bound_omission_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C719: ML-DSA z-Norm Bound Omission Attack |
| `C720` | `c720_kyber_ek_coeff_overflow_ntt.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C720: Kyber / ML-KEM ek Coefficient Overflow in NTT |
| `C721` | `c721_frodokem_seeda_reuse_precomp_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C721: FrodoKEM seed_A Reuse Precomputation Attack |
| `C722` | `c722_ntru_ternary_dec_failure_oracle_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C722: NTRU Ternary Decryption-Failure Oracle Attack |
| `C723` | `c723_mlkem_fo_implicit_rejection.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C723: ML-KEM FO Implicit Rejection vs Explicit Error Oracle |
| `C724` | `c724_frodokem_decryption_failure_oracle.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C724: FrodoKEM Decryption-Failure Oracle Reaction Attack |
| `C725` | `c725_lwe_primal_usvp_bkz_n80.py` | `pqc_lattice` | `attack` | `library` | `self_check` | C725: LWE Primal uSVP Attack via Kannan Embedding & LLL/BKZ |
| `C726` | `c726_lwe_dual_attack_advantage.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C726: LWE Dual-Lattice Distinguisher Advantage |
| `C727` | `c727_lwe_bkw_modulus_switching.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C727: LWE BKW + Modulus-Switching Dimension Reduction |
| `C728` | `c728_lwe_arora_ge_small_noise.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C728: LWE Arora-Ge Small-Noise Algebraic Linearization |
| `C729` | `c729_rlwe_subfield_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C729: Ring-LWE Subfield / Overstretched-Modulus Attack |
| `C730` | `c730_kyber_decapsulation_failure_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C730: Kyber / ML-KEM Decapsulation-Failure Key Recovery |
| `C731` | `c731_kyberslash_division_timing.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C731: KyberSlash Non-Constant-Time Division Timing Side-Channel |
| `C732` | `c732_kyber_compression_rounding_chosen_ct.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C732: Kyber Compression Rounding Chosen-Ciphertext Oracle |
| `C733` | `c733_kyber_ntt_coefficient_overflow.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C733: Kyber NTT Coefficient Overflow Guard |
| `C734` | `c734_dilithium_hint_bias_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C734: Dilithium Hint-Bias Key Recovery |
| `C735` | `c735_dilithium_z_norm_omission_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C735: Dilithium z-Norm Omission Forgery |
| `C736` | `c736_dilithium_hedged_vs_deterministic_nonce.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C736: Dilithium Hedged vs Deterministic Nonce Fault Correlation |
| `C737` | `c737_falcon_gpv_float_drift_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C737: Falcon GPV Floating-Point Drift Key Recovery |
| `C738` | `c738_falcon_ggh_parallelepiped_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C738: Falcon / GGH Parallelepiped Signature Leak |
| `C739` | `c739_sphincs_fors_few_time_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C739: SPHINCS+ FORS Few-Time Signature Forgery |
| `C740` | `c740_xmss_hypertree_leaf_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C740: XMSS / WOTS+ Stateful Leaf-Index Reuse Forgery |
| `C741` | `c741_lms_hss_index_exhaustion.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C741: LMS / HSS Leaf-Index Exhaustion & Wrap-Around Reuse |
| `C742` | `c742_mceliece_stern_isd_complexity.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C742: Classic McEliece Stern Information-Set Decoding (ISD) |
| `C743` | `c743_mceliece_gjs_reaction_key_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C743: McEliece GJS Reaction Key-Recovery Attack |
| `C744` | `c744_hqc_decryption_failure_oracle.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C744: HQC Decryption-Failure Oracle Reaction Attack |
| `C745` | `c745_bike_mdpc_decoder_iteration_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C745: BIKE MDPC Decoder Iteration-Count Timing Leak |
| `C746` | `c746_frodokem_seeda_reuse_precomp.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C746: FrodoKEM seed_A Reuse Precomputation Attack |
| `C747` | `c747_ntru_ternary_dec_failure_oracle.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C747: NTRU Ternary Decryption-Failure Oracle Attack |
| `C748` | `c748_mayo_oil_subspace_linearisation.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C748: MAYO Oil-Subspace Linearisation Attack |
| `C749` | `c749_uov_oil_subspace_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C749: UOV Oil-Subspace Recovery (Kipnis-Shamir) |
| `C750` | `c750_sqisign_quaternion_norm_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C750: SQIsign Quaternion Norm & Backtracking Recovery |
| `C751` | `c751_lattice_sieving_cost_model.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C751: Lattice Sieving (BDGL) Cost Model & BKZ Blocksize Gate |
| `C752` | `c752_mlkem_fo_reencryption_skip.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C752: ML-KEM FO Re-Encryption Skip Attack |
| `C753` | `c753_mldsa_ctilde_omission_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C753: ML-DSA c_tilde == H(mu \|\| w_1) Omission Forgery |
| `C754` | `c754_pqc_hybrid_combiner_downgrade.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C754: PQC Hybrid Combiner Downgrade Attack |
| `C755` | `c755_lwe_dual_distinguisher_bkz.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C755: LWE Dual-Lattice Distinguisher (BKZ) |
| `C756` | `c756_ntru_hybrid_mitm_lattice.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C756: NTRU Hybrid MITM + Lattice Reduction Attack |
| `C757` | `c757_falcon_ntru_gram_schmidt_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C757: Falcon NTRU Gram-Schmidt Norm / Float-Drift Leak |
| `C758` | `c758_ring_lwe_error_distribution_skew.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C758: Ring-LWE Error-Distribution Skew Distinguisher |
| `C759` | `c759_mlwe_module_rank_reduction.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C759: Module-LWE (MLWE) Module-Rank Reduction Attack |
| `C760` | `c760_cross_syndrome_salt_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C760: Code-Based Cross-Syndrome Salt-Omission Equality Leak |
| `C761` | `c761_classic_mceliece_syndrome_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C761: Classic McEliece Syndrome Weight & Canonical Ciphertext Guard |
| `C762` | `c762_classic_mceliece_goppa_support_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C762: Classic McEliece Goppa Support Leak via Reaction Oracle |
| `C763` | `c763_mceliece_prange_isd.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C763: Classic McEliece Prange Information-Set Decoding (ISD) |
| `C764` | `c764_mceliece_goppa_support_leak.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C764: McEliece Goppa Support Leak via Reaction Oracle |
| `C765` | `c765_rainbow_oil_subspace_reduced.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C765: Rainbow Reduced Oil-Subspace (Beullens) Attack |
| `C766` | `c766_minrank_multivariate_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C766: MinRank Multivariate Key-Recovery Attack |
| `C767` | `c767_hfe_hfev_groebner_solve.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C767: HFE / HFEv- Grobner-Basis Low-Degree D Attack |
| `C768` | `c768_gepp_linearisation_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C768: GEPP / Multivariate Overdefined Linearisation Attack |
| `C769` | `c769_qc_mdpc_syndrome_decoding.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C769: QC-MDPC Syndrome-Decoding Low-Weight Error Recovery |
| `C770` | `c770_isd_prange_complexity_curve.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C770: ISD Prange Complexity-Curve Attack |
| `C771` | `c771_multivariate_rank_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C771: Multivariate MinRank Key-Recovery Attack |
| `C772` | `c772_lms_hss_index_exhaustion_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C772: LMS / HSS Leaf-Index Exhaustion Guard |
| `C773` | `c773_xmss_mt_hypertree_state_guard.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C773: XMSS^MT Hypertree Stateful Leaf-Index Guard |
| `C774` | `c774_lamport_ots_reuse.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C774: Lamport One-Time Signature (OTS) Keypair Reuse |
| `C775` | `c775_wots_checksum_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C775: WOTS+ Checksum Omission Forward-Hash Forgery |
| `C776` | `c776_merkle_ots_missing_adrs.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C776: Merkle OTS Missing ADRS Domain-Separation Attack |
| `C777` | `c777_xmss_stateful_ots_index_rollback_vm.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C777: XMSS Stateful OTS Index Rollback (VM Snapshot) Attack |
| `C778` | `c778_lms_xmss_state_reuse_attack.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C778: LMS / XMSS State Reuse Attack |
| `C779` | `c779_xmss_stateful_index_reuse.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C779: XMSS Stateful Index Reuse Attack |
| `C780` | `c780_lamport_ots_complement_extraction.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C780: Lamport OTS Complement Extraction Attack |
| `C781` | `c781_xmss_stateful_index_reuse.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C781: XMSS Stateful Index Reuse Attack |
| `C782` | `c782_wots_checksum_omission_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C782: WOTS+ Checksum Omission Forward-Hash Forgery |
| `C783` | `c783_lamport_ots_key_reuse_recovery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C783: Lamport OTS Key-Reuse Recovery |
| `C784` | `c784_merkle_tree_odd_leaf_duplication.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C784: Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459) |
| `C785` | `c785_merkle_unpinned_root_forgery.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C785: Merkle Unpinned-Root Inclusion Forgery |
| `C786` | `c786_sphincs_ht_root_binding.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C786: SPHINCS+ Hypertree PK.root Binding Guard |
| `C787` | `c787_xmss_state_rollback_vm.py` | `pqc_lattice` | `attack` | `self-built` | `self_check` | C787: XMSS State Rollback (VM Snapshot) Attack |
| `C788` | `c788_zk_snark_underconstrained_iszero_gadget.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C788: ZK-SNARK Underconstrained IsZero R1CS Gadget |
| `C789` | `c789_zk_stark_fri_low_degree_grinding_weak_pow.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C789: ZK-STARK FRI Low-Degree Grinding with Weak PoW |
| `C790` | `c790_groth16_malleability_r_s_rescaling.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C790: Groth16 Proof Malleability (r*A, r^{-1}*B, C) Rescaling |
| `C791` | `c791_zk_lasso_jolt_table_decomposition_check.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C791: ZK Lasso / Jolt Table Decomposition Range-Check Omission |
| `C792` | `c792_zk_plonk_permutation_grand_product_check.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C792: ZK PLONK Permutation Grand-Product Z(1) == 1 Boundary Omission |
| `C793` | `c793_plonk_lookup_boundary.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C793: Plookup / PLONK Lookup Grand-Product Z(1) == 1 Boundary Omission |
| `C794` | `c794_zk_fiat_shamir_transcript_omission.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C794: ZK Fiat-Shamir Transcript Omission (Frozen Heart) |
| `C795` | `c795_nova_ivc_folding_soundness.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C795: Nova IVC Folding Soundness (Cross-Term T Binding) |
| `C796` | `c796_plonk_permutation_boundary.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C796: PLONK Permutation Z(1) == 1 Boundary Omission |
| `C797` | `c797_stark_fri_grinding.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C797: STARK FRI Weak PoW Grinding Attack |
| `C798` | `c798_circom_div_zero_constraint.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C798: Circom Division-by-Zero Underconstrained R1CS Gadget |
| `C799` | `c799_zkvm_memory_alignment.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C799: zkVM Unaligned Memory-Access Constraint Omission |
| `C800` | `c800_groth16_malleability.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C800: Groth16 Proof Malleability (r*A, r^{-1}*B, C) Rescaling |
| `C801` | `c801_zk_range_alias_wraparound.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C801: ZK Range-Check Alias Wrap-Around (bits >= p) |
| `C802` | `c802_logup_pole_soundness_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C802: LogUp Lookup-Argument Pole Soundness Guard |
| `C803` | `c803_binius_binary_tower_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C803: Binius Binary-Tower Subfield Embedding Guard |
| `C804` | `c804_hypernova_folding_degree_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C804: HyperNova CCS Folding Sumcheck Degree Guard |
| `C805` | `c805_riscv_zkvm_ecall_witness_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C805: RISC-V zkVM ECALL Host-Witness Constraint Guard |
| `C806` | `c806_jolt_lasso_subtable_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C806: Jolt / Lasso Subtable Chunk Range-Check Guard |
| `C807` | `c807_spartan_sumcheck_degree_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C807: Spartan Sumcheck Round-Polynomial Degree Guard |
| `C808` | `c808_ultrahonk_permutation_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C808: UltraHonk Permutation Grand-Product Z(1) == 1 Guard |
| `C809` | `c809_protogalaxy_vanishing_poly_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C809: ProtoGalaxy Folding Vanishing-Polynomial Transcript Guard |
| `C810` | `c810_plonky3_batch_fri_domain_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C810: Plonky3 Batch-FRI Domain-Size Alignment Guard |
| `C811` | `c811_shplonk_multipoint_opening_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C811: SHPLONK Multipoint Opening Z_T(z) != 0 Guard |
| `C812` | `c812_halo2_custom_gate_degree_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C812: Halo2 Custom-Gate Degree-Bound Guard |
| `C813` | `c813_zkvm_groth16_wrapper_input_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C813: zkVM Groth16 Wrapper Public-Input Range-Check Guard |
| `C814` | `c814_fri_pcs_merkle_cap_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C814: FRI PCS Merkle-Cap Length Guard |
| `C815` | `c815_plonk_public_inputs_order_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C815: PLONK Public-Inputs Ordering & Length Guard |
| `C816` | `c816_zkvm_memory_timestamp_forge.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C816: zkVM Memory-Consistency Timestamp Ordering Forgery |
| `C817` | `c817_r1cs_booleanity_omission.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C817: R1CS Booleanity b * (b - 1) == 0 Omission |
| `C818` | `c818_circom_unassigned_output_signal.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C818: Circom Unassigned / Unconstrained Output Signal (<-- vs <==) |
| `C819` | `c819_halo2_advice_unconstrained_cell.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C819: Halo2 Advice-Cell Selector-Gate Omission |
| `C820` | `c820_stark_deep_ali_z_in_domain.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C820: STARK DEEP-ALI Out-of-Domain Point `z in H` Forgery |
| `C821` | `c821_recursive_snark_pasta_field_wrap.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C821: Recursive SNARK Pasta (Pallas/Vesta) Field-Wrap Guard |
| `C822` | `c822_plonk_custom_gate_selector_overlap.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C822: PLONK Custom-Gate Selector Overlap Guard |
| `C823` | `c823_fri_low_degree_query_floor.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C823: FRI Low-Degree Query-Count Floor Guard |
| `C824` | `c824_plookup_duplicate_table_entry.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C824: Plookup Duplicate Table-Entry / Z(1) == 1 Boundary Guard |
| `C825` | `c825_zksnark_underconstrained_wrap.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C825: ZK-SNARK Underconstrained Field Wrap-Around (bits >= P) |
| `C826` | `c826_gg18_mta_range_proof_extraction.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C826: GG18 Threshold ECDSA MtA Missing Range-Proof Extraction |
| `C827` | `c827_poseidon_mimc_interpolation.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C827: Poseidon / MiMC Low-Round Algebraic Interpolation Attack |
| `C828` | `c828_bulletproofs_zero_challenge.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C828: Bulletproofs Zero Fiat-Shamir Challenge Forgery |
| `C829` | `c829_stark_fri_query_soundness.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C829: STARK FRI Query-Count Soundness Floor |
| `C830` | `c830_zk_pool_unvalidated_root.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C830: ZK Shielded-Pool Unvalidated Merkle Root Forgery |
| `C831` | `c831_range_proof_missing_lower_bound.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C831: ZK Range-Proof Missing Lower-Bound Wrap-Around |
| `C832` | `c832_groth16_public_input_aliasing.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C832: Groth16 Public-Input Field Aliasing (x >= P) |
| `C833` | `c833_zk_public_nullifier_linkability.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C833: ZK Public Nullifier Linkability Attack |
| `C834` | `c834_plonk_fiat_shamir_missing_public_inputs.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C834: PLONK Fiat-Shamir Missing Public Inputs |
| `C835` | `c835_bulletproofs_unconstrained_bit_decomposition.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C835: Bulletproofs Unconstrained Bit Decomposition |
| `C836` | `c836_ring_signature_missing_key_image_double_spend.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C836: Ring Signature Missing Key-Image Double-Spend Attack |
| `C837` | `c837_monero_bulletproof_plus_transcript_sep.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C837: Monero Bulletproof+ Transcript Domain-Separation Omission |
| `C838` | `c838_halo2_ipa_missing_blind_zero_knowledge.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C838: Halo2 IPA Missing Blinding Factor Zero-Knowledge Leak |
| `C839` | `c839_nova_folding_missing_cross_term_commit.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C839: Nova Folding Missing Cross-Term T Commitment |
| `C840` | `c840_plonk_permutation_copy_constraint_missing.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C840: PLONK Permutation Copy-Constraint Z(1) == 1 Omission |
| `C841` | `c841_zk_r1cs_underconstrained_num2bits_alias.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C841: ZK R1CS Underconstrained Num2Bits Field Alias |
| `C842` | `c842_zk_stark_air_missing_boundary_constraint.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C842: ZK STARK AIR Missing Boundary Constraint |
| `C843` | `c843_zk_logup_multiplicity_overflow_soundness.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C843: ZK LogUp Multiplicity Overflow Soundness |
| `C844` | `c844_zk_hypernova_folding_missing_slack_error_term.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C844: HyperNova Folding Missing Slack/Cross-Term Commitment |
| `C845` | `c845_plonk_copy_constraint_wiring_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C845: PLONK Copy-Constraint Wiring Z(1) == 1 Guard |
| `C846` | `c846_groth16_ic_length_match_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C846: Groth16 IC Length-Match Guard |
| `C847` | `c847_halo2_lookup_table_range_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C847: Halo2 Lookup-Table Range-Check Guard |
| `C848` | `c848_nova_ivc_step_counter_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C848: Nova IVC Step-Counter Monotonicity Guard |
| `C849` | `c849_stark_air_transition_degree_guard.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C849: STARK AIR Transition Polynomial Degree-Bound Bypass |
| `C850` | `c850_hypernova_crossterm_omission_attack.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C850: HyperNova Cross-Term T Omission Attack |
| `C851` | `c851_groth16_alpha_beta_rerandomize_attack.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C851: Groth16 Alpha-Beta Rerandomization Malleability |
| `C852` | `c852_plonk_fiat_shamir_last_challenge.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C852: PLONK Fiat-Shamir Last-Challenge Omission (Frozen Heart) |
| `C853` | `c853_groth16_proof_malleability.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C853: Groth16 Proof Malleability (r*A, r^{-1}*B, C) |
| `C854` | `c854_lookup_plookup_missing_table_commitment.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C854: Plookup Missing Table Commitment in Fiat-Shamir |
| `C855` | `c855_zk_fri_low_degree_proximity_gap_forgery.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C855: ZK FRI Low-Degree Proximity-Gap Query-Count Forgery |
| `C856` | `c856_gg20_paillier_range_proof.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C856: GG20 Threshold ECDSA Paillier Range-Proof Omission |
| `C857` | `c857_groth16_missing_public_input_forgery.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C857: Groth16 Missing Public-Input Length/IC Check Forgery |
| `C858` | `c858_groth16_rerandomisation_malleability.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C858: Groth16 Rerandomisation Malleability (r*A, r^{-1}*B, C) |
| `C859` | `c859_plonk_fiat_shamir_last_challenge.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C859: PLONK Fiat-Shamir Last-Challenge Omission |
| `C860` | `c860_plonk_permutation_missing_copy_constraint.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C860: PLONK Permutation Missing Copy-Constraint Z(1) == 1 |
| `C861` | `c861_halo2_unconstrained_advice_forgery.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C861: Halo2 Unconstrained Advice-Cell Selector Forgery |
| `C862` | `c862_stark_air_missing_boundary_forgery.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C862: STARK AIR Missing Boundary Constraint Forgery |
| `C863` | `c863_stark_fri_grinding_soundness.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C863: STARK FRI Weak PoW Grinding Soundness |
| `C864` | `c864_fri_low_degree_proximity_gap.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C864: FRI Low-Degree Proximity-Gap Query-Count Floor |
| `C865` | `c865_logup_multiplicity_overflow.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C865: LogUp Multiplicity Overflow Soundness |
| `C866` | `c866_plookup_table_commitment_omission.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C866: Plookup Table Commitment Omission in Fiat-Shamir |
| `C867` | `c867_bulletproofs_unconstrained_bit_decomposition.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C867: Bulletproofs Unconstrained Bit Decomposition |
| `C868` | `c868_bulletproofs_transcript_separation.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C868: Bulletproofs Transcript Domain-Separation Omission |
| `C869` | `c869_circom_underconstrained_signal_double_spend.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C869: Circom Underconstrained Signal Double-Spend |
| `C870` | `c870_nova_folding_cross_term_omission.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C870: Nova Folding Cross-Term T Omission Attack |
| `C871` | `c871_hypernova_slack_term_omission.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C871: HyperNova Slack-Term T Omission Attack |
| `C872` | `c872_recursive_snark_field_wrap.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C872: Recursive SNARK Field-Wrap Aliasing |
| `C873` | `c873_kzg_opening_degree_bound.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C873: KZG Opening Degree-Bound Omission |
| `C874` | `c874_sumcheck_degree_round_mismatch.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C874: Sumcheck Round-Polynomial Degree Mismatch |
| `C875` | `c875_sigma_protocol_challenge_reuse.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C875: Sigma-Protocol Commitment-R Reuse Witness Extraction |
| `C876` | `c876_fiat_shamir_weak_hash_grinding.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C876: Fiat-Shamir Weak Hash / PoW Grinding Attack |
| `C877` | `c877_zk_nullifier_linkability.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C877: ZK Nullifier Linkability Attack |
| `C878` | `c878_zk_public_input_aliasing.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C878: ZK Public-Input Field Aliasing (x >= P) |
| `C879` | `c879_zkvm_constraint_completeness.py` | `zk_verifiable` | `attack` | `self-built` | `self_check` | C879: zkVM Constraint Completeness (Underconstrained IsZero) |
| `C880` | `c880_garbled_circuits_free_xor_delta_lsb.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C880: Garbled Circuits Free-XOR Delta LSB == 0 Leak |
| `C881` | `c881_secret_sharing_proactive_refresh_zero_poly.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C881: Proactive Secret Sharing Refresh Non-Zero Constant Term |
| `C882` | `c882_mpc_psi_ca_malicious_receiver_size_probe.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C882: MPC PSI-CA Malicious Receiver Duplicate/Size Probe |
| `C883` | `c883_mpc_beaver_triple_reuse_leak.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C883: MPC Beaver Triple Reuse Secret-Input Leak |
| `C884` | `c884_threshold_eddsa_abort_bias.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C884: Threshold EdDSA / FROST Abort-Biasing Attack |
| `C885` | `c885_dkg_pop_rogue_key.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C885: DKG Proof-of-Possession (PoP) Rogue-Key Attack |
| `C886` | `c886_shamir_feldman_vss.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C886: Shamir vs Feldman VSS Invalid-Share Detection |
| `C887` | `c887_shamir_biased_coeff.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C887: Shamir Secret Sharing Biased/Zero High-Order Coefficient |
| `C888` | `c888_elgamal_malleability_reuse.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C888: ElGamal Multiplicative Malleability Attack |
| `C889` | `c889_paillier_malleability.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C889: Paillier Additive Homomorphic Malleability |
| `C890` | `c890_shamir_share_refresh.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C890: Shamir Share Refresh Non-Zero Constant Term |
| `C891` | `c891_shamir_threshold_boundary.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C891: Shamir (t, n) Threshold Boundary Reconstruction |
| `C892` | `c892_shamir_tompa_woll_cheating.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C892: Shamir Tompa-Woll Cheating Attack |
| `C893` | `c893_paillier_evoting_ballot_stuffing.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C893: Paillier E-Voting Ballot Stuffing (Missing {0, 1} ZK Proof) |
| `C894` | `c894_musig1_ksum_vs_musig2.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C894: MuSig1 Concurrent k-Sum vs MuSig2 Nonce Binding |
| `C895` | `c895_lagrange_duplicate_x_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C895: Lagrange Interpolation Duplicate x-Coordinate DoS |
| `C896` | `c896_dkg_missing_complaint_bias.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C896: Feldman DKG Missing VSS Complaint Verification Bias |
| `C897` | `c897_threshold_partial_sig_sabotage.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C897: Threshold Partial-Signature Sabotage (Missing Share Verify) |
| `C898` | `c898_wesolowski_vdf_prover_prime.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C898: Wesolowski VDF Non-Prime Challenge l Forgery |
| `C899` | `c899_shamir_degenerate_zero_slope.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C899: Shamir Degenerate Zero-Slope (a_1 == 0) Polynomial |
| `C900` | `c900_elgamal_small_subgroup_confinement.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C900: ElGamal Small-Subgroup Confinement Attack |
| `C901` | `c901_shamir_unverified_share_cheating.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C901: Shamir Unverified Share Cheating (Tompa-Woll) |
| `C902` | `c902_verifiable_delay_function_pietrzak_soundness_bug.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C902: Pietrzak VDF Fiat-Shamir mu-Binding Soundness Bug |
| `C903` | `c903_ot_chou_orlandi_missing_sender_check.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C903: Chou-Orlandi OT Missing Receiver-Point Subgroup Check |
| `C904` | `c904_sse_deterministic_trapdoor_frequency_inference.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C904: SSE Deterministic Trapdoor Frequency-Inference Attack |
| `C905` | `c905_paillier_threshold_missing_zero_share_check.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C905: Threshold Paillier Missing Zero-Share / DLEQ Check |
| `C906` | `c906_shamir_zero_x_coordinate_secret_leak.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C906: Shamir Zero x-Coordinate (x_i == 0) Secret Leak |
| `C907` | `c907_lagrange_duplicate_index_zero_div.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C907: Lagrange Interpolation Duplicate Index Zero-Division DoS |
| `C908` | `c908_elgamal_malleable_ciphertext_homomorphism.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C908: ElGamal Malleable Ciphertext Homomorphism |
| `C909` | `c909_shamir_blind_homomorphic_secret_mutation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C909: Shamir Blind Homomorphic Secret Mutation |
| `C910` | `c910_mpc_spdz_missing_mac_check_active_cheat.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C910: MPC SPDZ Missing MAC Check Active Cheat |
| `C911` | `c911_oblivious_ram_path_oram_stash_overflow.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C911: Path ORAM Stash-Overflow / Eviction-Failure Guard |
| `C912` | `c912_verifiable_encryption_missing_dleq_binding.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C912: Verifiable Encryption Missing DLEQ Ciphertext-to-Commitment Binding |
| `C913` | `c913_group_signature_revocation_list_bypass.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C913: Group Signature Revocation-List (RL) Bypass |
| `C914` | `c914_attribute_based_encryption_collusion_test.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C914: Attribute-Based Encryption (ABE) Collusion Attack |
| `C915` | `c915_proxy_reencryption_bidirectional_abuse.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C915: Bidirectional Proxy Re-Encryption (PRE) Reverse-Key Abuse |
| `C916` | `c916_timelock_puzzle_rsw_missing_phi_wipe.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C916: RSW Time-Lock Puzzle Missing phi(N) Wipe Shortcut |
| `C917` | `c917_commit_reveal_front_running_missing_salt.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C917: Commit-Reveal Front-Running Missing Salt |
| `C918` | `c918_sealed_bid_auction_missing_deposit_abort.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C918: Sealed-Bid Auction Missing Deposit Abort Attack |
| `C919` | `c919_randomness_beacon_last_revealer_bias.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C919: Randomness Beacon Last-Revealer Biasing Attack |
| `C920` | `c920_mpc_frost_musig2_rogue_key_aggregation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C920: MPC FROST / MuSig2 Rogue-Key Aggregation Attack |
| `C921` | `c921_mpc_ot_chou_orlandi_malleability_check.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C921: MPC OT Chou-Orlandi Missing Subgroup Check |
| `C922` | `c922_tuf_root_rotation_threshold_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C922: TUF Root-Rotation Threshold Guard |
| `C923` | `c923_dkg_rogue_key_biasing_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C923: DKG Rogue-Key Biasing Attack |
| `C924` | `c924_feldman_vss_share_substitution_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C924: Feldman VSS Share-Substitution Attack |
| `C925` | `c925_shamir_additive_malleability.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C925: Shamir Secret Sharing Additive Malleability Attack |
| `C926` | `c926_paillier_reused_r_leak.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C926: Paillier Reused Blinding Factor `r` Difference Leak |
| `C927` | `c927_elgamal_ciphertext_malleability.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C927: ElGamal Ciphertext Malleability Attack |
| `C928` | `c928_frost_ros_concurrent_forgery.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C928: FROST ROS Concurrent-Session Forgery |
| `C929` | `c929_mpc_beaver_triple_reuse.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C929: MPC Beaver Triple Reuse Secret-Input Leak |
| `C930` | `c930_gg18_paillier_range_proof_omission.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C930: GG18 Threshold ECDSA Paillier Range-Proof Omission Attack |
| `C931` | `c931_gg20_mta_abort_bias.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C931: GG20 MtA Identifiable-Abort Omission |
| `C932` | `c932_frost_nonce_reuse_threshold.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C932: FROST Threshold Nonce-Reuse Share Recovery |
| `C933` | `c933_frost_dkg_missing_complaint.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C933: FROST DKG Missing Proof-of-Knowledge Rogue-Key Attack |
| `C934` | `c934_musig2_rogue_key_aggregation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C934: MuSig2 Rogue-Key Aggregation Attack |
| `C935` | `c935_beaver_triple_reuse_leak.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C935: MPC Beaver Triple Reuse Plaintext-Difference Leak |
| `C936` | `c936_spdz_mac_check_omission.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C936: SPDZ MAC-Check Omission Active Cheat |
| `C937` | `c937_ot_chou_orlandi_sender_check.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C937: Chou-Orlandi OT Missing Receiver-Point Subgroup Check |
| `C938` | `c938_psi_malicious_size_probe.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C938: PSI Malicious Receiver Duplicate/Size Probe |
| `C939` | `c939_garbled_circuit_free_xor_delta.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C939: Garbled Circuit Free-XOR Delta LSB == 0 Leak |
| `C940` | `c940_shamir_share_substitution_cheating.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C940: Shamir Share-Substitution Cheating (Tompa-Woll) |
| `C941` | `c941_feldman_vss_commitment_gap.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C941: Feldman VSS Commitment-Gap Share Substitution |
| `C942` | `c942_dkg_rogue_key_biasing.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C942: DKG Adaptive Rogue-Key Selection Biasing Attack |
| `C943` | `c943_threshold_ecdsa_presignature_reuse.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C943: Threshold ECDSA Presignature Reuse Key Recovery |
| `C944` | `c944_paillier_reused_r_plaintext_leak.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C944: Paillier Reused Blinding Factor `r` Full Plaintext Recovery |
| `C945` | `c945_verifiable_encryption_dleq_omission.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C945: Verifiable Encryption DLEQ Ciphertext-Binding Omission |
| `C946` | `c946_vdf_wesolowski_small_order.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C946: Wesolowski VDF Small-Order Element Shortcut Attack |
| `C947` | `c947_dtls_cookie_exchange_stateless_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C947: DTLS Stateless Cookie-Exchange DoS Guard |
| `C948` | `c948_bluetooth_ble_knob_entropy_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C948: Bluetooth KNOB Entropy-Length Downgrade Attack |
| `C949` | `c949_hpke_rfc9180_export_context_binding.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C949: HPKE (RFC 9180) Export Context-Binding Omission |
| `C950` | `c950_noise_protocol_ik_kci_ephemeral_binding.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C950: Noise Protocol IK KCI Ephemeral-Key Binding Guard |
| `C951` | `c951_wireguard_cookie_mac2_under_load_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C951: WireGuard Under-Load Cookie (mac2) Verification Bypass |
| `C952` | `c952_ssh_ca_missing_principals_wildcard_bypass.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C952: SSH CA Certificate Empty-Principals / Wildcard Bypass |
| `C953` | `c953_tee_tcb_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C953: TEE Attestation TCB SVN Downgrade Attack |
| `C954` | `c954_mls_epoch_fork_race.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C954: MLS (RFC 9420) Epoch Fork Race Attack |
| `C955` | `c955_pq3_ratchet_desync_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C955: PQ3 Hybrid Ratchet Epoch-Desync Key-Derivation Attack |
| `C956` | `c956_tls_ech_retry_configs_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C956: TLS 1.3 ECH retry_configs Authentication Guard |
| `C957` | `c957_quic_0rtt_anti_replay_strike_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C957: QUIC 0-RTT Anti-Replay Strike-Register Guard |
| `C958` | `c958_mls_external_proposal_auth_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C958: MLS External Proposal Authorization Guard |
| `C959` | `c959_megolm_ratchet_forward_secrecy_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C959: Megolm Ratchet Forward-Secrecy Guard |
| `C960` | `c960_ssh_krl_revoked_serial_guard.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C960: OpenSSH KRL Revoked-Serial Check Guard |
| `C961` | `c961_double_ratchet_max_skip_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C961: Signal Double Ratchet MAX_SKIP DoS Guard |
| `C962` | `c962_rpki_roa_maxlength_hijack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C962: RPKI ROA Loose maxLength Sub-Prefix Hijack |
| `C963` | `c963_quic_address_amplification.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C963: QUIC (RFC 9000) Pre-Validation 3x Amplification Guard |
| `C964` | `c964_starttls_buffer_injection.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C964: STARTTLS Plaintext Buffer-Injection Attack |
| `C965` | `c965_ssh_terrapin_prefix_truncation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C965: SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack |
| `C966` | `c966_quic_version_negotiation_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C966: QUIC Version-Negotiation Downgrade Attack (RFC 9368) |
| `C967` | `c967_ssh_terrapin_cve_2023_48795.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C967: SSH Terrapin CVE-2023-48795 strict-kex Guard |
| `C968` | `c968_crime_breach_compression_oracle.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C968: CRIME / BREACH Compression-Oracle Secret Extraction |
| `C969` | `c969_reflection_attack_role_sep.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C969: Reflection Attack Missing Role/Direction Separation |
| `C970` | `c970_quic_retry_token_forgery.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C970: QUIC Retry Token Client-IP Binding Bypass |
| `C971` | `c971_mls_treekem_confirmation_fork.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C971: MLS TreeKEM confirmation_tag Fork Detection |
| `C972` | `c972_tls13_keyupdate_seq_reset.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C972: TLS 1.3 KeyUpdate Sequence-Number Reset Nonce Reuse |
| `C973` | `c973_tls12_triple_handshake_ems.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C973: TLS 1.2 Triple Handshake Missing Extended Master Secret (RFC 7627) |
| `C974` | `c974_lwr_rounding_noise_recovery.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C974: LWR (Learning With Rounding) Small-Modulus Noise Recovery |
| `C975` | `c975_tls_wildcard_rfc6125.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C975: TLS X.509 Wildcard Matching (RFC 6125) Multi-Label Bypass |
| `C976` | `c976_tls_static_stekey_fs_break.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C976: TLS Static STEK (Session Ticket Encryption Key) Forward-Secrecy Break |
| `C977` | `c977_cached_ephemeral_dh_leak.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C977: Cached Ephemeral DH Key Compromise Attack |
| `C978` | `c978_noise_protocol_rekey_nonce_wraparound.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C978: Noise Protocol Rekey Nonce Wraparound AEAD Reuse Attack |
| `C979` | `c979_mls_treekem_stale_leaf_key_reuse.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C979: MLS TreeKEM Stale Leaf-Key Reuse Guard |
| `C980` | `c980_hpke_export_empty_context_cross_protocol.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C980: HPKE Export Empty-Context Cross-Protocol Collision |
| `C981` | `c981_ssh_terrapin_prefix_truncation_cve_2023_48795.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C981: SSH Terrapin Prefix Truncation (CVE-2023-48795) |
| `C982` | `c982_spake2_missing_identity_transcript_ukc.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C982: SPAKE2 (RFC 9382) Missing Identity Transcript UKS Attack |
| `C983` | `c983_double_ratchet_skipped_key_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C983: Double Ratchet Skipped-Key DoS Guard |
| `C984` | `c984_oauth2_pkce_downgrade_bypass.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C984: OAuth 2.0 PKCE Downgrade Bypass (RFC 7636) |
| `C985` | `c985_crime_breach_compression_oracle_secret_recovery.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C985: CRIME / BREACH Compression-Oracle Secret Recovery |
| `C986` | `c986_post_quantum_hybrid_combiner_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C986: Post-Quantum Hybrid Combiner Downgrade Attack |
| `C987` | `c987_tls13_0rtt_replay_anti_replay_cache.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C987: TLS 1.3 0-RTT Anti-Replay Strike-Register Cache |
| `C988` | `c988_quic_initial_packet_amplification_3x_cap.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C988: QUIC Initial Packet 3x Amplification Cap (RFC 9000) |
| `C989` | `c989_http3_qpack_compression_breach_sidechannel.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C989: HTTP/3 QPACK Dynamic-Table Compression BREACH Side-Channel |
| `C990` | `c990_grpc_mtls_missing_san_uri_verification.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C990: gRPC mTLS Missing SAN URI (SPIFFE ID) Verification |
| `C991` | `c991_crl_missing_crl_number_rollback.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C991: X.509 CRL Missing crlNumber Monotonicity Rollback Attack |
| `C992` | `c992_ipsec_ikev2_null_auth_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C992: IPsec IKEv2 AUTH_NULL (RFC 7619) Downgrade Attack |
| `C993` | `c993_bgpsec_rpki_roa_missing_maxlength.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C993: BGPsec / RPKI ROA Loose maxLength Sub-Prefix Hijack |
| `C994` | `c994_asn1_ber_vs_der_signature_malleability.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C994: ASN.1 BER vs Strict DER Signature Malleability |
| `C995` | `c995_e2ee_mls_treekem_blank_node_epoch_fork.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C995: E2EE MLS TreeKEM Blank-Node Epoch Fork |
| `C996` | `c996_auth_oauth2_pkce_downgrade_plain_bypass.py` | `protocols_mpc` | `model` | `self-built` | `self_check` | C996: OAuth 2.0 PKCE Downgrade (`plain` / Omitted `code_verifier`) Bypass |
| `C997` | `c997_auth_opaque_pake_error_oracle_enumeration.py` | `protocols_mpc` | `model` | `self-built` | `self_check` | C997: Augmented PAKE (OPAQUE) Account-Enumeration Error Oracle |
| `C998` | `c998_oauth_pkce_downgrade_replay_guard.py` | `protocols_mpc` | `model` | `self-built` | `self_check` | C998: OAuth 2.0 PKCE S256 code_challenge verification and replay guard. |
| `C999` | `c999_tls_0rtt_session_ticket_replay_guard.py` | `protocols_mpc` | `model` | `library` | `self_check` | C999: TLS 1.3 0-RTT session ticket AEAD decryption and single-use replay guard. |
| `C1000` | `c1000_mls_treekem_unmerged_leaf_desync_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1000: MLS TreeKEM unmerged-leaf epoch transcript desync attack. |
| `C1001` | `c1001_noise_prologue_bypass_mitm_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1001: Noise Protocol prologue bypass MITM attack. |
| `C1002` | `c1002_fiat_shamir_transcript_grinding_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1002: Fiat-Shamir weak transcript grinding attack. |
| `C1003` | `c1003_crime_breach_compression_oracle_attack.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C1003: CRIME/BREACH HTTP compression-length oracle attack. |
| `C1004` | `c1004_ble_knob_entropy_downgrade_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1004: BLE KNOB (Key Negotiation of Bluetooth) entropy downgrade attack. |
| `C1005` | `c1005_5g_suci_null_scheme_downgrade_attack.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C1005: 5G SUCI null-scheme downgrade attack vs ECIES Profile A guard. |
| `C1006` | `c1006_emv_unpredictable_number_replay_attack.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1006: EMV Unpredictable Number (UN) replay vs CSPRNG UN guard. |
| `C1007` | `c1007_spdm_vca_transcript_downgrade_attack.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C1007: SPDM VCA transcript downgrade attack vs Ed25519 transcript binding. |
| `C1008` | `c1008_tls13_psk_binder_truncation_attack.py` | `protocols_mpc` | `attack` | `self-built` | `published_constant` | C1008: TLS 1.3 PSK binder truncation/mismatch attack + RFC 8448 key schedule. |
| `C1009` | `c1009_noise_ik_kci_static_compromise_attack.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C1009: Noise IK Key Compromise Impersonation (KCI) vs X25519 ss-binding. |
| `C1010` | `c1010_hpke_context_binding.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C1010: HPKE (X25519 + HKDF-SHA256 + AES-256-GCM) Context Binding |
| `C1011` | `c1011_srp_zero_key_bypass.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1011: SRP-6a Zero-Client-Key (A = 0 mod N) Login Bypass (Cryptopals #37) |
| `C1012` | `c1012_dh_unauthenticated_mitm.py` | `protocols_mpc` | `attack` | `library` | `self_check` | C1012: Unauthenticated Diffie-Hellman Active MITM Attack |
| `C1013` | `c1013_double_ratchet_skip_replay.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1013: Signal Double Ratchet — Skipped-Message Key Exhaustion & Replay Desync |
| `C1014` | `c1014_noise_kci_impersonation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1014: Static-Static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard |
| `C1015` | `c1015_tls13_0rtt_early_data_replay.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1015: TLS 1.3 0-RTT Early-Data Replay Attack vs. Anti-Replay Strike Register |
| `C1016` | `c1016_wireguard_cookie_reply_mac1_dos_bypass.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1016: WireGuard-Style DoS Cookie Reply Missing `mac1` / Stateless Cookie |
| `C1017` | `c1017_tls13_psk_binder_truncation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1017: TLS 1.3 PSK Binder Truncation / Modification Attack |
| `C1018` | `c1018_tls13_early_data_replay.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1018: TLS 1.3 0-RTT Early Data Replay Attack |
| `C1019` | `c1019_ssh_prefix_truncation_terrapin.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1019: SSH Prefix Truncation (Terrapin / CVE-2023-48795) Attack |
| `C1020` | `c1020_quic_retry_token_forgery.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1020: QUIC Retry Token Forgery / Replay Attack |
| `C1021` | `c1021_quic_version_negotiation_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1021: QUIC Version Negotiation Downgrade Attack |
| `C1022` | `c1022_noise_kci_static_compromise.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1022: Noise Protocol Key-Compromise Impersonation (KCI) Attack |
| `C1023` | `c1023_signal_pqxdh_opk_replay.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1023: Signal PQXDH One-Time Prekey (OPK) Replay Attack |
| `C1024` | `c1024_mls_treekem_epoch_fork.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1024: MLS TreeKEM Epoch Fork / Confirmation Tag Attack |
| `C1025` | `c1025_double_ratchet_skipped_key_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1025: Double Ratchet Skipped-Key Cache Exhaustion (DoS) Attack |
| `C1026` | `c1026_hpke_export_context_collision.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1026: HPKE Exporter Context Domain-Separation Collision Attack |
| `C1027` | `c1027_hpke_nonce_reuse_export.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1027: HPKE Sequence-Number Nonce Reuse Attack |
| `C1028` | `c1028_opaque_pake_offline_dictionary.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1028: OPAQUE PAKE Weak-KDF Offline Dictionary Attack |
| `C1029` | `c1029_spake2_identity_transcript_ukc.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1029: SPAKE2 Identity-Omitted Transcript Unknown Key-Share (UKS) Attack |
| `C1030` | `c1030_srp_zero_key_bypass.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1030: SRP-6a Zero-Key (A mod N == 0) Authentication Bypass |
| `C1031` | `c1031_wireguard_cookie_mac2_dos.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1031: WireGuard Under-Load Cookie (mac2) Spoofing / DoS Attack |
| `C1032` | `c1032_ipsec_ikev2_null_auth_downgrade.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1032: IPsec IKEv2 AUTH_NULL Downgrade Attack |
| `C1033` | `c1033_macsec_pn_exhaustion_rotation.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1033: MACsec Packet Number (PN) Exhaustion / Wraparound Nonce Reuse Attack |
| `C1034` | `c1034_pgp_cfb_malleability_exfil.py` | `protocols_mpc` | `attack` | `self-built` | `self_check` | C1034: OpenPGP CFB Malleability / Missing MDC (Efail) Attack |
| `C1035` | `c1035_ct_asm_expanded_symbol_gate.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1035: Expanded C++20 Constant-Time Assembly Gate (21 Scalar Symbols, 0 jcc) |
| `C1036` | `c1036_aes_cbc_lucky13_mac_then_encrypt_timing.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1036: Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing |
| `C1037` | `c1037_ecdsa_ladderleak_1bit_nonce_fourier.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1037: ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery |
| `C1038` | `c1038_tor_onion_v3_key_blinding_unlinkability.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1038: Tor v3 Onion Service Periodic Key Blinding Unlinkability |
| `C1039` | `c1039_ct_compiler_cmov_to_jcc_value_barrier.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1039: Compiler-Introduced Branching (`cmov` -> `jcc`) vs. Value-Barrier CT Gate |
| `C1040` | `c1040_ct_log_missing_sct_split_view.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1040: Certificate Transparency Missing SCT Split-View Defense |
| `C1041` | `c1041_bft_consensus_equivocation_slashing_proof.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1041: BFT Consensus Double-Sign Equivocation Slashing Proof |
| `C1042` | `c1042_gofetch_dmp_pointer_blinding_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1042 [MODEL]: GoFetch / DMP Data-Memory-Dependent Prefetcher Guard. |
| `C1043` | `c1043_kyberslash_ct_div_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1043 [MODEL]: KyberSlash Constant-Time Barrett Division-Free Compression Guard. |
| `C1044` | `c1044_mldsa_rejection_bound_ct_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1044 [MODEL]: ML-DSA (FIPS 204) Constant-Time \|\|z\|\|_inf Norm-Bound Check Guard. |
| `C1045` | `c1045_bike_qc_mdpc_ct_decoder_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1045 [MODEL]: BIKE QC-MDPC Constant-Time Fixed-Iteration Decoder Guard. |
| `C1046` | `c1046_hqc_fo_reencrypt_ct_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1046 [MODEL]: HQC Fujisaki-Okamoto Constant-Time Re-Encryption & Implicit Rejection Guard. |
| `C1047` | `c1047_ntru_ct_poly_mul_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1047 [MODEL]: NTRU Constant-Time Polynomial Multiplication Guard. |
| `C1048` | `c1048_ct_constant_time_memzero_guard.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1048 [MODEL]: Constant-Time Secret-Buffer Zeroization (`explicit_bzero` / `memzero`) Guard. |
| `C1049` | `c1049_compiler_o2_ct_branch_elimination.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1049: Compiler -O2 constant-time branch elimination vs bitwise mask select. |
| `C1050` | `c1050_ieee754_subnormal_timing_leak.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1050: IEEE-754 subnormal floating-point timing leak vs fixed-point guard. |
| `C1051` | `c1051_ecdsa_minerva_k_bitlength_bias.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1051: ECDSA Minerva nonce k bitlength timing bias attack. |
| `C1052` | `c1052_ecdsa_ladderleak_fourier_bias.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1052: ECDSA LadderLeak sub-bit Fourier bias attack. |
| `C1053` | `c1053_div_early_exit_timing_leak.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1053: Hardware div early-exit timing leak vs Barrett constant-time reduction. |
| `C1054` | `c1054_zero_value_mul_fastpath.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1054: Zero-value multiplication fast-path timing leak attack. |
| `C1055` | `c1055_mceliece_berlekamp_massey_timing.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1055: Classic McEliece Berlekamp-Massey syndrome-decoding timing leak. |
| `C1056` | `c1056_bike_mdpc_decoder_iter_timing.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1056: BIKE QC-MDPC Bit-Flipping decoder iteration-count timing leak. |
| `C1057` | `c1057_nan_boxing_type_confusion_timing.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1057: NaN-boxing type-confusion attack vs strict 16-bit tag check. |
| `C1058` | `c1058_cache_bank_4k_conflict_timing.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1058: L1D cache-bank conflict timing leak vs bank-uniform access. |
| `C1059` | `c1059_rsa_blinding.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1059: RSA Blinding Side-Channel Mitigation Demo. |
| `C1060` | `c1060_ct_sbox_lookup.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1060: Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification. |
| `C1061` | `c1061_ct_select_u64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1061: Constant-Time C++20 `c_select_u64_ct` Conditional-Select Kernel. |
| `C1062` | `c1062_ct_cswap_u64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1062: Constant-Time C++20 `c_ct_cswap_u64` Conditional-Swap Kernel Verification. |
| `C1063` | `c1063_ct_add_sub_mod64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1063: Constant-Time C++20 `c_add_mod64_ct` & `c_sub_mod64_ct` Verification. |
| `C1064` | `c1064_ct_mul_inv_mod64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1064: Constant-Time C++20 `c_mul_mod64_ct` & `c_inv_mod64_ct` (Fermat Inversion). |
| `C1065` | `c1065_ct_eq_lt_u64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1065: Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64` Comparison Kernels. |
| `C1066` | `c1066_ct_zero_nonzero.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1066: Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64` Predicates. |
| `C1067` | `c1067_ct_memzero.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1067: Volatile Secure Memory Zeroization (c_ct_memzero) |
| `C1068` | `c1068_ct_memcpy_if.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1068: Constant-Time Conditional Buffer Copy (c_ct_memcpy_if) |
| `C1069` | `c1069_ct_cswap_bytes.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1069: Constant-Time Conditional Byte-Buffer Swap (c_ct_cswap_bytes) |
| `C1070` | `c1070_ct_minmax_u64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1070: Constant-Time C++20 min/max on uint64_t (c_ct_min_u64 / c_ct_max_u64) |
| `C1071` | `c1071_ct_rotate_u64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1071: Constant-Time UB-Free 64-Bit Bit Rotations (c_ct_rotl64 / c_ct_rotr64) |
| `C1072` | `c1072_ct_bswap_popcount64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1072: Constant-Time SWAR 64-Bit Byte-Swap & Popcount (c_ct_bswap64 / popcount64) |
| `C1073` | `c1073_ct_clz_ctz64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1073: Constant-Time UB-Free 64-Bit CLZ & CTZ (c_ct_clz64 / c_ct_ctz64) |
| `C1074` | `c1074_ct_absdiff_satsub_u64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1074: Constant-Time 64-Bit abs_diff & sat_sub (c_ct_abs_diff_u64 / sat_sub_u64) |
| `C1075` | `c1075_ecdsa_ladderleak_hnp_lll.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1075: ECDSA LadderLeak — Sub-Byte (3-Bit MSB) Biased Nonce HNP Recovery |
| `C1076` | `c1076_lucky13_mte_block_oracle.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1076: TLS 1.2 Lucky13 MAC-then-Encrypt Block-Boundary Oracle vs. Encrypt-then-MAC |
| `C1077` | `c1077_minerva_cve_2019_1547.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1077: Minerva (CVE-2019-1547) — ECDSA Nonce Bit-Length Timing Side-Channel |
| `C1078` | `c1078_hqc_syndrome_timing_oracle.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1078: Code-Based (HQC / McEliece) Early-Exit Syndrome-Weight Timing Oracle |
| `C1079` | `c1079_ct_sct_unpinned_log_forgery.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1079: Certificate Transparency (CT) Missing Pinned Log-Key SCT Forgery |
| `C1080` | `c1080_ct_barrett_kyber_mod_reduce.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1080: Constant-Time C++20 Kyber/ML-KEM Barrett Reduction (q=3329) |
| `C1081` | `c1081_ct_secure_zeroize_dead_store.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1081: Compiler-Safe C++20 Secure Zeroization Kernel (Anti-DSE) |
| `C1082` | `c1082_ct_select_u64_cmov_mask.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1082: Branchless C++20 Constant-Time 64-bit Comparators & Clamping |
| `C1083` | `c1083_ct_poly_ntt_butterfly_kyber.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1083: Constant-Time C++20 Kyber/ML-KEM NTT Butterfly Kernel |
| `C1084` | `c1084_ct_dilithium_mod_reduce.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1084: Constant-Time C++20 Dilithium/ML-DSA Modular Reduction (q=8380417) |
| `C1085` | `c1085_ct_gf256_aes_mul.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1085: Constant-Time C++20 Table-Free AES GF(2^8) Multiplication |
| `C1086` | `c1086_ct_chacha20_quarter_round.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1086: Constant-Time C++20 ChaCha20 ARX Quarter-Round (RFC 8439) |
| `C1087` | `c1087_ct_x25519_scalar_clamp.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1087: Constant-Time C++20 X25519 Scalar Clamping (RFC 7748) |
| `C1088` | `c1088_ct_cmov_bytes_mask.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1088: Constant-Time C++20 Conditional Byte-Array Copy (`c_ct_cmov_bytes`) |
| `C1089` | `c1089_ct_parity_u64_branchless.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1089: Constant-Time C++20 64-bit Parity (`c_ct_parity_u64`) |
| `C1090` | `c1090_ct_abs_i64_branchless.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1090: Constant-Time C++20 Signed 64-bit `abs` (`c_ct_abs_i64`) |
| `C1091` | `c1091_ct_sha256_round_step.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1091: Constant-Time C++20 FIPS 180-4 SHA-256 Round Step |
| `C1092` | `c1092_ct_keccak_chi_row.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1092: Constant-Time C++20 Keccak-f[1600] Chi Nonlinear Row Step |
| `C1093` | `c1093_ct_bitrev_bswap64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1093: Constant-Time C++20 64-bit Bit-Reversal (`c_ct_bitrev64`) |
| `C1094` | `c1094_ct_cneg_mod64.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1094: Constant-Time C++20 Conditional Modular Negation (`c_ct_cneg_mod64`) |
| `C1095` | `c1095_hmac_truncated_1byte_timing_oracle.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1095: 8-Bit Truncated MAC Online Forgery (1/256 Success) |
| `C1096` | `c1096_tpm_fail_ecdsa_timing_leak.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1096: TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel |
| `C1097` | `c1097_kyber_slash_division_timing_oracle.py` | `ct_sidechannel` | `attack` | `library` | `self_check` | C1097: KyberSlash Division-Timing Oracle vs Constant-Time Barrett Reduction |
| `C1098` | `c1098_rsa_marvin_pkcs1_v15_timing_oracle.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1098: Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression |
| `C1099` | `c1099_ct_gossip_split_view_sth_equivocation.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1099: Certificate Transparency Split-View STH Equivocation Detection |
| `C1100` | `c1100_wpa3_dragonblood_timing_sidechannel.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1100: WPA3 Dragonblood Hunt-and-Peck Iteration Timing Side-Channel |
| `C1101` | `c1101_hw_aes_cache_evict_reload_t_table.py` | `ct_sidechannel` | `attack` | `library` | `self_check` | C1101: AES T-Table Cache-Timing Side-Channel vs Constant-Time SIMD Lookup |
| `C1102` | `c1102_hw_hertzbleed_dvfs_frequency_throttling_leak.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1102: Hertzbleed DVFS Frequency-Throttling Side Channel |
| `C1103` | `c1103_ct_aes_ni_vs_table_timing_invariant.py` | `ct_sidechannel` | `model` | `library` | `self_check` | C1103: Constant-Time AES-NI / Bit-Sliced vs. Table-Lookup Invariant |
| `C1104` | `c1104_falcon_gaussian_sampler_timing.py` | `ct_sidechannel` | `model` | `self-built` | `self_check` | C1104 [MODEL]: Falcon Half-Gaussian Sampler Timing & Constant-Time 72-Bit RCDT Scan. |
| `C1105` | `c1105_aes_t_table_cache_leak_attack.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1105: AES T-table cache-line timing leak attack. |
| `C1106` | `c1106_falcon_rejection_timing_leak_attack.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1106: Falcon Gaussian rejection-sampling timing leak attack. |
| `C1107` | `c1107_wpa3_dragonblood_timing_leak_attack.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1107: WPA3 Dragonblood SAE hunting-and-pecking timing leak attack. |
| `C1108` | `c1108_rsa_blinding_omission_timing_attack.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1108: RSA blinding omission timing attack vs r^e blinding guard. |
| `C1109` | `c1109_kocher_timing.py` | `ct_sidechannel` | `attack` | `library` | `self_check` | C1109: Kocher-Style Differential Timing Attack on Variable-Time ModExp. |
| `C1110` | `c1110_hmac_timing.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1110: HMAC Early-Exit Timing Side-Channel vs hmac.compare_digest. |
| `C1111` | `c1111_ct_memcmp.py` | `ct_sidechannel` | `attack` | `library` | `self_check` | C1111: Constant-Time C++20 `c_memcmp_ct` Kernel Verification. |
| `C1112` | `c1112_elgamal_cca_blinding_oracle.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1112: ElGamal Multiplicative Homomorphism — IND-CCA2 Chosen-Ciphertext Oracle |
| `C1113` | `c1113_ecdsa_minerva_bitlength_timing_hnp.py` | `ct_sidechannel` | `attack` | `library` | `self_check` | C1113: Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing HNP |
| `C1114` | `c1114_ascad_pca.py` | `ct_sidechannel` | `attack` | `vector` | `external_vector` | C1114: ASCAD Real Side-Channel Trace Evaluation (1st/2nd-order CPA + PCA Class-Mean Template). |
| `C1115` | `c1115_sma_single_trace_template.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1115: Single-Trace Simple Power / EM Template Attack (SMA) |
| `C1116` | `c1116_prime_probe_sbox.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1116: Cache Prime+Probe AES T-Table / S-Box Key Recovery Attack |
| `C1117` | `c1117_sampler_rejection_timing.py` | `ct_sidechannel` | `attack` | `self-built` | `self_check` | C1117: Rejection-Sampling Timing Side-Channel Attack |
| `C1118` | `c1118_smartcard_emv_pin_verify_mitm_bypass.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1118: EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify MitM Spoofing |
| `C1119` | `c1119_hw_tee_cipherleaks_deterministic_aes_xts_leak.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1119: AMD SEV-SNP Cipherleaks Deterministic Ciphertext Equality Side-Channel |
| `C1120` | `c1120_hsm_zeroize_tamper_mesh_key_destruction.py` | `hardware_faults` | `model` | `library` | `self_check` | C1120: FIPS 140-3 HSM Physical Tamper Zeroization Invariant |
| `C1121` | `c1121_opaque_pake_unmasked_oprf_offline_dict.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1121: OPAQUE / OPRF Unblinded Client Offline Dictionary & Linkability |
| `C1122` | `c1122_crt_fault.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1122: Bellcore / CRT Fault Attack on 2048-bit RSA-CRT (1,000 signatures) |
| `C1123` | `c1123_crt_fault_native_guard.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1123: Native C++20 RSA-CRT Fault Guard & OpenMP Batched ModExp Verification. |
| `C1124` | `c1124_crt_fault_vs_native.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1124: RSA-CRT Unguarded Fault Recovery vs Native C++20 Guarded Verification. |
| `C1125` | `c1125_rsa_crt_fault_unknown_msg.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1125: RSA-CRT Fault Attack with Unknown Message (s vs. Faulty s') |
| `C1126` | `c1126_rsa_pss_zero_salt_fault.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1126: RSA-PSS Zero-Salt Deterministic-EM CRT Fault vs. Randomized Salt (sLen=32) |
| `C1127` | `c1127_psi_ecdh_malicious_client_set_probing.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1127: ECDH-PSI Static-Key Membership Probing Attack |
| `C1128` | `c1128_bellcore_single_bit_fault_factors_rsa.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1128: Flipping ONE Single Bit in RAM Factors a Full RSA Key (Bellcore CRT Fault) |
| `C1129` | `c1129_hw_aes_dfa_piret_quisquater_last_round_fault.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1129: AES Differential Fault Analysis (Piret-Quisquater Last-Round Fault) |
| `C1130` | `c1130_hw_ed25519_deterministic_nonce_fault_recovery.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1130: Ed25519 Deterministic-Nonce Fault Attack (Romailler-Pelissier) |
| `C1131` | `c1131_hw_masked_b2a_glitch_probing_leak.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1131: Masked Hardware Gadget Glitch-Extended Probing Leak |
| `C1132` | `c1132_hw_second_order_cpa_masked_aes_sbox.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1132: 2nd-Order Correlation Power Analysis (CPA) Against 1st-Order Masking |
| `C1133` | `c1133_aes_masked_glitch_cpa.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1133: Combined Masked AES Mask-Latch Glitch + 1st-Order CPA Key Recovery. |
| `C1134` | `c1134_slh_dsa_wots_fault.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1134: SLH-DSA / SPHINCS+ Faulted WOTS+ Chain Grafting Forgery vs Self-Verify Control. |
| `C1135` | `c1135_dpa_second_order_mask_leak.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1135: 2nd-Order DPA (Centered-Product 2O-CPA) on 1st-Order Masked AES vs 3-Share Control. |
| `C1136` | `c1136_hw_clock_glitch_dual_rail_guard.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1136 [MODEL]: Hardware Clock-Glitch Dual-Rail Counter Redundancy Guard. |
| `C1137` | `c1137_hw_laser_fi_redundant_verify_guard.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1137 [MODEL]: Hardware Laser Fault-Injection Redundant-Execution Guard. |
| `C1138` | `c1138_rowhammer_rsa_crt_fault_guard.py` | `hardware_faults` | `model` | `library` | `self_check` | C1138: RSA-CRT signing with Bellcore fault-attack verification. |
| `C1139` | `c1139_voltage_glitch_gcm_tag_attack.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1139: Voltage-glitch AES-GCM tag comparison bypass attack. |
| `C1140` | `c1140_emfi_aes_rcon_round9_key_recovery_attack.py` | `hardware_faults` | `attack` | `library` | `self_check` | C1140: EMFI AES Round-9 Differential Fault Analysis (DFA) attack. |
| `C1141` | `c1141_jtag_swd_fuse_glitch_unlock.py` | `hardware_faults` | `model` | `self-built` | `self_check` | C1141: JTAG/SWD debug-fuse glitch unlock vs redundant-read voting guard. |
| `C1142` | `c1142_rfc6979_glitch_fault.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1142: RFC 6979 Deterministic Nonce Glitch Fault Injection vs. Hedged Signing |
| `C1143` | `c1143_rsa_crt_laser_fault_verify.py` | `hardware_faults` | `attack` | `vector` | `external_vector` | C1143: RSA-2048 CRT Bellcore Laser Fault Attack & Verify-After-Sign Countermeasure. |
| `C1144` | `c1144_aes128_dfa_round8_single_fault.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1144: AES-128 Round-8 Differential Fault Analysis (DFA) Key Recovery |
| `C1145` | `c1145_rsa_crt_voltage_glitch_recovery.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1145: RSA-CRT Bellcore Voltage-Glitch Fault Recovery Attack |
| `C1146` | `c1146_masked_aes_second_order_cpa.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1146: Second-Order CPA on First-Order Boolean-Masked AES |
| `C1147` | `c1147_emfi_aes_rcon_round9_recovery.py` | `hardware_faults` | `attack` | `self-built` | `self_check` | C1147: EMFI AES Key-Schedule Rcon Round-9 Fault Recovery Attack |
| `C1148` | `c1148_chain_enterprise_sso_identity_takeover.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1148: Multi-Stage Chain — Enterprise SSO & Identity Takeover (C630->C711->C999->C628) |
| `C1149` | `c1149_chain_pki_tls_downgrade_replay.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1149: Multi-Stage Chain — PKI/TLS Downgrade & Replay (C612->C224->C532) |
| `C1150` | `c1150_chain_silicon_to_hsm_key_extraction.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1150: Multi-Stage Chain — Silicon-to-HSM Key Extraction (C618->C824->C615) |
| `C1151` | `c1151_chain_zk_rollup_l2_bridge_drain.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1151: Multi-Stage Chain — ZK-Rollup / L2 Bridge Drain (C601->C202->C597->C560) |
| `C1152` | `c1152_chain_threshold_custody_wallet_drain.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1152: Multi-Stage Chain — Threshold Custody Wallet Drain (C621->C652->C611) |
| `C1153` | `c1153_chain_e2ee_group_messaging_silent_wiretap.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1153: Multi-Stage Chain — E2EE Group Messaging Silent Wiretap (C627->C710->C449) |
| `C1154` | `c1154_chain_kleptographic_rng_pqc_compromise.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1154: Multi-Stage Chain — Kleptographic RNG to PQC Key Compromise (C614->C516->C606) |
| `C1155` | `c1155_chain_encrypted_mail_storage_exfiltration.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1155: Multi-Stage Chain — Encrypted Mail & Storage Exfiltration (C613->C189->C515) |
| `C1156` | `c1156_chain_classic_rsa_key_recovery_forgery.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1156: Classic Chain — Legacy RSA Key-Recovery & Forgery (C14->C816->C287->C18) |
| `C1157` | `c1157_chain_classic_ecdsa_nonce_to_wallet.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1157: Classic Chain — ECDSA Nonce-Leak to Wallet Compromise (C21->C418->C415->C36) |
| `C1158` | `c1158_chain_classic_aead_mac_collapse.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1158: Classic Chain — AEAD & MAC Collapse (C22->C215->C14->C43) |
| `C1159` | `c1159_chain_classic_dh_subgroup_ssh_hijack.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1159: Classic Chain — DH/ECDH Subgroup-to-SSH Hijack (C15->C417->C419->C280) |
| `C1160` | `c1160_chain_classic_lattice_coppersmith_exposure.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1160: Classic Chain — Lattice / Coppersmith Partial-Exposure (C4->C319->C30) |
| `C1161` | `c1161_chain_classic_sidechannel_to_ecdsa_key.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1161: Classic Chain — Side-Channel to Full ECDSA Key Recovery (C27->C811->C284) |
| `C1162` | `c1162_chain_web_jwt_cose_kerberos_escalation.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1162: C301-C600 Chain — COSE/Kerberos/Cookie/JWT Auth Escalation (C440->C991->C27->C511) |
| `C1163` | `c1163_chain_aead_stream_compression_oracle.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1163: C301-C600 Chain — Transport Stream, POLYVAL & QPACK Oracle (C319->C194->C704->C533) |
| `C1164` | `c1164_chain_supply_chain_sigstore_tuf_takeover.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1164: C301-C600 Chain — Software Supply-Chain Sigstore/TUF Takeover (C540->C1057->C542) |
| `C1165` | `c1165_chain_wireless_ble_wpa_emv_downgrade.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1165: C301-C600 Chain — Wireless & Payment Downgrade (C548->C663->C797->C552) |
| `C1166` | `c1166_chain_web3_ecrecover_permit_groth16_exploit.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1166: C301-C600 Chain — Web3 ecrecover/Permit/Groth16 Exploit (C559->C873->C545->C570) |
| `C1167` | `c1167_chain_ai_dp_mpc_beacon_manipulation.py` | `exploit_chains` | `model` | `self-built` | `self_check` | C1167: C301-C600 Chain — AI/DP/MPC/Beacon Manipulation (C579->C31->C1009->C594) |
| `C1168` | `c1168_suite_pca_telemetry.py` | `general` | `model` | `vector` | `external_vector` | C1168: Suite-Wide PCA Telemetry over RESULTS.json (C1-C130). |
| `C1169` | `c1169_sig_size_speed_bench.py` | `general` | `model` | `library` | `self_check` | C1169: Signature Size & Verification Benchmark (RSA-PSS vs Ed25519 vs ECDSA P-256) |
| `C1170` | `c1170_milestone_integrity.py` | `general` | `model` | `vector` | `external_vector` | C1170: Suite-Wide Milestone Integrity Gate (C1-C1370) |
| `C1171` | `c1171_bicentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1171: Bicentennial Milestone Integrity & Coverage Gate (C1-C200) |
| `C1172` | `c1172_quarter_millennium_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1172: Quarter-Millennium Milestone Integrity & Coverage Gate (C1-C250) |
| `C1173` | `c1173_tricentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1173: Tricentennial Milestone Integrity & Coverage Gate (C1-C300) |
| `C1174` | `c1174_milestone_integrity_gate.py` | `general` | `model` | `vector` | `external_vector` | C1174: 350-Challenge Milestone Integrity & Coverage Gate (C1-C350) |
| `C1175` | `c1175_quadricentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1175: Quadricentennial Milestone Integrity & Coverage Gate (C1-C400) |
| `C1176` | `c1176_quincentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1176: Quincentennial Milestone Integrity & Coverage Gate (C1-C500) |
| `C1177` | `c1177_milestone_integrity_gate.py` | `general` | `model` | `vector` | `external_vector` | C1177: 550-Challenge Milestone Integrity & Coverage Gate (C1-C550) |
| `C1178` | `c1178_sexcentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1178: Sexcentennial Milestone Integrity & Coverage Gate (C1-C600) |
| `C1179` | `c1179_septingentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1179: Septingentennial Milestone Integrity & Coverage Gate (C1-C700) |
| `C1180` | `c1180_octingentennial_milestone_gate.py` | `general` | `model` | `vector` | `external_vector` | C1180 [MODEL]: Octingentennial Milestone Integrity & Coverage Gate (C1-C800) |
| `C1181` | `c1181_x509_null_byte_cn_spoofing_moxie.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1181: X.509 Null-Byte CommonName Spoofing (`bank.com\x00.evil.com`) |
| `C1182` | `c1182_ethereum_ecrecover_zero_address_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1182: Ethereum `ecrecover` Returning `0x0` Address Bypass |
| `C1183` | `c1183_erc2612_permit_missing_nonce_replay.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1183: ERC-2612 `permit()` Missing Nonce Increment Replay |
| `C1184` | `c1184_acme_http01_domain_validation_hijack.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1184: ACME HTTP-01 Single-Vantage BGP Hijack vs. Multi-Perspective Validation |
| `C1185` | `c1185_dnssec_nsec3_zone_walking_offline_crack.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1185: DNSSEC NSEC3 Offline Dictionary Zone Walking vs. NSEC5 |
| `C1186` | `c1186_ocsp_stapling_must_staple_soft_fail.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1186: OCSP Soft-Fail Revocation Bypass vs. TLS Must-Staple |
| `C1187` | `c1187_tpm2_pcr_extend_order_sensitivity.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1187: TPM 2.0 PCR Extend Non-Commutativity & Boot-Order Binding |
| `C1188` | `c1188_fido2_signcount_cloned_authenticator_detect.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1188: FIDO2 / WebAuthn Monotonic `signCount` Clone Detection |
| `C1189` | `c1189_mcp_agent_token_replay.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1189 [MODEL]: AI Agent / MCP Tool-Call Token & Attestation Replay. |
| `C1190` | `c1190_c2pa_provenance_manifest_strip.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1190 [MODEL]: C2PA Content-Credentials Manifest Stripping & Hard-Binding Check. |
| `C1191` | `c1191_spectre_v1_secret_branch.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1191 [MODEL]: Spectre-v1 Bounds-Check Bypass & Index Masking Guard. |
| `C1192` | `c1192_portsmash_cache_bank_conflict.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1192 [MODEL]: Cache-Bank Conflict / PortSmash SMT Port-Contention Guard. |
| `C1193` | `c1193_oidc_at_hash_omission.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1193 [MODEL]: OpenID Connect Core 1.0 Sec 3.1.3.6 at_hash Access-Token Binding Guard. |
| `C1194` | `c1194_sigstore_rekor_timestamp_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1194 [MODEL]: Sigstore/Rekor Inclusion-Proof IntegratedTime Window Check. |
| `C1195` | `c1195_tuf_freeze_mix_and_match.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1195 [MODEL]: TUF Freeze & Mix-and-Match Metadata Version Guard. |
| `C1196` | `c1196_mcp_a2a_capability_escalation.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1196 [MODEL]: MCP/A2A Cross-Agent Capability Escalation Guard (750th Milestone). |
| `C1197` | `c1197_privacypass_unlinkability_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1197 [MODEL]: Privacy Pass (RFC 9578) Key-Rotation & Unlinkability Guard. |
| `C1198` | `c1198_ohttp_encap_replay_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1198 [MODEL]: Oblivious HTTP (RFC 9458) Gateway HPKE Encapsulated-Key Replay Guard. |
| `C1199` | `c1199_zkml_quantization_wraparound_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1199 [MODEL]: zkML Fixed-Point Quantization Wraparound & Range-Check Guard. |
| `C1200` | `c1200_cross_chain_bridge_finality_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1200 [MODEL]: Cross-Chain Bridge Finality & Source-Chain-ID Domain Guard. |
| `C1201` | `c1201_passkey_attestation_ca_pinning_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1201 [MODEL]: Passkey / FIDO2 MDS Attestation Root-CA & AAGUID Policy Guard. |
| `C1202` | `c1202_agentic_tool_delegation_attenuation_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1202 [MODEL]: Agentic MCP/A2A Capability-Token Attenuation Guard. |
| `C1203` | `c1203_sev_snp_tdx_attestation_nonce_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1203 [MODEL]: SEV-SNP / TDX Attestation Report-Data Nonce Freshness Guard. |
| `C1204` | `c1204_tpm2_quote_replay_nonce_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1204 [MODEL]: TPM 2.0 Quote Replay & PCR Digest Binding Guard. |
| `C1205` | `c1205_tee_model_weight_integrity_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1205 [MODEL]: Confidential AI TEE-Bound Model-Weight Integrity Guard. |
| `C1206` | `c1206_openid4vp_nonce_aud_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1206 [MODEL]: OpenID4VP Verifiable Presentation `nonce` & `aud` Replay Guard. |
| `C1207` | `c1207_arm_cca_realm_token_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1207 [MODEL]: Arm CCA / Realm `COSE_Sign1` Attestation Challenge & RIM/REM Guard. |
| `C1208` | `c1208_cxl3_ide_iv_monotonic_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1208 [MODEL]: CXL 3.0 IDE Link-Encryption Key-Refresh & IV-Monotonicity Guard. |
| `C1209` | `c1209_webauthn_prf_extension_domain_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1209 [MODEL]: WebAuthn PRF Extension Key-Separation & RP-ID Domain Guard. |
| `C1210` | `c1210_oidc_backchannel_logout_jti_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1210 [MODEL]: OIDC Back-Channel Logout Token `events` & `jti` Replay Guard. |
| `C1211` | `c1211_cosign_bundle_rekor_set_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1211 [MODEL]: Sigstore Cosign Bundle Rekor SET & Inclusion-Proof Guard. |
| `C1212` | `c1212_kms_envelope_key_version_pin_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1212 [MODEL]: Cloud KMS Envelope DEK Key-Version Pinning & Context Guard. |
| `C1213` | `c1213_intel_tdx_mrtd_rtmr_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1213 [MODEL]: Intel TDX MRTD / RTMR Quote-Measurement Pinning Guard. |
| `C1214` | `c1214_riscv_pmp_enclave_isolation_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1214 [MODEL]: RISC-V Keystone / PMP Enclave Physical-Memory Isolation Guard. |
| `C1215` | `c1215_pcie6_flit_ide_replay_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1215 [MODEL]: PCIe 6.0 Flit-Mode IDE Link-Stream Anti-Replay Guard. |
| `C1216` | `c1216_zkml_onnx_op_completeness_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1216 [MODEL]: zkML ONNX Operator-Constraint Completeness Guard. |
| `C1217` | `c1217_dpsgd_renyi_budget_accountant_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1217 [MODEL]: DP-SGD Renyi Differential Privacy (RDP) Budget Accountant Guard. |
| `C1218` | `c1218_fl_secagg_dropout_mask_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1218 [MODEL]: Federated Learning Secure-Aggregation Dropout-Mask Threshold Guard. |
| `C1219` | `c1219_intent_fill_proof_replay_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1219 [MODEL]: Cross-Chain Intent/Solver Fill-Proof Replay Guard. |
| `C1220` | `c1220_downfall_gds_avx_gather_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1220 [MODEL]: Downfall / GDS AVX-Gather Stale-Register Microcode Mitigation Guard. |
| `C1221` | `c1221_spectre_v2_retbleed_ibpb_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1221 [MODEL]: Spectre-v2 / Retbleed IBPB & eIBRS Branch-Target Isolation Guard. |
| `C1222` | `c1222_zenbleed_inception_ret_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1222 [MODEL]: Zenbleed / Inception Speculative Return-Stack Buffer (RSB) Guard. |
| `C1223` | `c1223_spiffe_spire_svid_domain_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1223 [MODEL]: SPIFFE / SPIRE SVID Workload-Identity Trust-Domain Pinning Guard. |
| `C1224` | `c1224_slsa_v1_provenance_builder_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1224 [MODEL]: SLSA v1.0 Provenance Builder-ID & Artifact-Digest Verification Guard. |
| `C1225` | `c1225_aws_nitro_enclave_pcr_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1225 [MODEL]: AWS Nitro Enclave PCR0 / PCR8 Attestation Pinning Guard. |
| `C1226` | `c1226_fido2_cross_origin_iframe_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1226 [MODEL]: FIDO2 / WebAuthn Cross-Origin Iframe `crossOrigin` & Origin Guard. |
| `C1227` | `c1227_sealed_sender_cert_expiry_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1227 [MODEL]: Signal Sealed-Sender Certificate Expiry & Trust-Root Guard. |
| `C1228` | `c1228_confidential_space_oidc_hwmodel_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1228 [MODEL]: Confidential Space OIDC `hwmodel` & `swname` Attestation Guard. |
| `C1229` | `c1229_tpm2_nv_monotonic_counter_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1229 [MODEL]: TPM 2.0 `NV_WriteLock` Monotonic Rollback-Counter Guard. |
| `C1230` | `c1230_agentic_mcp_tool_schema_pin_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1230 [MODEL]: Agentic MCP Tool-Schema Integrity & Rug-Pull Pinning Guard. |
| `C1231` | `c1231_l1_to_l2_message_nonce_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1231 [MODEL]: Cross-Rollup L1-to-L2 Message-Nonce Monotonicity Guard. |
| `C1232` | `c1232_fulcio_oidc_issuer_subject_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1232 [MODEL]: Sigstore Fulcio OIDC `issuer` & `subject` SAN Pinning Guard. |
| `C1233` | `c1233_cosign_keyless_rekor_bundle_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1233 [MODEL]: Cosign Keyless Bundle Verification (OIDC + Rekor + Artifact Digest). |
| `C1234` | `c1234_sev_snp_policy_debug_vmpl_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1234 [MODEL]: AMD SEV-SNP `SNP_REPORT` `POLICY.DEBUG == 0` & `VMPL == 0` Guard. |
| `C1235` | `c1235_sgx_mrsigner_isvsvn_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1235 [MODEL]: Intel SGX `MRSIGNER` & `ISVSVN` Minimum-Version Guard. |
| `C1236` | `c1236_puf_helper_data_mac_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1236 [MODEL]: Hardware PUF Helper-Data Fuzzy-Extractor MAC Integrity Guard. |
| `C1237` | `c1237_http_msg_sig_rfc9421_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1237 [MODEL]: HTTP Message Signatures (RFC 9421) Covered-Component Guard. |
| `C1238` | `c1238_oauth21_par_request_uri_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1238 [MODEL]: OAuth 2.1 PAR (RFC 9126) `request_uri` Single-Use & Client-Binding Guard. |
| `C1239` | `c1239_acme_key_authorization_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1239 [MODEL]: ACME (RFC 8555) `keyAuthorization` Token-Binding Guard. |
| `C1240` | `c1240_sigstore_sbom_digest_pin_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1240 [MODEL]: Sigstore SBOM Attestation Digest-Pinning Guard. |
| `C1241` | `c1241_tuf_delegation_path_glob_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1241 [MODEL]: TUF Delegation Path-Pattern & Threshold-Role Guard. |
| `C1242` | `c1242_eip712_verifying_contract_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1242 [MODEL]: EIP-712 `verifyingContract` Domain-Separator Binding Guard. |
| `C1243` | `c1243_federated_learning_krum_byzantine_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1243 [MODEL]: Federated Learning Byzantine-Robust Median Aggregation Guard. |
| `C1244` | `c1244_sgx_epid_dcap_tcb_status_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1244 [MODEL]: Intel SGX DCAP Quote `TCB_STATUS` Up-to-Date Policy Guard. |
| `C1245` | `c1245_sev_snp_guest_vmsa_digest_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1245 [MODEL]: AMD SEV-SNP Guest `MEASUREMENT` & `VMSA` Launch-Digest Guard. |
| `C1246` | `c1246_evm_precompile_oog_silent_fail.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1246: EVM precompile out-of-gas (OOG) silent failure attack. |
| `C1247` | `c1247_mcp_tool_poisoning_rug_pull.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1247: MCP tool-poisoning rug-pull manifest hash mismatch attack. |
| `C1248` | `c1248_model_weight_pickle_rce.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1248: Model weight pickle RCE vs HMAC-verified SafeTensors header. |
| `C1249` | `c1249_spectre_rsb_underflow.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1249: Spectre-RSB underflow speculative return-target hijacking attack. |
| `C1250` | `c1250_cors_null_origin_credentials_leak.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1250: CORS Origin: null with Allow-Credentials leak attack. |
| `C1251` | `c1251_gha_pull_request_target_artifact.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1251: GitHub Actions pull_request_target untrusted checkout attack. |
| `C1252` | `c1252_x509_name_constraints_sct_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1252: X.509 NameConstraints SAN bypass attack. |
| `C1253` | `c1253_postmessage_origin_wildcard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1253: postMessage wildcard targetOrigin leak vs exact origin pinning. |
| `C1254` | `c1254_seccomp_toctou_pointer_race.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1254: Seccomp TOCTOU user-pointer race vs kernel-copied buffer guard. |
| `C1255` | `c1255_container_cgroup_release_agent_escape.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1255: Container cgroup release_agent escape vs CAP_SYS_ADMIN drop guard. |
| `C1256` | `c1256_hls_ext_x_key_ssrf.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1256: HLS #EXT-X-KEY URI SSRF attack and scheme/host guard. |
| `C1257` | `c1257_polyglot_png_zip_confusion.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1257: Polyglot PNG+ZIP parser confusion attack. |
| `C1258` | `c1258_trojan_source_bidi_override.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1258: Trojan Source Unicode BiDi override (U+202E) attack. |
| `C1259` | `c1259_http2_continuation_flood.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1259: HTTP/2 CONTINUATION flood DoS attack and frame-limit guard. |
| `C1260` | `c1260_pte_bitflip_smep_smap.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1260: Page-table entry (PTE) U/S & NX bitflip SMEP/SMAP bypass attack. |
| `C1261` | `c1261_zip_slip_symlink_escape.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1261: Zip-Slip path traversal and symlink escape attack. |
| `C1262` | `c1262_dns_rebinding_ttl0_ssrf.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1262: DNS rebinding TTL=0 SSRF attack and IP-pinning guard. |
| `C1263` | `c1263_tcp_offpath_blind_rst_injection.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1263: TCP off-path blind RST injection vs RFC 5961 exact-SEQ + PRF ISN guard. |
| `C1264` | `c1264_thunderbolt_preboot_dma_evil_maid.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1264: Thunderbolt pre-boot DMA evil-maid attack vs IOMMU/DMAR guard. |
| `C1265` | `c1265_stlf_4k_aliasing_stall.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1265: Store-to-load forwarding (STLF) 4K-aliasing timing stall attack. |
| `C1266` | `c1266_riscv_mstatus_mprv_privilege_escalation.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1266: RISC-V mstatus.MPRV privilege-escalation guard. |
| `C1267` | `c1267_pcie_acs_p2p_iommu_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1267: PCIe ACS P2P IOMMU bypass attack and ACS enforcement guard. |
| `C1268` | `c1268_http_cl_te_request_smuggling.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1268: HTTP CL.TE request smuggling attack and RFC 9112 rejection guard. |
| `C1269` | `c1269_ssrf_ipv6_mapped_loopback_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1269: SSRF IPv6-mapped IPv4 loopback (::ffff:127.0.0.1) bypass attack. |
| `C1270` | `c1270_evm_create2_metamorphic_swap.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1270: EVM CREATE2 metamorphic contract swap attack. |
| `C1271` | `c1271_int_min_abs_signedness_overflow.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1271: INT_MIN abs(-2^31) signedness overflow attack. |
| `C1272` | `c1272_yaml_python_object_deser_rce.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1272: YAML !!python/object/apply deserialization RCE attack. |
| `C1273` | `c1273_unicode_nfkc_kelvin_auth_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1273: Unicode NFKC Kelvin sign (U+212A) auth/allowlist bypass attack. |
| `C1274` | `c1274_avx512_frequency_throttling_leak.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1274: AVX-512 frequency-throttling power/timing leak attack. |
| `C1275` | `c1275_portsmash_btb_smt_contention.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1275: PortSmash SMT execution-port contention side-channel attack. |
| `C1276` | `c1276_stride_prefetcher_secret_leak.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1276: Stride prefetcher secret-dependent memory-access leak attack. |
| `C1277` | `c1277_tpm2_s3_sleep_pcr_reset.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1277: TPM 2.0 S3 sleep PCR reset/replay attack vs PCR-sealed policy. |
| `C1278` | `c1278_http2_h2c_cleartext_smuggling.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1278: HTTP/2 h2c cleartext upgrade smuggling attack. |
| `C1279` | `c1279_websocket_cswsh_origin_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1279: WebSocket Cross-Site WebSocket Hijacking (CSWSH) origin guard. |
| `C1280` | `c1280_tomcat_semicolon_path_norm_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1280: Tomcat semicolon (;) path-normalization bypass attack. |
| `C1281` | `c1281_evm_tx_origin_phishing.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1281: EVM tx.origin phishing attack vs msg.sender authorization guard. |
| `C1282` | `c1282_npm_postinstall_build_hook_rce.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1282: npm postinstall build-hook RCE vs --ignore-scripts + SHA-256 guard. |
| `C1283` | `c1283_redos_catastrophic_backtracking.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1283: ReDoS catastrophic backtracking vs linear-time regex guard. |
| `C1284` | `c1284_tmp_symlink_o_creat_race.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1284: /tmp symlink O_CREAT race vs O_CREAT \| O_EXCL \| O_NOFOLLOW guard. |
| `C1285` | `c1285_spectre_bti_btb_history.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1285: Spectre-BTI (v2) Branch Target Buffer (BTB) poisoning attack. |
| `C1286` | `c1286_x509_ca_chain_verify.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1286: 2-Level X.509 v3 Root CA -> Leaf Ed25519 Certificate Chain Verification |
| `C1287` | `c1287_bip32_nonhardened_key_escalation.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1287: BIP-32 HD Wallet Non-Hardened Child Private-Key Escalation to Master Key |
| `C1288` | `c1288_cross_chain_replay_eip155.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1288: Cross-Chain Transaction Signature Replay vs. EIP-155 Chain-ID Domain Binding |
| `C1289` | `c1289_oauth2_pkce_code_interception.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1289: OAuth 2.0 / OIDC Missing PKCE `code_verifier` Code-Interception Attack |
| `C1290` | `c1290_enclave_attestation_replay.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1290: Hardware Enclave Remote-Attestation Quote Replay vs. Fresh Nonce Binding |
| `C1291` | `c1291_jwt_kid_path_traversal.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1291: JWT `kid` Path-Traversal Empty-Key (`/dev/null`) HMAC Forgery |
| `C1292` | `c1292_dnssec_nsec_zone_walking.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1292: DNSSEC NSEC Cleartext Zone-Walking Enumeration vs. NSEC3 Salted Hashes |
| `C1293` | `c1293_jwt_jwk_header_injection.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1293: JWT Embedded `jwk` Header Self-Signed Key Injection (CVE-2018-0114) |
| `C1294` | `c1294_kerberos_asrep_roasting.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1294: Kerberos AS-REP Roasting (Pre-Auth Disabled) vs. Pre-Auth + High-Entropy Key |
| `C1295` | `c1295_multisig_duplicate_signer_quorum.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1295: Multisig / Threshold Quorum Duplicate-Signer Bypass vs. Unique-Signer Set |
| `C1296` | `c1296_merkle_unpinned_root_forgery.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1296: Merkle Inclusion Proof Unpinned Self-Signed Root Forgery vs. Pinned Root |
| `C1297` | `c1297_export_key_truncation_bruteforce.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1297: Export-Grade Symmetric Key-Length Truncation (12-Bit Key vs. 128-Bit AES) |
| `C1298` | `c1298_webauthn_fido2_missing_rp_id_hash_phishing.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1298: WebAuthn / FIDO2 Missing `rpIdHash` Verification Phishing |
| `C1299` | `c1299_tpm_ek_ak_missing_aik_quote_nonce_replay.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1299: TPM 2.0 Remote Attestation Quote Missing Nonce Replay |
| `C1300` | `c1300_saml_xml_signature_wrapping_xsw.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1300: SAML / XML-DSig Signature Wrapping (XSW) Reference-ID Confusion |
| `C1301` | `c1301_kerberos_asrep_roasting_preauth_disabled.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1301: Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) Offline Cracking |
| `C1302` | `c1302_dnssec_nsec_zone_walking.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1302: DNSSEC `NSEC` Zone-Walking Enumeration vs. `NSEC3` Salted Hashing |
| `C1303` | `c1303_bip32_nonhardened_parent_key_recovery.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1303: BIP-32 HD Wallet Non-Hardened Child-to-Parent Key Recovery |
| `C1304` | `c1304_acme_http01_missing_key_auth_thumbprint.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1304: ACME (RFC 8555) HTTP-01 Missing JWK Thumbprint Binding |
| `C1305` | `c1305_age_stanza_file_key_reuse_cross_file.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1305: Hybrid File-Encryption (`age`-Style) File-Key Reuse |
| `C1306` | `c1306_webauthn_signcount_rollback_clone.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1306: WebAuthn / Passkey Clone-Detector `signCount` Rollback |
| `C1307` | `c1307_ntlm_relay_missing_mic_channel_binding.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1307: NTLM Relay Without TLS Channel-Binding Token (CBT) / MIC |
| `C1308` | `c1308_zip_crc32_known_plaintext_key_recovery.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1308: Legacy PKZIP Known-Plaintext 96-bit Key-State Inversion |
| `C1309` | `c1309_jwt_kid_sql_injection_key_confusion.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1309: JWT `kid` Header Path-Traversal / SQLi Key Confusion |
| `C1310` | `c1310_ocsp_stapling_expired_response_replay.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1310: OCSP Stapling Expired nextUpdate Revoked-Cert Replay |
| `C1311` | `c1311_tuf_mix_and_match_snapshot_mismatch.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1311: TUF Mix-and-Match Attack Without Snapshot Metadata Binding |
| `C1312` | `c1312_slsa_provenance_unpinned_builder_id.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1312: SLSA Build Provenance Unpinned builder.id Spoofing |
| `C1313` | `c1313_cosign_keyless_missing_oidc_issuer_pin.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1313: Keyless Cosign Missing OIDC Issuer & Subject Pinning |
| `C1314` | `c1314_sgx_enclave_missing_mrenclave_check.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1314: TEE / SGX Remote Attestation Missing MRENCLAVE Pinning |
| `C1315` | `c1315_amd_sev_snp_missing_tcb_version_check.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1315: AMD SEV-SNP Attestation Missing Minimum TCB_VERSION Check |
| `C1316` | `c1316_wpa2_krack_ptk_nonce_reinstall_zero.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1316: WPA2 KRACK Key Reinstallation Attack (PTK Nonce Reset PN=0) |
| `C1317` | `c1317_zcash_sapling_diversified_base_check.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1317: Zcash Sapling Diversified Generator Non-Identity Check |
| `C1318` | `c1318_eip712_missing_chainid_cross_chain_replay.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1318: EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay |
| `C1319` | `c1319_federated_learning_gradient_inversion_dlg.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1319: Federated Learning Deep Leakage from Gradients (Single-Batch Inversion) |
| `C1320` | `c1320_spectre_v1_bounds_check_bypass_mask.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1320: Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking |
| `C1321` | `c1321_x509_name_constraints_san_cn_bypass.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1321: X.509 Name Constraints Bypass via CN-Only / SAN Confusion |
| `C1322` | `c1322_auth_webauthn_fido2_rpid_origin_confusion.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1322: WebAuthn / FIDO2 Missing `rpIdHash` & `origin` Verification Bypass |
| `C1323` | `c1323_hw_tee_sgx_sev_attestation_quote_replay.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1323: TEE (SGX/TDX/SEV-SNP) Attestation Quote Replay Without Fresh Nonce |
| `C1324` | `c1324_cloud_kms_envelope_confused_deputy_aad.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1324: Cloud KMS Envelope Encryption Confused-Deputy Without `EncryptionContext` |
| `C1325` | `c1325_auth_saml_xml_signature_wrapping_xsw.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1325: SAML 2.0 XML Signature Wrapping (XSW) Assertion-Identity Confusion |
| `C1326` | `c1326_provenance_c2pa_metadata_stripping_rebinding.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1326: C2PA Cryptographic Media Provenance Stripping & Asset-Hash Rebinding |
| `C1327` | `c1327_webauthn_uv_rpid.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1327 [MODEL]: WebAuthn Level 2 Sec 6.1 Binary authenticatorData UV Flag & RP-ID Guard. |
| `C1328` | `c1328_oauth2_dpop_token_binding.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1328 [MODEL]: OAuth2 DPoP (RFC 9449) Sender-Constrained Proof Verification & Binding. |
| `C1329` | `c1329_ecc_em_template.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1329: ECC EM Multivariate Gaussian Template Attack & Coron Scalar Blinding Control. |
| `C1330` | `c1330_saml_xsw_comment_splitting.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1330 [MODEL]: SAML 2.0 XML Comment-Truncation (CVE-2017-11427) Canonicalization Guard. |
| `C1331` | `c1331_confidential_gpu_pcie_dma_guard.py` | `web3_supply_ai` | `model` | `library` | `published_constant` | C1331 [MODEL]: Confidential GPU (CC-On PCIe) Bounce-Buffer DMA Anti-Replay Guard. |
| `C1332` | `c1332_confidential_ai_kv_cache_isolation.py` | `web3_supply_ai` | `model` | `library` | `published_constant` | C1332 [MODEL]: Confidential AI KV-Cache Multi-Tenant Enclave Isolation Guard. |
| `C1333` | `c1333_ethereum_ecrecover_nonzero_guard.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1333: Ethereum ecrecover secp256k1 ECDSA verification and zero-address guard. |
| `C1334` | `c1334_erc2612_permit_deadline_nonce_guard.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1334: ERC-2612 EIP-712 Permit digest, ECDSA verification, nonce, and deadline. |
| `C1335` | `c1335_sigstore_tlog_checkpoint_cosig_guard.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1335: Sigstore transparency log checkpoint Ed25519 cosignature verification. |
| `C1336` | `c1336_intel_tdx_tdreport_mrtd_rtmr_guard.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1336: Intel TDX TDREPORT MRTD/RTMR measurement and Ed25519 quote verification. |
| `C1337` | `c1337_riscv_pmp_lock_tor_bypass_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1337: RISC-V PMP lock-bit and TOR/NAPOT range-matching enforcement. |
| `C1338` | `c1338_optimistic_bridge_challenge_window_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1338: Optimistic bridge Merkle inclusion proof and challenge-window guard. |
| `C1339` | `c1339_ai_agent_capability_token_guard.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1339: AI agent capability token with HMAC-SHA256 caveat attenuation. |
| `C1340` | `c1340_webauthn_backup_signcount_guard.py` | `web3_supply_ai` | `model` | `library` | `self_check` | C1340: WebAuthn P-256 assertion verification and signCount monotonicity guard. |
| `C1341` | `c1341_spectre_v1_bounds_bypass_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1341: Spectre-v1 bounds-bypass speculative cache side-channel attack. |
| `C1342` | `c1342_slsa_materials_substitution_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1342: SLSA Provenance Materials / Subject Digest Substitution Attack |
| `C1343` | `c1343_saml_xsw_wrapping_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1343: SAML XML Signature Wrapping (XSW) assertion-binding attack. |
| `C1344` | `c1344_oauth_redirect_open_redirect_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1344: OAuth redirect_uri prefix-match open-redirect attack. |
| `C1345` | `c1345_pcie_ide_replay_rollback_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1345: PCIe IDE TLP replay/rollback attack with AES-GCM counter guard. |
| `C1346` | `c1346_sev_tdx_host_rollback_attack.py` | `web3_supply_ai` | `attack` | `library` | `published_constant` | C1346: SEV-SNP / TDX host rollback attack with AES-GCM and monotonic counter. |
| `C1347` | `c1347_arm_cca_realm_token_substitution_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1347: ARM CCA Realm attestation token substitution attack. |
| `C1348` | `c1348_rag_indirect_prompt_injection_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1348: RAG indirect prompt injection trust-boundary HMAC guard. |
| `C1349` | `c1349_oidc_id_token_nonce_omission_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1349: OIDC id_token nonce omission replay attack. |
| `C1350` | `c1350_webauthn_rpid_hash_subdomain_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1350: WebAuthn rpIdHash subdomain mismatch attack. |
| `C1351` | `c1351_imdsv1_ssrf_token_exfil_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1351: AWS IMDSv1 SSRF credential exfiltration vs IMDSv2 session-token guard. |
| `C1352` | `c1352_dnssec_ds_chain_stripping_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1352: DNSSEC DS delegation-chain stripping attack. |
| `C1353` | `c1353_deterministic_db_frequency_leak_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1353: Deterministic DB encryption frequency leakage vs randomized AES-GCM. |
| `C1354` | `c1354_dependency_confusion_registry_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1354: Dependency confusion public-registry hijack attack. |
| `C1355` | `c1355_mutable_git_tag_hijack_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1355: Mutable Git tag hijack vs immutable commit OID pinning. |
| `C1356` | `c1356_c2pa_hard_binding_hash_mismatch_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1356: C2PA hard-binding asset hash mismatch attack. |
| `C1357` | `c1357_ntp_clock_stepback_replay_attack.py` | `web3_supply_ai` | `attack` | `library` | `published_constant` | C1357: NTP clock step-back replay attack vs NTS AEAD + monotonicity guard. |
| `C1358` | `c1358_cold_boot_dram_remanence_attack.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1358: Cold-Boot DRAM Remanence Key-Schedule Recovery Attack |
| `C1359` | `c1359_oauth2_dpop_ath_omission_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1359: OAuth 2.0 DPoP (RFC 9449) ath access-token hash omission + vector. |
| `C1360` | `c1360_spi_flash_xip_toctou_swap_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1360: SPI flash XIP TOCTOU swap attack vs SRAM copy-then-verify guard. |
| `C1361` | `c1361_webauthn_rpid_relay.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1361: WebAuthn / Passkey Missing `rpIdHash` & `origin` Phishing Relay Attack |
| `C1362` | `c1362_merkle_leaf_node_confusion.py` | `web3_supply_ai` | `attack` | `self-built` | `self_check` | C1362: Merkle Tree Internal-Node / Leaf Domain-Confusion Second-Preimage Forgery |
| `C1363` | `c1363_saml_xsw_signature_wrapping.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1363: SAML XML Signature Wrapping (XSW) — Signed-Element Detachment Bypass |
| `C1364` | `c1364_x509_basic_constraints_ca_false.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1364: X.509 Certificate Chain `BasicConstraints(CA:FALSE)` Leaf-as-CA Bypass |
| `C1365` | `c1365_jwt_jku_untrusted_jwks_ssrf_forgery.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1365: JWT `jku` Untrusted JWKS SSRF & RS256 Key-Substitution Forgery |
| `C1366` | `c1366_sigstore_fulcio_rekor_missing_inclusion.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1366: Sigstore Fulcio/Rekor Missing Transparency-Log Inclusion Proof |
| `C1367` | `c1367_tuf_freeze_attack_missing_timestamp_exp.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1367: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry |
| `C1368` | `c1368_lora_adapter_sleeper_backdoor_attack.py` | `web3_supply_ai` | `attack` | `library` | `self_check` | C1368: LoRA adapter sleeper backdoor vs Ed25519 weight-hash + norm guard. |
| `C1369` | `c1369_rowhammer_bitflip_key_fault.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1369 [MODEL]: Rowhammer Bit-Flip Fault on Key Schedule (CRC/MAC Integrity). |
| `C1370` | `c1370_mcp_sampling_elicitation_exfil.py` | `web3_supply_ai` | `model` | `self-built` | `self_check` | C1370: MCP sampling/elicitation prompt exfiltration guard. |
| `C1371` | `c1371_frodokem_reconciliation_oracle.py` | `general` | `model` | `self-built` | `self_check` | C1371: FrodoKEM Reconciliation Failure / Decryption-Failure Oracle Attack |
| `C1372` | `c1372_pq_vrf_unverified_proof.py` | `general` | `model` | `self-built` | `self_check` | C1372: PQ-VRF Unverified Proof Output-Equivocation Attack |
| `C1373` | `c1373_threshold_mldsa_abort_bias.py` | `general` | `attack` | `library` | `self_check` | C1373: ML-DSA-44 Signature Malleability / Abort-Bias Attack (dilithium-py) |
| `C1374` | `c1374_sparse_lpn_linearization.py` | `general` | `model` | `self-built` | `self_check` | C1374: Sparse-LPN Low-Weight Parity Linearization Attack |
| `C1375` | `c1375_bitcoin_hybrid_shrincs_bypass.py` | `general` | `model` | `self-built` | `self_check` | C1375: Bitcoin Hybrid P-521 + SHRINCS Single-Leg Spend Bypass |
| `C1376` | `c1376_pq_zcash_nullifier_linkability.py` | `general` | `model` | `self-built` | `self_check` | C1376: PQ-Zcash Shielded Nullifier Cross-Pool Linkability Attack |
| `C1377` | `c1377_hash_based_ppss_share_forgery.py` | `general` | `model` | `self-built` | `self_check` | C1377: Hash-Based PPSS Share Forgery Attack |
| `C1378` | `c1378_threshold_mpcith_view_equivocation.py` | `general` | `model` | `self-built` | `self_check` | C1378: Threshold MPC-in-the-Head View Equivocation Attack |
| `C1379` | `c1379_fast_hash_to_group_non_ct_swu.py` | `general` | `model` | `self-built` | `self_check` | C1379: Fast P-384/P-521 Hash-to-Group Non-CT Try-and-Increment Timing Leak |
| `C1380` | `c1380_uov_oil_subspace_linearization.py` | `general` | `model` | `self-built` | `self_check` | C1380: UOV Oil-Subspace Linearization Key-Recovery Attack |
<!-- END GENERATED REGISTRY INDEX -->
