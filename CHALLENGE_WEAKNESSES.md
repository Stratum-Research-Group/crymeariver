# Cryptographic Weaknesses & Remediations (`C14`–`C24` & NIST Seeds)

| ID | Weakness | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| `C14` | RSA Common Modulus | Encrypting the same $m$ under $(N, e_1)$ and $(N, e_2)$ with $\gcd(e_1, e_2)=1$ | Never share $N$ across keypairs; always use **RSA-OAEP** |
| `C15` | Smooth-Order Discrete Log | $p-1$ factors into small primes (Pohlig-Hellman + BSGS) | Use safe primes ($p = 2q + 1$) or prime-order curves |
| `C16` | Invalid-Curve ECDH | Server skips point-on-curve validation ($y^2 \equiv x^3 + ax + b \pmod p$) | Validate point-on-curve & subgroup order, or use **X25519** |
| `C17` | AES-GCM Nonce Reuse | Reusing a 96-bit nonce leaks $H \in \text{GF}(2^{128})$ and allows tag forgery | Never reuse nonces; use **AES-GCM-SIV** or CSPRNG/counter |
| `C18` | AES-CBC Padding Oracle | Decryption leaks PKCS#7 padding validity | Use AEAD (**AES-GCM** / **ChaCha20-Poly1305**) or Encrypt-then-MAC |
| `C19` | Fermat Close-Prime RSA | $\|p - q\| < N^{0.25}$ allows $O(1)$ factorization | Sample $p, q$ independently via CSPRNG |
| `C20` | Franklin-Reiter ($e=3$) | Related messages $m$ and $m + \Delta$ under $e=3$ | Use **RSA-OAEP** and $e = 65537$ |
| `C21` | MT19937 State Cloning | Non-cryptographic PRNG (`random.Random`) is invertible from 624 outputs | Use `secrets` / `os.urandom` |
| `C22` | SHA-256 Length Extension | Merkle-Damgård `H(key \|\| msg)` allows appending data without `key` | Use **HMAC-SHA256** or **SHA-3 / KMAC** |
| `C23` | $e=3$ Signature Forgery | Lax PKCS#1 v1.5 verifier ignores trailing bytes | Use **RSA-PSS** or strict PKCS#1 v1.5 parsing + $e = 65537$ |
| `C24` | Low-Noise LWE | Small dimension/noise ($n \le 40, \sigma=1$) falls to BKZ-20 | Use standardized **ML-KEM** ($n \ge 512$, module-LWE) |
| NIST Seeds | Unverifiable Curve Seeds | SHA-1 preimages of P-192..P-521 seeds are undisclosed | Prefer **Curve25519 / Ed25519** or **Brainpool** |

## Formal-Proof Cross-References (`Stratum-Research-Group/0.LeanMathlibs_proofed`)
- **`C24` (LWE Primal BKZ + Dual Attack):** `formal-math/lattices/PaperDefs/P03.lean` (converse of the dual attack and quantum SIVP/LWE equivalence at small noise rates) and `P01.lean` (asymptotic quasi-polynomial quantum Module-LWE, explicitly not practical for concrete ML-KEM/ML-DSA parameters).
- **`C29` (Cayley Tensor-Cell Qubit Simulator):**
  - `SRG/CayleyUnitarityProof.lean` & `CayleyNormPreservation.lean`: $\det(R)=+1$ and norm preservation for rational Cayley maps $R=(I-\Omega)(I+\Omega)^{-1}$.
  - `SRG/IMF/HardwareFusedDequantSpec.lean` & `LeechLatticeSpec.lean`: 240 E8 Gosset minimal roots ($\|v\|^2=2$), 196,560 24D Leech minimal roots (`759*128 + 24*2*2048 + 276*4`), and fused scale distributivity (`scale * (x · root) = (scale * x) · root`).
  - `SRG/IMF/FixedPointQuantizationSpec.lean`: `Q8.8` (`scale=256`) cascaded drift horizon bound (`drift <= max_steps`).

## Formal-Proof Cross-References (`google-deepmind/formal-papers` / `PaperLib`)
- **`C4` / `C12`:** `PaperLib/NumberTheory/ContinuedFractions`, `DiophantineApproximation`, `Farey`.
- **`C5` / `C7` / `C24` / `C26` / `C28`:** `PaperLib/NumberTheory/GeometryOfNumbers/` (`LLLReduction.lean`, `LLLApprox.lean`, `BabaiBasis.lean`, `BanaszczykTransference.lean`, `OrthogonalityDefect.lean`, `SymplecticLattice.lean`).
- **`C13`:** `PaperLib/NumberTheory/TwoPowerCyclotomic`.
- **`C29`:** `PaperLib/LinearAlgebra/QuantumInformation/` (`CliffordStabilizer.lean`, `CliffordGroup.lean`, `BlockEncoding.lean`, `LinearCombinationUnitaries.lean`) — 64-qubit Clifford GHZ stabilizer tableau simulated in polynomial time (`P`) alongside 12-qubit non-Clifford Cayley tensor-cell Grover.

## Protocol, PRNG & Threshold Weaknesses (`C41`–`C48`)
- **`C41` (Weak-PRNG RSA):** Colliding PRNG seeds produce shared prime factors factored in $O(1)$ via $\gcd(N_1, N_2)$. Mitigation: OS CSPRNG (`os.urandom`).
- **`C42` (AES-ECB):** Deterministic block cipher leaks identical 16-byte blocks (IND-CPA failure). Mitigation: randomized IV/nonce modes (AES-GCM, ChaCha20-Poly1305).
- **`C43` (HMAC Timing):** Early-exit byte comparison leaks prefix match length (`7.50x`). Mitigation: constant-time `hmac.compare_digest`.
- **`C44` (Shamir + Feldman VSS):** Corrupted shares silently corrupt Lagrange reconstruction without commitments. Mitigation: Feldman VSS homomorphic commitments.
- **`C45` (ChaCha20-Poly1305 Nonce Reuse):** Reusing a 96-bit nonce exposes Poly1305 key $(r, s) \pmod{2^{130}-5}$, enabling universal tag forgery. Mitigation: unique per-message nonces (or XChaCha20-Poly1305).
- **`C46` (RSA Blinding):** Deterministic modular exponentiation leaks timing/power traces. Mitigation: multiplicative blinding $c' = c \cdot r^e \bmod N$.
- **`C47` (Schnorr Nonce Reuse & Rogue-Key):** Reused $k$ leaks $x$ directly; naive key addition $P_1 + P_2$ allows rogue-key cancellation. Mitigation: RFC 6979 / hedged nonces + Proof-of-Possession / MuSig2.
- **`C48` (X25519 Small-Order Torsion):** Low-order Curve25519 points collapse shared secrets to all-zero. Mitigation: RFC 7748 all-zero shared-secret rejection.

## Protocol & Key-Derivation Weaknesses (`C49`–`C52`)
- **`C49` (Merkle Second-Preimage):** Without domain separation, an internal node's concatenated child hashes can be presented as a forged leaf. Mitigation: RFC 6962 `0x00` (leaf) / `0x01` (internal) prefixing.
- **`C50` (JWT Key Confusion):** Trusting untrusted header `alg` allows `alg: none` bypass and RS256-to-HS256 signing with the server's public PEM. Mitigation: strict server-side algorithm allowlist.
- **`C51` (Unauthenticated DH MitM):** Ephemeral DH without identity authentication allows active key substitution. Mitigation: sign ephemeral keys with a long-term identity key (ECDHE + ECDSA/Ed25519).
- **`C52` (HKDF Domain Separation):** Omitting `info` context causes cross-protocol key reuse collisions. Mitigation: unique protocol/purpose `info` labels.

## Native Kernels, Stream Ciphers & Constant-Time Controls (`C53`–`C60`)
- **`C53` (Native C++20 CRT Fault Guard):** Verifies `c_rsa_crt_decrypt_verified` rejects `100/100` faulted decryptions (`0` leaks) and verifies `c_batch_pow_mod64_omp`.
- **`C54` (AES-GCM Non-96-bit IV):** Non-96-bit IVs route through GHASH $J_0$ derivation; strict 96-bit IV enforcement eliminates GHASH-IV collisions.
- **`C55` (Textbook RSA Homomorphism):** Unpadded RSA is multiplicatively homomorphic ($s(m_1 m_2)=s(m_1)s(m_2)$). Mitigation: RSA-PSS.
- **`C56` (Shamir Biased Coefficients):** Narrow polynomial slopes leak secrets from $t-1$ shares. Mitigation: uniform full-field `secrets.randbelow(P)`.
- **`C57` (RSA-PSS vs PKCS#1 v1.5):** Randomized PSS salts eliminate deterministic signature correlation and lax-parser forgery.
- **`C58` (ChaCha20 Nonce Reuse):** Reusing a 128-bit counter/nonce turns ChaCha20 into a two-time pad. Mitigation: unique per-message nonces.
- **`C59` (Constant-Time C++20 S-Box):** Branchless 256-byte full-table scan (`c_sbox_ct_lookup`) eliminates secret-indexed cache-timing leaks.
- **`C60` (Ed25519 Context Separation):** RFC 8032 deterministic signing with explicit domain-separation context prefixes prevents cross-context replay.

## Constant-Time Primitives, Hybrid PQC & Misuse-Resistant AEAD (`C61`–`C68`)
- **`C61` / `C65` (Constant-Time C++20 `c_memcmp_ct` & `c_select_u64_ct`):** Branchless byte comparison and conditional selection eliminate secret-dependent branches and early-exit timing leaks.
- **`C62` (RSA-OAEP Manger `>= B` Oracle):** Distinguishing decryption errors that leak `m >= B` enables adaptive binary search plaintext recovery. Mitigation: uniform constant-time OAEP error handling.
- **`C63` (X25519 Clamping):** RFC 7748 scalar clamping enforces cofactor-8 divisibility and fixed 255-bit MSB length.
- **`C64` / `C67` (Hybrid PQC KEM & Signatures):** Combining X25519 + ML-KEM-768 (HKDF-SHA256) and Ed25519 + ML-DSA-65 preserves security if either classical or post-quantum primitive is broken.
- **`C66` (SIV Nonce-Misuse Resistance):** Deriving the IV synthetically via MAC over `(nonce || pt)` prevents two-time pad keystream recovery under nonce reuse.
- **`C68` (Wiener vs Boneh–Durfee Boundary):** Empirically confirms the $\delta=0.25$ continued-fraction limit vs the $\delta=0.292$ lattice boundary (`C26`).

## Special-Purpose Factoring, DLog & Constant-Time Swap (`C69`–`C76`)
- **`C69` (Pollard's Rho DLog):** $O(\sqrt{q})$ cycle-finding breaks small prime-order subgroups. Mitigation: $\ge 256$-bit prime-order groups.
- **`C70` (Birthday Collision):** Truncated $b$-bit hashes collide in $O(2^{b/2})$ evaluations. Mitigation: full 256-bit SHA-256/SHA-3.
- **`C71` (CBC-MAC Variable-Length Forgery):** Raw CBC-MAC is only secure for fixed-length messages. Mitigation: CMAC or HMAC-SHA256.
- **`C72` (RSA-CRT Leaked $d_p$):** Leaking $d_p = d \bmod (p-1)$ alone immediately factors $N$ via $\gcd(a^{e d_p - 1} - 1, N) = p$. Mitigation: protect all CRT components equally.
- **`C73` / `C74` / `C75` (Pollard $p-1$, Williams $p+1$, Lenstra ECM):** Primes with smooth $p-1$, smooth $p+1$, or small prime factors are factored rapidly. Mitigation: random full-size ($\ge 1024$-bit) primes.
- **`C76` (Constant-Time C++20 `c_ct_cswap_u64`):** Branchless XOR-mask conditional swap eliminates secret-dependent branches in Montgomery ladders.

## Suite-Wide PCA, Constant-Time Modular Arithmetic & Sponge Immunity (`C77`–`C84`)
- **`C77` (Suite-Wide PCA Telemetry):** SVD/PCA over `RESULTS.json` shows `PC1=0.294` vs shuffled control `0.232`, capturing structured runtime/control variance.
- **`C78` (Hastad Scaled-Message):** Known linear scaling $m_i = a_i m$ still reduces to $e=3$ CRT cube-root after dividing out $a_i^3 \bmod N_i$. Mitigation: RSA-OAEP.
- **`C79` (AES-GCM Multi-Block + AAD Forgery):** Once GHASH key $H$ is leaked via nonce reuse, arbitrary multi-block ciphertexts and modified AAD headers can be forged. Mitigation: unique nonces.
- **`C80` / `C81` (Constant-Time C++20 `c_add/sub/mul/inv_mod64_ct`):** Branchless modular arithmetic and Fermat inversion ($a^{p-2} \bmod p$) eliminate secret-dependent control flow.
- **`C82` (RSA Cross-Mode Confusion):** Reusing one RSA key for both decryption and raw signing allows a decryption oracle to forge signatures. Mitigation: strict key-usage separation.
- **`C83` (ElGamal Malleability & Nonce Reuse):** Textbook ElGamal is multiplicatively malleable and leaks $k$ on nonce reuse. Mitigation: hybrid CCA2 encryption + unique nonces.
- **`C84` (SHA3-256 Sponge Immunity):** Keccak's hidden capacity prevents Merkle–Damgård length-extension attacks (`0/20` forged).

## Homomorphic Malleability, Memory-Hard KDF & Constant-Time Comparisons (`C85`–`C88`)
- **`C85` (Paillier Additive Malleability):** Textbook Paillier allows forging $E(m_1 + m_2) = E(m_1) E(m_2) \bmod n^2$ without the private key. Mitigation: authenticate ciphertexts (HMAC/AEAD).
- **`C86` (RSA-CRT Fault vs Native Guard):** Unguarded CRT leaks $p$ in `100/100` faults; `c_rsa_crt_decrypt_verified` catches `100/100` (`0` leaks).
- **`C87` (Scrypt vs Unsalted SHA-256):** Unsalted SHA-256 is trivially precomputable; salted memory-hard `scrypt` defeats rainbow tables and GPU cracking.
- **`C88` (Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64`):** Branchless 64-bit equality and unsigned less-than comparisons verified across 10,000 random + 36 boundary pairs.

## Forward Secrecy, AEAD Integrity & Entropy Extraction (`C89`–`C94`)
- **`C89` (Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64`):** Branchless 64-bit zero/nonzero predicates verified across 10,000 random + 6 boundary inputs.
- **`C90` (RSA $e=3$ Low-Message Cube-Root):** Unpadded messages with $m^3 < N$ are trivially inverted via integer cube root. Mitigation: RSA-OAEP.
- **`C91` (Forward Secrecy):** Static-static DH exposes all past sessions if the long-term key is compromised. Mitigation: ephemeral ECDHE with destroyed ephemeral keys.
- **`C92` (ChaCha20-Poly1305 AAD/Tag Integrity):** Single-bit AAD or tag tampering is rejected `50/50` times.
- **`C93` (Ed25519 Batch Verification):** Confirms any single corrupted signature in a 20-signature batch is caught (`20/20`).
- **`C94` (HKDF Entropy Extraction):** Salted HKDF-SHA256 extracts uniform pseudorandom keys from biased IKM.
- **`C95` (Volatile Secure Memory Zeroization):** Plain `memset` on dead stack buffers can be elided by optimizing compilers; `c_ct_memzero` uses `volatile uint8_t*` writes that cannot be optimized away.
- **`C96` (AES-GCM Tag Truncation):** Truncating GCM tags (e.g., to 8 bits) allows blind forgery in `<= 256` attempts; enforce full 128-bit tags.
- **`C97` (Signature Size & Speed):** Compares RSA-1024 PSS (128B), ECDSA P-256 (~71B), and Ed25519 (64B) signature sizes and verification throughput.
- **`C98` (DH Generator / Peer Public Key Validation):** Unvalidated `pub=1` or `pub=p-1` collapses DH shared secrets to `{1, p-1}`; enforce `2 <= pub <= p-2` and subgroup order checks.
- **`C99` (Lamport OTS Key Reuse):** Reusing a hash-based Lamport OTS keypair across two messages exposes ~50% of the remaining private preimages; enforce strict one-time-use state.
- **`C100` (Milestone Integrity Gate):** Automated suite-wide check verifying `C1`–`C100` script presence, module docstrings, and zero `[FAIL]`/`[SKIP]` entries in `RESULTS.json`.
- **`C101` (WOTS Checksum Omission):** Without a checksum chain, Winternitz OTS allows forward-hashing forgery on higher digits; include the standard WOTS checksum.
- **`C102` (HPKE Context Binding):** Omitting `info`/AAD in HPKE allows cross-context ciphertext replay; bind service context into both HKDF `info` and AEAD AAD.
- **`C103` (Constant-Time Conditional Copy):** Branchless `c_ct_memcpy_if` in `crypto_kernels.cpp` copies buffers without secret-dependent branches.
- **`C104` (Weak HMAC Key):** Short 16-bit HMAC keys are trivially brute-forced offline; use >= 128–256-bit CSPRNG keys.
- **`C105` (PBKDF2 Salt Reuse):** Reusing a fixed salt leaks duplicate passwords across users; generate a unique 128-bit random salt per password.
- **`C106` (Merkle Inclusion Proofs):** RFC 6962 `0x00`/`0x01` domain-separated inclusion proofs catch tampered siblings and wrong leaves.
- **`C107` (AEAD Key Commitment):** Standard AES-GCM is not key-committing; binding a `SHA-256("kc-v1" || key || nonce)` commitment tag rejects cross-key decryption.
- **`C108` (Constant-Time Conditional Swap):** Branchless `c_ct_cswap_bytes` in `crypto_kernels.cpp` swaps byte buffers without secret-dependent branches.
- **`C109` (RFC 6979 Deterministic ECDSA):** HMAC-DRBG nonce derivation eliminates runtime RNG-failure nonce reuse while keeping distinct messages' nonces independent.
- **`C110` (Shamir Share Refresh):** Adding a zero-constant polynomial `g(0)=0` refreshes threshold shares so old-epoch shares cannot combine with new-epoch shares.
- **`C111` (RSA-PSS Salt Length):** `salt_length=0` yields deterministic signatures; use `PSS.MAX_LENGTH` for full probabilistic security.
- **`C112` (HKDF-Expand Length Limit):** RFC 5869 caps HKDF-Expand at `255 * HashLen` (`8,160` bytes for SHA-256) to prevent 1-byte counter wrap-around.
- **`C113` (AES-GCM Zero-IV Leak):** Reusing a fixed/zero IV with AES-GCM leaks plaintext equality; always use a unique 96-bit nonce.
- **`C114` (Constant-Time min/max):** Branchless `c_ct_min_u64` and `c_ct_max_u64` in `crypto_kernels.cpp` compute unsigned min/max without secret-dependent branches.
- **`C115` (Ed25519 Canonical S):** RFC 8032 requires `S < L`; adding `L` to `S` is rejected to prevent signature malleability.
- **`C116` (RSA-OAEP Label Binding):** Binding a protocol context string in the OAEP `label` prevents cross-context ciphertext decryption.
- **`C117` (HMAC Tag Truncation):** Truncating HMAC-SHA512 to 8 bits allows blind forgery in `<= 256` tries; retain full tag length.
- **`C118` (P-256 Off-Curve Point Rejection):** Validate received ECDH public keys lie on the curve to prevent invalid-curve attacks.
- **`C119` (AES-GMAC AAD-Only):** AES-GCM with empty plaintext acts as GMAC, authenticating AAD and rejecting 1-bit AAD tampering.
- **`C120` (Constant-Time 64-Bit Rotations):** UB-free `c_ct_rotl64` and `c_ct_rotr64` avoid `<< 64` undefined behavior on `r=0` and `r>=64`.
- **`C121` (X448 Key Agreement):** RFC 7748 Curve448 derives 56-byte shared secrets with 224-bit security margin.
- **`C122` (Ed448 Signatures):** RFC 8032 Ed448 114-byte deterministic signatures reject 1-bit message and signature tampering.
- **`C123` (RFC 3394 AES Key Wrap):** Authenticated key wrapping detects 1-bit wrapped-key tampering via `InvalidUnwrap`.
- **`C124` (Standalone Poly1305 MAC):** Fresh per-message 32-byte keys produce 16-byte tags rejecting message and tag tampering.
- **`C125` (RFC 5649 AES Key Wrap w/ Padding):** Safely wraps non-8-byte-aligned key material and rejects 1-bit tampering via `InvalidUnwrap`.
- **`C126` (Constant-Time SWAR bswap64/popcount64):** Branchless 64-bit byte-swap and Hamming-weight kernels in `crypto_kernels.cpp`.
- **`C127` (BLAKE2b Keyed MAC):** Built-in `person` parameter separates MAC domains without manual prefixing.
- **`C128` (SHAKE256 XOF Prefix Collisions):** Unseparated XOF outputs of different lengths share prefixes; include distinct domain labels.
- **`C129` (AES-256-CCM AEAD):** RFC 3610 CCM authenticates both AAD and ciphertext, rejecting 1-bit tampering.
- **`C130` (HKDFExpand Equivalence):** Verifies `HKDF(salt, info)(IKM) == HKDFExpand(info)(HMAC(salt, IKM))` and salt independence.
- **`C131` (AES-256-GCM-SIV):** RFC 8452 nonce-misuse-resistant AEAD prevents keystream XOR leakage under reused nonces.
- **`C132` (Scrypt Cost Scaling):** Verifies RFC 7914 `n=2^12` vs `n=2^14` memory-hard cost scaling and deterministic output.
- **`C133` (Constant-Time SWAR CLZ/CTZ):** Branchless UB-free 64-bit `c_ct_clz64` and `c_ct_ctz64` kernels (returning `64` for `0`).
- **`C134` (secp256k1 ECDSA Low-S):** Enforces canonical low-`s` normalization (`s <= n // 2`) and rejects 1-bit message tampering.
- **`C135` (SHA-512/256 Distinct IVs):** FIPS 180-4 distinct IVs ensure `SHA-512/256(m) != SHA-512(m)[:32]`.
- **`C136` (X.509 v3 Ed25519 Cert Verification):** Verifies self-signed Ed25519 certificates and rejects 1-bit TBS tampering.
- **`C137` (AES-256-OCB3 AEAD):** RFC 7253 single-pass authenticated encryption rejecting 1-bit AAD and ciphertext tampering.
- **`C138` (X.509 v3 CA Chain Verification):** Verifies Root CA -> Leaf Ed25519 chains and rejects leaf certs signed by an untrusted Rogue CA.
- **`C139` (Constant-Time abs_diff/sat_sub):** Branchless 64-bit `c_ct_abs_diff_u64` and `c_ct_sat_sub_u64` kernels in `crypto_kernels.cpp`.
- **`C140` (HKDF-SHA512 Ceiling):** RFC 5869 HKDF-SHA512 distinct from SHA-256 with `16,320B` (`255 * 64`) output ceiling.
- **`C141` (RSA-2048 OAEP IND-CPA):** Randomized OAEP padding ensures distinct ciphertexts and rejects 1-bit ciphertext tampering.
- **`C142` (HMAC-SHA3-256):** Keccak-based HMAC authenticates messages and rejects 1-bit message or tag tampering.
- **`C143` (AES-ECB Byte-at-a-Time Oracle):** Chosen-plaintext prefix oracle recovers unknown suffixes byte-by-byte; use randomized AEAD/CBC.
- **`C144` (AES-CBC `IV = Key`):** Reusing the AES key as IV lets a decryption oracle leak `K = P1' ^ P3'`; always use an independent random IV.
- **`C145` (ECDSA Related-Nonce Offset):** Known additive nonce offset `k2 = k1 + delta` yields closed-form private-key recovery; use RFC 6979 or CSPRNG.
- **`C146` (Textbook RSA Blind-Signature Forgery):** Multiplicative homomorphism lets an attacker blind forbidden messages (`m * r^e mod N`); use RSA-PSS.
- **`C147` (RC4 Second-Byte Zero Bias):** Mantin-Shamir `Pr[Z_2 = 0] ≈ 2/256` recovers plaintext bytes across random keys; use ChaCha20/AES-GCM.
- **`C148` (Truncated 48-Bit LCG Crack):** Exposing top 32 bits of a 48-bit LCG lets brute-force over 16 hidden bits predict all future outputs; use CSPRNG.
- **`C149` (AES-ECB Cut-and-Paste):** Independent ECB blocks can be spliced across ciphertexts to escalate privileges (`role=admin`); use AEAD.
- **`C150` (AES-CTR Bit-Flipping):** Unauthenticated CTR mode allows targeted in-place plaintext modification; use AES-GCM / ChaCha20-Poly1305.
- **`C151` (Repeating-Key XOR / Vigenère):** Periodic keystreams leak key length via Hamming distance and key bytes via frequency analysis; use modern stream ciphers.
- **`C152` (RSA Leaked `d` Factoring):** Knowing `(N, e, d)` factors `N` via randomized square-roots of unity (`e*d - 1 = 2^s * t`).
- **`C153` (Xorshift32 State Inversion):** Non-cryptographic GF(2)-linear PRNGs are bijectively invertible from a single output; use CSPRNG.
- **`C154` (Rabin CCA Factoring):** Unpadded Rabin (`e=2`) decryption oracles factor `N` in ~2 queries via `gcd(r - x, N)`; enforce redundancy/OAEP.
- **`C155` (AES-ECB Random-Prefix Oracle):** Twin-block alignment detects unknown prefix lengths in ECB mode and recovers secret suffixes byte-by-byte.
- **`C156` (AES-CTR Many-Time-Pad):** Reusing a CTR nonce across English plaintexts leaks the keystream via column frequency analysis; use unique nonces.
- **`C157` (SRP-6a Zero-Key Bypass):** Accepting `A = 0 mod N` forces `S = 0` and bypasses password auth; enforce RFC 5054 `A % N != 0`.
- **`C158` (ECDSA Small-`k` Brute-Force):** Drawing ECDSA nonces from a 16-bit range allows single-signature private-key recovery; use full 256-bit CSPRNG/RFC 6979.
- **`C159` (CBC-MAC Attacker-Controlled IV):** Letting the caller choose the CBC-MAC IV allows trivial first-block forgery (`P1' ^ IV' = P1 ^ IV`); use HMAC.
- **`C160` (Joux's Multicollision):** Iterated Merkle-Damgård hashes allow `2^k` multicollisions in `k * O(2^{n/2})` work; use wide-pipe/sponge hashes.
- **`C161` (Merkle-Hellman Knapsack LLL):** Low-density subset-sum public keys are broken directly by `fpylll` LLL without the superincreasing trapdoor.
- **`C162` (RSA Leaked `phi(N)` Factoring):** Knowing `(N, phi(N))` factors 2048-bit `N` in `< 1 ms` via the quadratic formula.
- **`C163` (Hill Cipher KPA Matrix Inversion):** Linear block ciphers over $\mathbb{Z}_{251}$ leak the exact key matrix via $K = C \cdot P^{-1}$; use non-linear ciphers (AES).
- **`C164` (Meet-in-the-Middle Double-AES):** Double encryption $E_{K_2}(E_{K_1}(P))$ only adds 1 bit of security against MitM; use a single wide key (AES-256).
- **`C165` (LFSR Berlekamp-Massey):** Linear feedback shift registers are completely broken from $2L$ output bits; use ChaCha20/AES-CTR.
- **`C166` (BSGS Discrete Log):** Small-exponent discrete log is broken in $O(\sqrt{q})$ via Baby-Step Giant-Step; use 256-bit exponents.
- **`C167` (CRC32 Linearity Forgery):** Unkeyed GF(2)-linear checksums allow trivial 4-byte patch collisions; use SHA-256/HMAC.
- **`C168` (ECDSA Cross-User Nonce Reuse):** Reusing a nonce across two users lets one user extract the other's private key; use RFC 6979 / CSPRNG.
- **`C169` (Affine Cipher KPA):** Byte-wise affine encryption is broken from 2 known plaintext bytes; use non-linear ciphers (AES).
- **`C170` (AES-CFB Bit-Flipping):** Unauthenticated CFB mode allows deterministic bit-flipping in block 0; use AES-GCM.
- **`C171` (AES-OFB IV Reuse):** Reusing an OFB IV turns it into a two-time pad (`P2 = C1 ^ C2 ^ P1`); use unique nonces + AEAD.
- **`C172` (Dixon's Random Squares):** B-smooth congruences + GF(2) elimination factor small semiprimes (`X^2 ≡ Y^2 mod N`).
- **`C173` (Shamir Additive Malleability):** Unauthenticated shares can be shifted by `delta` to alter the reconstructed secret; use Feldman VSS.
- **`C174` (ElGamal Small-Order Generator):** A generator of small order `q=256` collapses private-key security to 8 bits; use safe-prime generators.
- **`C175` (2-Round Feistel KPA):** Insufficient rounds allow closed-form recovery of both round keys from 1 plaintext; use full-round block ciphers.
- **`C176` (Multi-Target RSA Shared-Prime GCD):** Pairwise GCD across a corpus factors all moduli sharing a prime factor; use independent CSPRNG primes.
- **`C177` (AES-CBC Predictable-IV BEAST):** Predictable CBC IVs allow chosen-plaintext IND-CPA distinguishing (`C2 == C1`); use unpredictable random IVs / AEAD.
- **`C178` (Caesar / Shift Chi-Squared Break):** Monoalphabetic shift ciphers are broken without known plaintext via frequency analysis; use ChaCha20/AES.
- **`C179` (ECDSA `r=0, s=0` Psychic Signature):** Skipping `1 <= r, s < n` allows universal signature forgery; enforce strict FIPS 186-4 range checks.
- **`C180` (RSA Degenerate `e = 1`):** `e = 1` transmits plaintext in the clear and allows trivial `s = m` forgery; enforce `e >= 65537` + RSA-PSS.
- **`C181` (Two-Time-Pad Crib-Dragging):** Reusing an OTP key leaks `P1 ^ P2`, allowing automated crib-dragging; never reuse one-time pads.
- **`C182` (Pollard's $p-1$ Factoring):** RSA primes with $B$-smooth $p-1$ are factored rapidly via $a^M - 1 \bmod N$; generate random or safe primes.
- **`C183` (Pollard's Rho Discrete Log):** Small prime-order subgroups succumb to $O(\sqrt{q})$ memoryless cycle-finding; use $\ge 256$-bit prime-order groups.
- **`C184` (RSA $e=3$ Cube-Root Recovery):** Unpadded small messages with $m^3 < N$ never wrap modulo $N$; always use RSA-OAEP.
- **`C185` (Unauthenticated DH MITM):** Unauthenticated X25519/DH allows transparent active key substitution; authenticate ephemeral keys with Ed25519/TLS certificates.
- **`C186` (CBC-MAC Length Extension):** Raw CBC-MAC over variable-length messages allows $M_1 \parallel (M_2 \oplus T_1)$ forgery; use CMAC, length-prefixing, or HMAC.
- **`C187` (Vigenère IC & Chi-Squared Break):** Periodic polyalphabetic shifts leak key length via Index of Coincidence and key bytes via chi-squared analysis; use modern stream/AEAD ciphers.
- **`C188` (RSA-CRT `dp`/`dq` Fault Recovery):** A single-bit fault in `dq` leaks a prime factor via $\gcd(s - s', N)$; verify $s^e \equiv m \pmod N$ before releasing CRT signatures.
- **`C189` (AES-ECB Block Reordering):** Independent 16-byte ECB blocks can be freely swapped/replayed without the key; use AEAD (`AES-GCM` / `ChaCha20-Poly1305`).
- **`C190` (Classic DSA Nonce Reuse):** Reusing $k$ in finite-field DSA leaks $k$ and private key $x$ algebraically; use RFC 6979 deterministic nonces or Ed25519.
- **`C191` (HMAC Equivalent Keys):** Keys longer than the hash block size or differing only in trailing zero bytes normalize to identical HMAC keys; use fixed-length 32-byte keys.
- **`C192` (Columnar Transposition Crib Break):** Fixed-width column permutations are broken rapidly via crib-assisted permutation search; use modern authenticated encryption.
- **`C193` (RSA Small CRT Exponent $d_p$):** Small $d_p$ allows direct brute-force factoring via $\gcd(a^{e d_p} - a, N)$; never constrain CRT exponents.
- **`C194` (AES-CBC Tail-Truncation Forgery):** Dropping trailing CBC ciphertext blocks silently truncates plaintext without error; use AEAD (`AES-GCM`).
- **`C195` (ECDSA Partial-Nonce Suffix Search):** Leaking the upper bits of a single ECDSA nonce allows full private key recovery; use constant-time RFC 6979.
- **`C196` (Paillier Reused-Randomness Leak):** Reusing $r$ across Paillier encryptions leaks $(m_1 - m_2) \bmod n$ via $c_1 c_2^{-1} \bmod n^2$; always sample fresh $r \in \mathbb{Z}_n^*$.
- **`C197` (Rail-Fence Crib Break):** Rail-fence transposition is broken instantly by enumerating rail depths; use modern authenticated ciphers.
- **`C198` (Reduced-Round XTEA Differential):** 1-step XTEA preserves MSB differences with probability 1; always use the full 64 rounds (or AES-GCM / ChaCha20-Poly1305).
- **`C199` (Schnorr Nonce Reuse):** Reusing $k$ across two Schnorr signatures leaks $x = (s_1 - s_2)(e_1 - e_2)^{-1} \bmod q$; always use deterministic/CSPRNG nonces.
- **`C200` (Bicentennial Milestone Gate):** Meta-verification gate confirming 200+ challenge files, docstring/runner coverage, version sync, and `0 FAIL` in `RESULTS.json`.
- **`C201` (AES-GCM vs AES-GCM-SIV Nonce Reuse):** AES-GCM nonce reuse leaks plaintext XOR directly; AES-GCM-SIV derives synthetic IVs from plaintext to resist misuse.
- **`C202` (Bleichenbacher '06 $e=3$ Trailing Garbage):** Naive PKCS#1 v1.5 prefix verifiers accept forged cube-root signatures; strictly validate end-of-block DER structure or use RSA-PSS.
- **`C203` (Bitcoin `SIGHASH_SINGLE` Bug):** Returning a constant hash (`0x01...00`) on out-of-range inputs enables cross-transaction signature replay; always bind the full transaction.
- **`C204` (Chosen-Prefix Birthday Collision):** Short/truncated Merkle-Damgård hashes succumb to $O(2^{n/2})$ chosen-prefix collisions; use full 256-bit SHA-256 / SHA-3.
- **`C205` (Monoalphabetic Substitution Frequency Break):** Fixed letter permutations preserve unigram/bigram frequency peaks; use modern stream/AEAD ciphers.
- **`C206` (RSA $e=3$ Known-Prefix Short-Suffix Recovery):** Deterministic textbook RSA allows offline exhaustive verification of small suffixes; always use RSA-OAEP.
- **`C207` (Poly1305 One-Time Key Reuse):** Reusing `(r, s)` across two Poly1305 tags leaks `r` and enables universal MAC forgery; derive fresh one-time keys per nonce.
- **`C208` (JWT `alg: none` Bypass):** Trusting the untrusted `alg` header allows signature stripping; enforce a server-side algorithm allowlist.
- **`C209` (Quadratic-Twist ECDH Leak):** Non-validating short-Weierstrass ECDH leaks `d mod r_t` on the quadratic twist; validate points on-curve or use twist-secure curves (Curve25519).
- **`C210` (Feistel/DES Weak-Key Involution):** Palindromic round subkeys make encryption its own inverse ($E_K(E_K(P)) = P$); use AES-128/256.
- **`C211` (PBKDF2 Long-Password Equivalence):** Passwords $>64\text{ B}$ are pre-hashed by HMAC-SHA256, colliding with their SHA-256 digest; use Argon2id or scrypt.
- **`C212` (Unpadded RSA CCA Blinding):** Textbook RSA's multiplicative homomorphism lets an attacker blind $c$ to $c \cdot 2^e$ and decrypt via oracle; always use RSA-OAEP.
- **`C213` (AES-GCM Short Nonce Birthday Collision):** Truncating random GCM nonces to 20 bits causes rapid birthday collisions and keystream reuse; always use full 96-bit nonces.
- **`C214` (ECDSA Public-Key Recovery Ambiguity):** Omitting parity bit `v` yields two valid candidate public keys per `(r, s)` signature; always bind `v` or use Ed25519.
- **`C215` (ElGamal Ciphertext Malleability):** Multiplying `c2` by $\alpha$ scales the decrypted plaintext by $\alpha$ without the private key; use authenticated hybrid encryption (ECIES + AES-GCM).
- **`C216` (XOR-of-Block-Hashes MAC Forgery):** Order-independent XOR-MACs allow block swapping and duplicate-pair injection; use HMAC-SHA256.
- **`C217` (RC4 FMS Weak-IV Attack):** Weak IVs `(3, 255, X)` correlate the first RC4 keystream byte with `K[0]`; replace RC4 with ChaCha20.
- **`C218` (Playfair Reverse-Digraph Symmetry):** Rectangle digraphs satisfy $E(BA) = \text{rev}(E(AB))$ with probability 1; use modern block/AEAD ciphers.
- **`C219` (Multi-Prime RSA Shared-Factor GCD):** Sharing a single prime across 3-prime RSA moduli allows immediate GCD splitting; generate independent CSPRNG primes.
- **`C220` (AES-CBC IV First-Block Forgery):** Controlling the CBC IV allows arbitrary first-block plaintext forgery via $\text{IV}' = \text{IV} \oplus P_0 \oplus P_{\text{target}}$; use AEAD (`AES-GCM`).
- **`C221` (Ed25519 Cofactor Identity-Key Bypass):** Naive cofactored verifiers accepting small-order/identity public keys allow universal `(R=O, S=0)` forgery; reject torsion points.
- **`C222` (DH Composite-Modulus CRT Reduction):** Composite DH moduli split via CRT into small-prime discrete logs; always use safe primes or Curve25519.
- **`C223` (HMAC Prefix-Length Oracle Forgery):** Early-exit tag comparison leaks mismatch index and reduces forgery from $2^{64}$ to $8 \times 256$; always use `hmac.compare_digest`.
- **`C224` (Feistel Slide-Attack Distinguisher):** Identical round keys without round constants satisfy $E(F(P)) = F(E(P))$ for any round count; use distinct round subkeys.
- **`C225` (AES-CTR Counter Wraparound):** Narrow CTR counters wrap and repeat keystream; use full 64/128-bit counters and rotate keys well before wraparound.
- **`C226` (Generalized Fermat $p \approx k q$):** Primes near a small integer ratio $k$ are factored rapidly via Fermat on $k N$; generate independent random primes.
- **`C227` (AES-GCM Zero GHASH Key $H = 0$):** Uninitialized $H = 0$ collapses GHASH to 0, making tags independent of ciphertext; derive $H = E_K(0^{128})$.
- **`C228` (ECDSA Raw-Message Truncation):** Signing raw 32-byte prefixes without hashing allows arbitrary suffix extension; always hash full messages with SHA-256.
- **`C229` (Shamir Threshold Boundary):** Any $t$ shares reconstruct $f(0)$ via Lagrange interpolation, while $t-1$ shares leak zero information.
- **`C230` (Reduced-Round Speck32/64 Differential):** 1-round Speck32/64 propagates `(0x0040, 0x0000)` to `(0x8000, 0x8000)` with probability 1; use full 22 rounds or AES-GCM.
- **`C231` (CRC-16/CCITT Linearity Patching):** GF(2) linearity lets an attacker append a 2-byte patch to preserve CRC-16 across edits; use HMAC-SHA256.
- **`C232` (Atbash Fixed Involution):** Keyless involutions decrypt themselves immediately ($E(E(P)) = P$); use keyed modern AEAD ciphers.
- **`C233` (RSA Shared-Prime Cross-Key Recovery):** Two RSA keys sharing one prime factor with distinct exponents still split via $\gcd(N_1, N_2) = p$; generate independent primes.
- **`C234` (AES-CBC Static-IV Prefix Leak):** Static IVs leak shared 16-byte plaintext prefixes across messages; sample fresh random IVs per message.
- **`C235` (ECDSA Cross-Domain Nonce Reuse):** Deriving deterministic nonces without domain separation leaks $d$ across protocols; include domain tags in RFC 6979 / Ed25519.
- **`C236` (HKDF `salt=None` vs Zero-Salt Equivalence):** RFC 5869 maps omitted salt to `HashLen` zero bytes; pass explicit random salts when keying independent sessions.
- **`C237` (TEA Equivalent Keys):** Flipping bit 31 of `(k0, k1)` produces identical TEA ciphertexts for all inputs; use AES-128/256.
- **`C238` (ROT13 Self-Inverse):** Keyless Caesar-13 obfuscation decrypts itself immediately; never use ROT13 for confidentiality.
- **`C239` (Merkle Odd-Leaf Duplication, CVE-2012-2459):** Duplicating trailing odd nodes makes `[A, B, C]` and `[A, B, C, C]` share the same root; promote odd nodes and bind leaf count.
- **`C240` (RSA Wiener Small-$d$ 512-bit):** Private exponents $d < \frac{1}{3}N^{1/4}$ are recovered via continued fractions; use standard $e = 65537$.
- **`C241` (AES-ECB Known-Block Dictionary):** Fixed-vocabulary ECB tokens are decoded by a passive codebook; use randomized AEAD (`AES-GCM`).
- **`C242` (ECDSA Low-$r$ Grinding Bias):** Grinding nonces for small $r$ creates a detectable bit-length bias; use unbiased RFC 6979 nonces.
- **`C243` (ChaCha20 Counter Overlap):** Encrypting at `counter=0` and `counter=1` under the same nonce repeats keystream blocks; never reuse nonces across overlapping counter ranges.
- **`C244` (PBKDF2 `iter=1` PIN Crack):** Single-iteration PBKDF2 allows instant offline brute force on low-entropy PINs; use high work factors (Argon2id / scrypt).
- **`C245` (Polybius Square Encoding):** Deterministic 2-digit grid coordinates are trivially inverted without a key; use keyed modern encryption.
- **`C246` (Flat-Concatenation Hash Ambiguity):** `SHA-256(a || b)` collides across shifted boundaries; always length-prefix or domain-separate variable-length fields.

- **C247 (`c247_mlkem_fo_implicit_rejection.py`)**: ML-KEM Fujisaki-Okamoto explicit-rejection CCA oracle vs. implicit pseudorandom fallback (`20/20` vs `0/20`).
- **C248 (`c248_ed25519ph_domain_confusion.py`)**: Pure Ed25519 vs. Ed25519ph cross-mode forgery without RFC 8032 `dom2` domain separation (`20/20` vs `0/20`).
- **C249 (`c249_aead_invisible_salamander_commitment.py`)**: Multi-key polynomial MAC collision vs. committing HMAC-SHA256 AEAD tag binding (`20/20` vs `0/20`).
- **C250 (`c250_quarter_millennium_milestone_gate.py`)**: Quarter-Millennium Milestone integrity gate (`>= 250` challenges, registry, version sync, `RESULTS.json` 0 FAIL).

- **C251 (`c251_frozen_heart_fiat_shamir.py`)**: Frozen Heart Fiat-Shamir weak transcript forgery in Schnorr ZK proofs vs. full domain-separated transcript binding (`20/20` vs `0/20`).
- **C252 (`c252_rlwe_decryption_failure_reaction.py`)**: Ring-LWE / NTRU decryption-failure reaction key-recovery attack vs. properly parameterized modulus (`10/10` vs `0` failures).
- **C253 (`c253_ecdsa_ladderleak_hnp_lll.py`)**: ECDSA LadderLeak 4-bit MSB biased nonce HNP recovery via Kannan embedding + LLL vs. full-entropy nonces (`5/5` vs `0/5`).
- **C254 (`c254_frost_ros_concurrent_forgery.py`)**: Concurrent-session Schnorr ROS forgery vs. FROST per-session binding factors (`10/10` vs `0/10`).
- **C255 (`c255_aes128_4round_square_attack.py`)**: AES-128 4-round Square / Integral full 16-byte round-key recovery vs. 10-round AES-128 (`5/5` vs `0/5`).
- **C256 (`c256_roca_primorial_factoring.py`)**: ROCA (CVE-2017-15361) primorial-structured RSA prime factoring vs. standard random RSA primes (`5/5` vs `0/5`).
- **C257 (`c257_bls_rogue_key_aggregate_forgery.py`)**: BLS aggregate signature rogue-key forgery vs. Proof-of-Possession (PoP) (`20/20` vs `0/20`).
- **C258 (`c258_noisy_robot_bleichenbacher_oracle.py`)**: Noise-resilient Bleichenbacher / ROBOT oracle (5% bit-flip noise defeated via majority-vote + exact `Fraction` interval narrowing) vs. RSA-OAEP implicit rejection (`5/5` vs `0/5`).

- **C259 (`c259_smart_anomalous_ecdlp.py`)**: Smart's linear-time $p$-adic lifting attack on anomalous elliptic curves (`#E(F_p) = p`) vs. non-anomalous curve (`5/5` vs `0/5`).
- **C260 (`c260_mov_supersingular_ecdlp.py`)**: MOV low-embedding-degree (`k = 2`) supersingular ECDLP reduction vs. high-embedding-degree secp256k1 (`5/5` vs `0/5`).
- **C261 (`c261_mldsa_nonce_reuse_recovery.py`)**: Dilithium / ML-DSA (`q = 8380417`) masking-nonce reuse secret-key recovery vs. fresh masking vectors (`10/10` vs `0/10`).
- **C262 (`c262_rfc6979_glitch_fault.py`)**: RFC 6979 deterministic nonce glitch fault injection vs. hedged signing (`20/20` vs `0/20`).
- **C263 (`c263_lucky13_mte_block_oracle.py`)**: TLS 1.2 Lucky13 MAC-then-Encrypt 55-byte SHA-256 block-boundary oracle vs. Encrypt-then-MAC (`10/10` vs `0/10`).
- **C264 (`c264_rsa_small_crt_dp_gcd.py`)**: RSA small CRT exponent `d_p` factorization via Fermat-GCD search vs. full-size `d_p` (`5/5` vs `0/5`).
- **C265 (`c265_zksnark_underconstrained_wrap.py`)**: zk-SNARK under-constrained BN254 R1CS modular wrap-around balance minting vs. 64-bit bit-decomposition range checks (`20/20` vs `0/20`).
- **C266 (`c266_sponge_mac_state_continuation.py`)**: Unpadded zero-capacity sponge MAC state-continuation forgery vs. keyed BLAKE2b (`20/20` vs `0/20`).

- **C267 (`c267_kzg_toxic_waste_forgery.py`)**: KZG polynomial commitment trusted-setup toxic-waste ($\tau$) false-evaluation forgery vs. honest ceremony without $\tau$ (`20/20` vs `0/20`).
- **C268 (`c268_aes_gcm_gf2_128_root_recovery.py`)**: AES-GCM Forbidden Attack exact $\text{GF}(2^{128})$ Frobenius square-root GHASH key $H$ recovery vs. unique nonces (`10/10` vs `0/10`).
- **C269 (`c269_sphincs_fors_fts_degradation.py`)**: SPHINCS+ / FORS few-time signature multi-signature key degradation vs. single-use tree selection (`10/10` vs `0/10`).
- **C270 (`c270_ed25519_cofactor_malleability.py`)**: Ed25519 cofactor ($h = 8$) torsion-component signature malleability vs. strict un-cofactored verification (`20/20` vs `0/20`).
- **C271 (`c271_chacha20_2round_diff.py`)**: ChaCha20 2-round MSB ARX differential distinguisher vs. full 20-round ChaCha20 (`5/5` vs `0/5`).
- **C272 (`c272_shamir_tompa_woll_cheating.py`)**: Shamir secret sharing Tompa-Woll active share-modification attack vs. Feldman VSS (`20/20` vs `0/20`).
- **C273 (`c273_rsa_e3_bleichenbacher_suffix.py`)**: RSA $e=3$ Bleichenbacher'06 cube-root forgery with trailing garbage vs. strict right-aligned PKCS#1 v1.5 parser (`10/10` vs `0/10`).
- **C274 (`c274_dh_subgroup_pohlig_crt.py`)**: Diffie-Hellman small-subgroup confinement + Pohlig-Hellman CRT private key recovery vs. safe prime validation (`5/5` vs `0/5`).

- **C275 (`c275_curveball_cve_2020_0601.py`)**: Curveball (CVE-2020-0601) ECC custom-generator CA spoofing vs. canonical named-curve generator (`20/20` vs `0/20`).
- **C276 (`c276_psychic_signatures_cve_2022_21449.py`)**: Psychic Signatures (CVE-2022-21449) ECDSA `(r=0, s=0)` verification bypass vs. FIPS 186-5 bounds check (`20/20` vs `0/20`).
- **C277 (`c277_plonk_fiat_shamir_last_challenge.py`)**: Plonk / Halo2 Fiat-Shamir missing-commitment last-challenge forgery vs. full transcript binding (`20/20` vs `0/20`).
- **C278 (`c278_ntru_odlyzko_mitm_sparse.py`)**: NTRU / lattice Odlyzko Meet-in-the-Middle sparse ternary key recovery vs. dense full-weight key (`5/5` vs `0/5`).
- **C279 (`c279_aes_cbcr_arbitrary_forgery.py`)**: AES-CBC-R arbitrary plaintext block ciphertext forgery via PKCS#7 padding oracle vs. AES-GCM (`5/5` vs `0/5`).
- **C280 (`c280_ssh_terrapin_cve_2023_48795.py`)**: SSH Terrapin (CVE-2023-48795) prefix-truncation sequence-number manipulation vs. strict KEX (`20/20` vs `0/20`).
- **C281 (`c281_rsa_partial_key_msb_d.py`)**: RSA partial key exposure recovering `k` from top-half MSB bits of `d` (`e=3`) vs. zero-leak `e=65537` (`10/10` vs `0/10`).
- **C282 (`c282_gg18_mta_range_proof_extraction.py`)**: Threshold ECDSA (GG18/GG20) MtA missing Paillier range-proof CRT key extraction vs. range-proof verification (`10/10` vs `0/10`).

- **C283 (`c283_ckks_li_micciancio_key_recovery.py`)**: FHE (CKKS) Li-Micciancio approximate-decryption key recovery via Gaussian elimination vs. noise flooding (`10/10` vs `0/10`).
- **C284 (`c284_minerva_cve_2019_1547.py`)**: Minerva (CVE-2019-1547) ECDSA nonce bit-length timing side-channel + LLL key recovery vs. fixed-length scalar blinding (`5/5` vs `0/5`).
- **C285 (`c285_double_ratchet_skip_replay.py`)**: Signal Double Ratchet skipped-message key exhaustion & replay desync vs. `MAX_SKIP` + one-time deletion (`20/20` vs `0/20`).
- **C286 (`c286_noise_kci_impersonation.py`)**: Static-static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard ephemeral+PSK mixing (`20/20` vs `0/20`).
- **C287 (`c287_tls13_0rtt_early_data_replay.py`)**: TLS 1.3 0-RTT early-data replay attack vs. single-use ticket anti-replay strike register (`20/20` vs `0/20`).
- **C288 (`c288_uov_oil_subspace_linearization.py`)**: Multivariate Quadratic (UOV) oil-subspace zero-form linearization vs. non-oil full-space vectors (`10/10` vs `0/10`).
- **C289 (`c289_mceliece_prange_isd.py`)**: Code-based cryptography (McEliece) Prange Information-Set Decoding over $\mathbb{F}_2$ vs. high-weight error control (`5/5` vs `0/5`).
- **C290 (`c290_ecvrf_cofactor_uniqueness.py`)**: ECVRF non-unique output grinding via cofactor torsion vs. RFC 9381 prime-order subgroup uniqueness check (`20/20` vs `0/20`).

- **C291 (`c291_poseidon_mimc_interpolation.py`)**: Poseidon / MiMC 2-round algebraic low-degree Lagrange interpolation attack vs. 8-round MiMC (`5/5` vs `0/5`).
- **C292 (`c292_falcon_gaussian_skew_recovery.py`)**: Falcon / NTRU discrete-Gaussian sampler skewness side-channel key recovery vs. unbiased simulated transcript (`10/10` vs `0/10`).
- **C293 (`c293_oprf_missing_dleq_tagging.py`)**: OPRF / PrivacyPass missing Chaum-Pedersen DLEQ proof key-mismatch tagging vs. DLEQ verification (`20/20` vs `0/20`).
- **C294 (`c294_crime_breach_compression_oracle.py`)**: CRIME / BREACH `zlib` compression-length side-channel token recovery vs. uncompressed encryption (`10/10` vs `0/10`).
- **C295 (`c295_paillier_evoting_ballot_stuffing.py`)**: Homomorphic Paillier e-voting ballot-stuffing via missing `0/1` validity ZK proof (`20/20` vs `0/20`).
- **C296 (`c296_nonce_birthday_collision_bound.py`)**: Random 24-bit nonce birthday collision bound vs. 192-bit XChaCha20 extended nonces (`10/10` vs `0/10`).
- **C297 (`c297_batch_verify_rogue_cancellation.py`)**: Schnorr / EdDSA unweighted batch-verification rogue cancellation vs. random per-signature weights (`20/20` vs `0/20`).
- **C298 (`c298_blind_rsa_factor_reuse_link.py`)**: Blind-RSA (RFC 9474) unlinkability break on blinding-factor reuse vs. fresh CSPRNG blinding factors (`20/20` vs `0/20`).

- **C299 (`c299_sidh_torsion_aux_attack.py`)**: SIDH / isogeny torsion-point auxiliary-information 2-adic bit recovery (Castryck-Decru model) vs. CSIDH/SQIsign without auxiliary torsion images (`10/10` vs `0/10`).
- **C300 (`c300_tricentennial_milestone_gate.py`)**: Tricentennial Milestone integrity gate (`>= 300` challenge files, docstrings, registry, version sync, `RESULTS.json` 0 FAIL).
- **C301 (`c301_bip32_nonhardened_key_escalation.py`)**: BIP-32 HD wallet non-hardened child private-key escalation to master key vs. hardened derivation (`20/20` vs `0/20`).
- **C302 (`c302_pedersen_trapdoor_equivocation.py`)**: Pedersen commitment binding break via known discrete-log trapdoor `h = g^alpha` vs. NUMS generator (`20/20` vs `0/20`).
- **C303 (`c303_jwe_invalid_curve_cve_2017_11424.py`)**: JWE ECDH-ES invalid-curve CRT key recovery (CVE-2017-11424) vs. on-curve validation (`5/5` vs `0/5`).
- **C304 (`c304_rainbow_table_vs_salted_scrypt.py`)**: Unsalted fast-hash rainbow-table O(1) cracking vs. per-user salted memory-hard `scrypt` (`20/20` vs `0/20`).
- **C305 (`c305_cross_chain_replay_eip155.py`)**: Cross-chain transaction signature replay vs. EIP-155 `chain_id` domain separation (`20/20` vs `0/20`).
- **C306 (`c306_aead_partitioning_oracle.py`)**: AEAD multi-key partitioning-oracle key recovery in `O(log2 |S|)` queries vs. key-committing AEAD (`10/10` vs `0/10`).

- **C307 (`c307_webauthn_rpid_relay.py`)**: WebAuthn / Passkey missing `rpIdHash` & `origin` phishing relay attack vs. strict `rpIdHash`/`origin`/`UP+UV` validation (`20/20` vs `0/20`).
- **C308 (`c308_aes128_2r_structural_diff.py`)**: AES-128 2-round structural zero-difference distinguisher vs. full 10-round AES-128 (`5/5` vs `0/5`).
- **C309 (`c309_rsa_crt_fault_unknown_msg.py`)**: RSA-CRT fault attack with unknown message (`gcd(s - s', N)`) vs. verify-before-release (`10/10` vs `0/10`).
- **C310 (`c310_musig1_ksum_vs_musig2.py`)**: MuSig1 2-round concurrent $k$-sum forgery vs. MuSig2 nonce-list binding (`10/10` vs `0/10`).
- **C311 (`c311_mlkem_fips203_modulus_check.py`)**: ML-KEM (FIPS 203) encapsulation-key modulus-overflow validation bypass (`c >= 3329`) vs. strict FIPS 203 check (`20/20` vs `0/20`).
- **C312 (`c312_merkle_leaf_node_confusion.py`)**: Merkle tree internal-node / leaf domain-confusion second-preimage forgery vs. RFC 6962 `0x00`/`0x01` prefixing (`20/20` vs `0/20`).
- **C313 (`c313_elgamal_cca_blinding_oracle.py`)**: ElGamal multiplicative homomorphism IND-CCA2 blinding oracle vs. KEM-DEM authenticated encryption (`20/20` vs `0/20`).
- **C314 (`c314_xmss_stateful_index_reuse.py`)**: XMSS / LMS stateful WOTS+ index-reuse forgery on VM rollback vs. monotonic index counter (`10/10` vs `0/10`).

- **C315 (`c315_oauth2_pkce_code_interception.py`)**: OAuth 2.0 / OIDC missing PKCE `code_verifier` authorization-code interception vs. RFC 7636 PKCE `S256` (`20/20` vs `0/20`).
- **C316 (`c316_drown_cross_protocol_rsa.py`)**: TLS 1.2 DROWN cross-protocol shared-RSA-key oracle decryption vs. ephemeral ECDHE key separation (`5/5` vs `0/5`).
- **C317 (`c317_bulletproofs_zero_challenge.py`)**: Bulletproofs / IPA zero-challenge soundness break (`x = 0` folding collapse) vs. strict `x != 0` check (`20/20` vs `0/20`).
- **C318 (`c318_noisy_manger_oaep_oracle.py`)**: RSA-OAEP Manger's attack with 5%-noise `>= B` timing oracle + majority-vote denoising vs. constant-time unified error (`5/5` vs `0/5`).
- **C319 (`c319_aead_stream_reorder_truncation.py`)**: Streaming AEAD chunk reordering & truncation vs. STREAM `(chunk_index, is_final)` AAD binding (`20/20` vs `0/20`).
- **C320 (`c320_mldsa_norm_check_forgery.py`)**: ML-DSA (FIPS 204) missing `||z||_inf < gamma_1 - beta` norm-check Gaussian-elimination forgery vs. strict norm bound (`10/10` vs `0/10`).
- **C321 (`c321_reflection_attack_role_sep.py`)**: Symmetric challenge-response reflection attack vs. role-separated `"C2S"`/`"S2C"` MAC labels (`20/20` vs `0/20`).
- **C322 (`c322_pss_zero_constant_refresh.py`)**: Proactive Secret Sharing (PSS) missing `C_0 == 1` zero-constant refresh check vs. Feldman VSS `C_0 == 1` verification (`20/20` vs `0/20`).

- **C323 (`c323_openpgp_efail_cfb_malleability.py`)**: OpenPGP EFAIL (CVE-2017-17688) CFB malleability without MDC vs. SEIPD v2 AES-GCM AEAD (`20/20` vs `0/20`).
- **C324 (`c324_quic_retry_token_forgery.py`)**: QUIC Retry-token address-validation forgery vs. AEAD-bound `(client_ip || orig_dcid)` token (`20/20` vs `0/20`).
- **C325 (`c325_mls_treekem_confirmation_fork.py`)**: MLS (RFC 9420) TreeKEM epoch-forking via missing `confirmation_tag` check (`20/20` vs `0/20`).
- **C326 (`c326_aes128_related_key_1r.py`)**: AES-128 1-round related-key cancellation vs. full 10-round key schedule (`20/20` vs `0/20`).
- **C327 (`c327_rsa_pss_zero_salt_fault.py`)**: RSA-PSS zero-salt deterministic-EM CRT fault factoring vs. randomized 32-byte salt (`10/10` vs `0/10`).
- **C328 (`c328_lagrange_duplicate_x_dos.py`)**: Threshold Lagrange interpolation duplicate-`x` zero-division DoS vs. pre-interpolation uniqueness validation (`20/20` vs `0/20`).
- **C329 (`c329_lwe_cpa_bitflip_vs_fo_cca.py`)**: Raw LWE / Kyber IND-CPA PKE ciphertext bit-flipping vs. Fujisaki-Okamoto CCA transform (`20/20` vs `0/20`).
- **C330 (`c330_enclave_attestation_replay.py`)**: Hardware enclave remote-attestation quote replay vs. fresh 256-bit verifier nonce binding (`20/20` vs `0/20`).

- **C331 (`c331_saml_xsw_signature_wrapping.py`)**: SAML XML Signature Wrapping (XSW) signed-element detachment bypass vs. strict `ref_id` node binding (`20/20` vs `0/20`).
- **C332 (`c332_dh_logjam_precomputation.py`)**: Diffie-Hellman Logjam (CVE-2015-4000) shared-prime BSGS precomputation vs. 256-bit group (`10/10` vs `0/10`).
- **C333 (`c333_rsa_sign_decrypt_key_reuse.py`)**: RSA key reuse across signing & decryption blinding decryption oracle vs. strict key separation (`20/20` vs `0/20`).
- **C334 (`c334_stark_fri_query_soundness.py`)**: ZK-STARK / FRI insufficient-query (`q = 1`) soundness bypass vs. 80-query verification (`20/20` vs `0/20`).
- **C335 (`c335_aead_counter_wrap_rekey.py`)**: AEAD transport 16-bit sequence-counter nonce wrap-around vs. strict rekey limit (`20/20` vs `0/20`).
- **C336 (`c336_dkg_missing_complaint_bias.py`)**: Threshold DKG missing complaint phase share-withholding key bias vs. Feldman-VSS complaint check (`20/20` vs `0/20`).
- **C337 (`c337_hqc_syndrome_timing_oracle.py`)**: Code-based (HQC / McEliece) early-exit syndrome-weight timing oracle vs. constant-time full-iteration decoder (`20/20` vs `0/20`).
- **C338 (`c338_jwt_kid_path_traversal.py`)**: JWT `kid` path-traversal empty-key (`/dev/null`) HMAC forgery vs. strict allowlist lookup (`20/20` vs `0/20`).

- **C339 (`c339_aead_tag_truncation_amp.py`)**: AEAD tag-truncation forgery amplification (12-bit tag) vs. full 128-bit tag (`5/5` vs `0/5`).
- **C340 (`c340_ecdh_twist_confinement.py`)**: x-Only ECDH quadratic-twist confinement attack vs. twist-secure Curve25519 (`5/5` vs `0/5`).
- **C341 (`c341_iot_batch_gcd_shared_prime.py`)**: Embedded IoT shared-entropy RSA multi-target batch-GCD recovery vs. CSPRNG primes (`5/5` vs `0/5`).
- **C342 (`c342_hkdf_low_entropy_pin_misuse.py`)**: HKDF-Extract low-entropy PIN misuse vs. high-entropy 256-bit IKM (`20/20` vs `0/20`).
- **C343 (`c343_tls13_keyupdate_seq_reset.py`)**: TLS 1.3 KeyUpdate non-atomic sequence-reset nonce reuse vs. atomic RFC 8446 KeyUpdate (`20/20` vs `0/20`).
- **C344 (`c344_groth16_proof_malleability.py`)**: Groth16 zk-SNARK proof malleability (scalar re-randomization) vs. public nullifier deduplication (`20/20` vs `0/20`).
- **C345 (`c345_ed25519_unclamped_identity_key.py`)**: Ed25519 / Schnorr unclamped order-multiple scalar identity-key forgery vs. small-order rejection (`20/20` vs `0/20`).
- **C346 (`c346_merkle_ots_missing_adrs.py`)**: Merkle hash-based OTS missing leaf-index (`ADRS`) binding swap attack vs. FIPS 205 `ADRS` binding (`20/20` vs `0/20`).

- **C347 (`c347_dnssec_nsec_zone_walking.py`)**: DNSSEC NSEC cleartext zone-walking enumeration vs. NSEC3 salted-hash chain (`10/10` vs `0/10`).
- **C348 (`c348_bleichenbacher_si_narrowing.py`)**: RSA-PKCS#1 v1.5 Bleichenbacher adaptive `s_i` interval-narrowing (`> 99%` reduction) vs. implicit-rejection RSA-KEM (`5/5` vs `0/5`).
- **C349 (`c349_handshake_transcript_downgrade.py`)**: TLS / SSH cipher-suite downgrade via missing handshake transcript hash vs. full transcript signing (`20/20` vs `0/20`).
- **C350 (`c350_milestone_integrity_gate.py`)**: 350-challenge milestone integrity gate (`>= 350` files, docstrings, registry, version sync, `RESULTS.json` 0 FAIL).
- **C351 (`c351_aes_xts_sector_swap_malleability.py`)**: AES-XTS disk-encryption tweak-reuse sector-swapping malleability vs. AEAD sector-ID AAD (`20/20` vs `0/20`).
- **C352 (`c352_threshold_partial_sig_sabotage.py`)**: Threshold Schnorr unverified partial-signature sabotage vs. per-share verification (`20/20` vs `0/20`).
- **C353 (`c353_lattice_sis_small_modulus_collision.py`)**: Post-quantum lattice SIS collision on small modulus (`q = 257`) vs. SHA-256 (`5/5` vs `0/5`).
- **C354 (`c354_jwt_jwk_header_injection.py`)**: JWT embedded `jwk` header self-signed key injection (CVE-2018-0114) vs. pinned server-side JWKS (`20/20` vs `0/20`).

- **C355 (`c355_tls12_triple_handshake_ems.py`)**: TLS 1.2 triple-handshake session-resumption bind vs. RFC 7627 Extended Master Secret (`20/20` vs `0/20`).
- **C356 (`c356_bidirectional_aead_nonce_clash.py`)**: Bidirectional AEAD shared-key counter nonce clash vs. directional HKDF keys (`20/20` vs `0/20`).
- **C357 (`c357_rsa_d_to_pq_miller_rabin.py`)**: RSA factoring `(N, e, d) -> (p, q)` via Miller-Rabin square-root extraction vs. public-only (`10/10` vs `0/10`).
- **C358 (`c358_zk_pool_unvalidated_root.py`)**: ZK privacy-pool unvalidated Merkle-root forgery vs. on-chain root history ring-buffer (`20/20` vs `0/20`).
- **C359 (`c359_lwr_rounding_noise_recovery.py`)**: Learning With Rounding (LWR / Saber) insufficient rounding-noise recovery vs. proper LWR ratio (`10/10` vs `0/10`).
- **C360 (`c360_ecdsa_public_only_nonce.py`)**: ECDSA public-input-only nonce (`k = H(msg)`) total key recovery vs. RFC 6979 (`20/20` vs `0/20`).
- **C361 (`c361_aead_aad_omission_replay.py`)**: AEAD unauthenticated AAD omission cross-tenant replay vs. tenant-bound AAD (`20/20` vs `0/20`).
- **C362 (`c362_tls_wildcard_rfc6125.py`)**: TLS hostname wildcard verification bypass vs. RFC 6125 single-label wildcard check (`20/20` vs `0/20`).

- **C363 (`c363_kerberos_asrep_roasting.py`)**: Kerberos AS-REP roasting (pre-auth disabled) vs. pre-auth + 256-bit AES key (`20/20` vs `0/20`).
- **C364 (`c364_rsa_oaep_label_confusion.py`)**: RSA-OAEP ignored `lHash` cross-context ciphertext confusion vs. strict `lHash` verification (`20/20` vs `0/20`).
- **C365 (`c365_vm_fork_prng_ecdsa_reuse.py`)**: Forked-VM PRNG state reuse cross-process ECDSA nonce collision vs. VM-gen-ID re-seeding (`20/20` vs `0/20`).
- **C366 (`c366_range_proof_missing_lower_bound.py`)**: Range-proof missing lower bound (`val >= 0`) negative-transfer forgery vs. unsigned 64-bit check (`20/20` vs `0/20`).
- **C367 (`c367_mlkem_cbd_noise_bias.py`)**: ML-KEM (Kyber) biased noise sampler distinguisher vs. exact zero-mean `CBD_2` (`10/10` vs `0/10`).
- **C368 (`c368_aes_gcm_forged_tag_from_h.py`)**: AES-GCM arbitrary tag forgery after nonce-reuse GHASH key `H` recovery vs. fresh unique nonce (`20/20` vs `0/20`).
- **C369 (`c369_x509_basic_constraints_ca_false.py`)**: X.509 certificate chain `BasicConstraints(CA:FALSE)` leaf-as-CA bypass vs. strict CA check (`20/20` vs `0/20`).
- **C370 (`c370_lamport_ots_complement_extraction.py`)**: Lamport OTS chosen-message 2-signature (`M, ~M`) complete private-key extraction vs. one-time key deletion (`20/20` vs `0/20`).

- **C371 (`c371_aes_cbc_zero_iv_prefix_leak.py`)**: AES-CBC static zero-IV multi-message prefix equality leak vs. fresh random 128-bit IV (`20/20` vs `0/20`).
- **C372 (`c372_rsa_imbalanced_prime_rho.py`)**: Imbalanced RSA primes (`p << q`) fast Pollard-rho factoring vs. balanced primes (`10/10` vs `0/10`).
- **C373 (`c373_ed25519_noncanonical_r_encoding.py`)**: Ed25519 / Schnorr non-canonical field encoding (`x + p`) malleability vs. RFC 8032 canonical check (`20/20` vs `0/20`).
- **C374 (`c374_wesolowski_vdf_prover_prime.py`)**: Wesolowski VDF missing Fiat-Shamir prime check (prover-chosen `l = 2` shortcut) vs. verifier-derived prime (`20/20` vs `0/20`).
- **C375 (`c375_ring_lwe_cyclic_eval_leak.py`)**: Ring-LWE cyclic (`X^n - 1`) `X = 1` evaluation leak vs. negacyclic (`X^n + 1`) ring (`10/10` vs `0/10`).
- **C376 (`c376_ecb_cookie_block_splicing.py`)**: Unauthenticated AES-ECB session-cookie block-splicing privilege escalation vs. AES-GCM (`20/20` vs `0/20`).
- **C377 (`c377_multisig_duplicate_signer_quorum.py`)**: Multisig / threshold quorum duplicate-signer bypass vs. unique-signer set deduplication (`20/20` vs `0/20`).
- **C378 (`c378_merkle_unpinned_root_forgery.py`)**: Merkle inclusion proof unpinned self-signed root forgery vs. pinned trusted root (`20/20` vs `0/20`).

- **C379 (`c379_aead_multimsg_crib_drag.py`)**: Multi-message AEAD nonce-reuse keystream crib-dragging recovery vs. unique nonces (`20/20` vs `0/20`).
- **C380 (`c380_rsa_pkcs1_short_ps_check.py`)**: RSA-PKCS#1 v1.5 missing minimum padding-length check (`len(PS) >= 8`) vs. strict RFC 8017 (`20/20` vs `0/20`).
- **C381 (`c381_mldsa_missing_ctilde_check.py`)**: ML-DSA (Dilithium) missing `c_tilde` challenge-hash recomputation forgery vs. strict `c_tilde` check (`20/20` vs `0/20`).
- **C382 (`c382_groth16_public_input_aliasing.py`)**: Groth16 / zk-SNARK public-input field aliasing (`x + P_BN254`) double-spend vs. canonical `< P_BN254` check (`20/20` vs `0/20`).
- **C383 (`c383_tls_static_stekey_fs_break.py`)**: TLS session-ticket static encryption key (`STEKey`) forward-secrecy break vs. rotated `STEKey` (`20/20` vs `0/20`).
- **C384 (`c384_hmac_long_key_equivalence.py`)**: HMAC-SHA256 long-key (`len(K) > 64`) equivalence to `SHA256(K)` vs. fixed 32-byte key (`20/20` vs `0/20`).
- **C385 (`c385_cached_ephemeral_dh_leak.py`)**: Cached server ephemeral DH key compromise vs. true per-session ephemeral keys (`20/20` vs `0/20`).
- **C386 (`c386_shamir_degenerate_zero_slope.py`)**: Shamir secret sharing degenerate zero-slope (`a_1 = 0`) single-share leak vs. uniform random coefficient (`20/20` vs `0/20`).

- **C387 (`c387_export_key_truncation_bruteforce.py`)**: Export-grade symmetric key-length truncation (12-bit key brute-force) vs. full 128-bit AES (`10/10` vs `0/10`).
- **C388 (`c388_rsa_common_modulus_bezout.py`)**: RSA multi-recipient common-modulus Bezout recovery (`gcd(e_1, e_2) = 1`) vs. distinct moduli (`20/20` vs `0/20`).
- **C389 (`c389_ntru_noninvertible_f_ntt.py`)**: NTRU / Falcon non-invertible secret polynomial `f` NTT-zero fault vs. strict invertibility check (`10/10` vs `0/10`).
- **C390 (`c390_zk_public_nullifier_linkability.py`)**: ZK privacy-pool public-only nullifier linkability vs. secret-bound nullifier (`20/20` vs `0/20`).
- **C391 (`c391_truncated_kdf_key_collision.py`)**: Truncated 16-bit KDF output multi-user key collision vs. full 256-bit HKDF (`5/5` vs `0/5`).
- **C392 (`c392_schnorr_identity_point_bypass.py`)**: Schnorr / EdDSA missing identity-point rejection (`R = O`, `pk = O`, `s = 0`) vs. strict check (`20/20` vs `0/20`).
- **C393 (`c393_ct_sct_unpinned_log_forgery.py`)**: Certificate Transparency (CT) missing pinned log-key SCT forgery vs. pinned CT log keys (`20/20` vs `0/20`).
- **C394 (`c394_wots_missing_checksum_forgery.py`)**: WOTS+ missing checksum-chain verification forward-hash forgery vs. full checksum chains (`20/20` vs `0/20`).
- **C395 (`c395_elgamal_small_subgroup_confinement.py`)**: ElGamal/DH small-subgroup confinement CRT private-key recovery vs. prime-order subgroup validation (`y^q == 1`).
- **C396 (`c396_aes_gcm_siv_polyval_key_reuse_forgery.py`)**: AES-GCM-SIV/POLYVAL auth-key `H` recovery and tag forgery under nonce/subkey reuse vs. per-nonce KDF isolation.
- **C397 (`c397_bls_rogue_key_pop_missing.py`)**: BLS aggregate signature rogue-key cancellation forgery vs. Proof-of-Possession (PoP) registration verification.
- **C398 (`c398_shamir_unverified_share_cheating.py`)**: Shamir Secret Sharing Tompa-Woll cheater delta bias vs. Feldman VSS commitment verification.
- **C399 (`c399_kyber_fo_implicit_rejection_oracle.py`)**: ML-KEM/Kyber FO explicit-rejection decapsulation oracle secret recovery vs. constant-time implicit rejection.
- **C400 (`c400_quadricentennial_milestone_gate.py`)**: Quadricentennial milestone meta-gate enforcing `>= 400` challenges, `0` failures, and version sync.
- **C401 (`c401_plonk_fiat_shamir_missing_public_inputs.py`)**: PLONK Fiat-Shamir missing public-input binding (Frozen Heart) forgery vs. full-transcript domain-separated binding.
- **C402 (`c402_hkdf_expand_info_ambiguity_confusion.py`)**: HKDF-Expand raw `info` concatenation cross-context key collision vs. canonical length-prefixed encoding.
- **C403 (`c403_siphash_key_recovery_short_rounds.py`)**: Reduced-round SipHash (`c=0, d=0`) 100% differential collision vs. full SipHash-2-4.
- **C404 (`c404_format_preserving_ff1_small_domain_cycle.py`)**: Small-domain FPE static-tweak codebook recovery vs. unique per-record tweak binding.
- **C405 (`c405_opaque_pake_unmasked_oprf_offline_dict.py`)**: OPAQUE/OPRF unblinded client offline dictionary & cross-account linkability vs. multiplicative blinding.
- **C406 (`c406_vrf_ecvrf_nonunique_cofactor_grinding.py`)**: ECVRF non-unique output grinding via low-order torsion point vs. prime-order subgroup validation.
- **C407 (`c407_noise_protocol_rekey_nonce_wraparound.py`)**: Noise Protocol nonce-counter wraparound keystream reuse vs. strict ceiling + automatic `Rekey()`.
- **C408 (`c408_argon2_zero_salt_lane_collision.py`)**: Memory-hard KDF static-salt/low-cost TMTO precomputation vs. unique 16-byte CSPRNG salts + strong scrypt cost.
- **C409 (`c409_mls_treekem_stale_leaf_key_reuse.py`)**: MLS TreeKEM stale-path removal PCS bypass vs. fresh direct-path secret rotation.
- **C410 (`c410_threshold_ecdsa_gg18_missing_paillier_range_proof.py`)**: Threshold ECDSA (GG18/BitForge-style) missing Paillier MtA range proof binary-search key extraction vs. strict ZK range proof.
- **C411 (`c411_ckks_fhe_li_micciancio_key_recovery.py`)**: CKKS approximate FHE unflooded decryption exact-error linear key recovery (Li-Micciancio) vs. post-decryption flooding noise.
- **C412 (`c412_signal_x3dh_missing_opk_replay.py`)**: Signal X3DH stripped-OPK initial handshake replay deriving identical root key vs. `(IK_A, EK_A)` replay cache.
- **C413 (`c413_bulletproofs_unconstrained_bit_decomposition.py`)**: Bulletproofs range-proof missing Booleanity constraint `b*(b-1)=0` infinite-mint negative-amount forgery vs. full bit-wire constraint.
- **C414 (`c414_frost_threshold_schnorr_drijvers_parallel_attack.py`)**: FROST / MuSig1 unbound parallel-session nonce linearity key extraction vs. per-participant binding factor `rho_i`.
- **C415 (`c415_poseidon_sponge_capacity_overwrite_collision.py`)**: ZK-friendly sponge (Poseidon) capacity-lane overwrite instant collision vs. rate-only absorption.
- **C416 (`c416_blind_rsa_unblinded_factor_oracle_forgery.py`)**: Textbook Blind RSA homomorphic multiplicative forgery `S(m1*m2)` vs. RFC 9474 RSABSSA randomized PSS encoding.
- **C417 (`c417_aes_ocb2_minimal_block_forgery.py`)**: AES-OCB2 Inoue-Minematsu 1-block forgery (`p=1.0`) vs. OCB3 domain-separated tag.
- **C418 (`c418_verifiable_delay_function_pietrzak_soundness_bug.py`)**: Pietrzak VDF unpinned midpoint & sign-flip forgery vs. canonical midpoint-bound Fiat-Shamir verification.
- **C419 (`c419_chacha20_poly1305_invisible_salamanders.py`)**: AEAD non-key-committing "Invisible Salamanders" dual-key ciphertext vs. CTX key-committing tag.
- **C420 (`c420_falcon_ggh_parallelepiped_signature_leak.py`)**: GGH/NTRUSign parallelepiped transcript covariance leak (Nguyen-Regev) vs. isotropic Gaussian rejection sampling.
- **C421 (`c421_ring_signature_missing_key_image_double_spend.py`)**: Linkable ring signature torsion key-image double-spend vs. prime-order subgroup validation.
- **C422 (`c422_psi_ecdh_malicious_client_set_probing.py`)**: ECDH-PSI static-key membership probing vs. ephemeral per-session server secret rotation.
- **C423 (`c423_bike_qc_mdpc_decoding_failure_gjs_oracle.py`)**: BIKE/QC-MDPC decoding-failure distance-spectrum key recovery (GJS) vs. constant-time FO implicit rejection.
- **C424 (`c424_hpke_export_empty_context_cross_protocol.py`)**: HPKE (RFC 9180) empty exporter context cross-protocol key collision vs. domain-separated exporter labels.
- **C425 (`c425_webauthn_fido2_missing_rp_id_hash_phishing.py`)**: WebAuthn/FIDO2 missing `rpIdHash` & `UP` flag phishing acceptance vs. strict `rpIdHash` verification.
- **C426 (`c426_ot_chou_orlandi_missing_sender_check.py`)**: Chou-Orlandi Simplest OT missing receiver point validation (`B=1`, `B=A`) vs. prime-subgroup exclusion check.
- **C427 (`c427_kzg_missing_trusted_setup_tau_leak.py`)**: KZG polynomial commitment toxic-waste `tau` fake opening forgery vs. multi-party Powers-of-Tau ceremony.
- **C428 (`c428_tpm_ek_ak_missing_aik_quote_nonce_replay.py`)**: TPM 2.0 Remote Attestation quote replay without `extraData` nonce check vs. strict nonce+PCR verification.
- **C429 (`c429_uov_multivariate_oil_subspace_linear_leak.py`)**: Balanced Oil & Vinegar (`v=o`) Kipnis-Shamir invariant oil-subspace leak vs. unbalanced UOV (`v=2o`).
- **C430 (`c430_sse_deterministic_trapdoor_frequency_inference.py`)**: Deterministic SSE posting-list frequency-analysis keyword recovery vs. uniform-bucket padding.
- **C431 (`c431_ssh_terrapin_prefix_truncation_cve_2023_48795.py`)**: SSH Terrapin (CVE-2023-48795) sequence-number prefix truncation stripping `EXT_INFO` vs. `strict kex`.
- **C432 (`c432_paillier_threshold_missing_zero_share_check.py`)**: Threshold decryption corrupted partial share bias without ZK proof vs. Chaum-Pedersen DLEQ verification.
- **C433 (`c433_spake2_missing_identity_transcript_ukc.py`)**: SPAKE2 PAKE missing peer-identity transcript binding (UKS/reflection) vs. RFC 9382 canonical identity-bound transcript.
- **C434 (`c434_eddsa_batch_verify_small_weight_cancellation.py`)**: EdDSA/Schnorr unit-weight batch verification `+/-delta` error cancellation vs. fresh CSPRNG random weights.
- **C435 (`c435_ct_barrett_kyber_mod_reduce.py`)**: Constant-time C++20 Kyber/ML-KEM Barrett reduction (`c_ct_barrett_reduce_q3329`, `32769/32769` exact mod 3329).
- **C436 (`c436_ct_secure_zeroize_dead_store.py`)**: Compiler-safe C++20 `c_ct_secure_zeroize` (volatile + memory barrier anti-DSE) across 9 buffer sizes.
- **C437 (`c437_ct_select_u64_cmov_mask.py`)**: Branchless C++20 `c_ct_ge_u64` & `c_ct_clamp_u64` verified across 64-bit boundaries and 5,000 random triples.
- **C438 (`c438_ct_poly_ntt_butterfly_kyber.py`)**: Branchless C++20 `c_ct_kyber_ntt_butterfly` verified across 10,000 random `(a, b, zeta)` triples mod 3329.
- **C439 (`c439_verkle_tree_ipa_missing_domain_sep.py`)**: Verkle Tree / IPA missing role+depth domain separation inner/leaf collision vs. explicit domain-separated commitments.
- **C440 (`c440_cose_cbor_duplicate_map_key_bypass.py`)**: COSE/CBOR duplicate map-key header smuggling across parser mismatch vs. strict RFC 8949 duplicate-key rejection.
- **C441 (`c441_wireguard_cookie_reply_mac1_dos_bypass.py`)**: WireGuard-style DoS handshake flood without `mac2` cookie vs. stateless rotating-secret cookie verification.
- **C442 (`c442_acorn_ascon_nonce_misuse_state_recovery.py`)**: Ascon / duplex-sponge AEAD nonce-reuse first-block keystream leak vs. SIV synthetic nonce derivation.
- **C443 (`c443_ct_dilithium_mod_reduce.py`)**: Branchless C++20 Dilithium/ML-DSA modular reduction (`c_ct_reduce_q8380417`, `20,013` exact checks).
- **C444 (`c444_ct_gf256_aes_mul.py`)**: Table-free branchless C++20 AES GF(2^8) multiplication (`c_ct_gf256_mul`, exhaustive `65,536/65,536`).
- **C445 (`c445_ct_chacha20_quarter_round.py`)**: Branchless C++20 ChaCha20 ARX quarter-round (`c_ct_chacha20_qr`, RFC 8439 vector + `5,000` random states).
- **C446 (`c446_ct_asm_expanded_symbol_gate.py`)**: Expanded `verify-ct-asm` gate verifying all 21 scalar `c_ct_*` symbols compile with `0 jcc`.
- **C447 (`c447_shamir_zero_x_coordinate_secret_leak.py`)**: Shamir VSS 0-indexed `x=0` share leaking `f(0)=S` directly vs. 1-indexed non-zero coordinate validation.
- **C448 (`c448_saml_xml_signature_wrapping_xsw.py`)**: SAML / XML-DSig Signature Wrapping (XSW) doc-order vs. ref-ID confusion vs. strict single-ref verification.
- **C449 (`c449_double_ratchet_skipped_key_dos.py`)**: Signal Double Ratchet unbounded skipped-message-key DoS vs. `MAX_SKIP=1000` ceiling.
- **C450 (`c450_kerberos_asrep_roasting_preauth_disabled.py`)**: Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) offline cracking vs. `PA-ENC-TIMESTAMP` pre-auth enforcement.
- **C451 (`c451_ct_x25519_scalar_clamp.py`)**: Branchless C++20 RFC 7748 X25519 scalar clamping (`c_ct_x25519_clamp_scalar`, `5,000` scalars).
- **C452 (`c452_ct_cmov_bytes_mask.py`)**: Masked C++20 CT byte-array conditional copy (`c_ct_cmov_bytes`, `1,000` random buffers).
- **C453 (`c453_ct_parity_u64_branchless.py`)**: Branchless C++20 64-bit XOR-fold parity (`c_ct_parity_u64`, `10,009` checks).
- **C454 (`c454_ct_abs_i64_branchless.py`)**: Branchless C++20 signed 64-bit `abs` (`c_ct_abs_i64`, `10,009` checks; `verify-ct-asm` expanded to 24 `0 jcc` symbols).
- **C455 (`c455_dnssec_nsec_zone_walking.py`)**: DNSSEC `NSEC` plaintext zone-walking enumeration vs. salted `NSEC3` (RFC 5155).
- **C456 (`c456_oauth2_pkce_downgrade_bypass.py`)**: OAuth 2.0 PKCE `plain` downgrade & missing verifier bypass vs. strict `S256` enforcement.
- **C457 (`c457_bip32_nonhardened_parent_key_recovery.py`)**: BIP-32 HD wallet non-hardened child-to-parent master key recovery vs. hardened derivation (`i >= 2^31`).
- **C458 (`c458_acme_http01_missing_key_auth_thumbprint.py`)**: ACME (RFC 8555) HTTP-01 missing JWK thumbprint binding hijack vs. full key-authorization verification.
- **C459 (`c459_ct_sha256_round_step.py`)**: Branchless C++20 FIPS 180-4 SHA-256 round step (`c_ct_sha256_round_step`, `5,000` random states).
- **C460 (`c460_ct_keccak_chi_row.py`)**: Branchless C++20 FIPS 202 Keccak-f[1600] Chi row step (`c_ct_keccak_chi_row`, `10,000` 320-bit rows).
- **C461 (`c461_ct_bitrev_bswap64.py`)**: Branchless C++20 64-bit bit-reversal (`c_ct_bitrev64`, `10,006` exact & involution checks).
- **C462 (`c462_ct_cneg_mod64.py`)**: Branchless C++20 conditional modular negation (`c_ct_cneg_mod64`, `10,010` checks; `verify-ct-asm` expanded to 28 `0 jcc` symbols).
- **C463 (`c463_lagrange_duplicate_index_zero_div.py`)**: Threshold Lagrange duplicate-index combiner crash vs. distinct non-zero index validation.
- **C464 (`c464_age_stanza_file_key_reuse_cross_file.py`)**: Hybrid file-encryption (`age`-style) reused `file_key`+nonce chunk-0 leak vs. per-file CSPRNG keys.
- **C465 (`c465_webauthn_signcount_rollback_clone.py`)**: WebAuthn / Passkey `signCount` rollback clone bypass vs. strict monotonic counter enforcement.
- **C466 (`c466_ntlm_relay_missing_mic_channel_binding.py`)**: NTLMv2 relay across TLS sessions without CBT vs. EPA TLS Channel-Binding Token verification.
- **C467 (`c467_smart_anomalous_curve_padic_dlog.py`)**: Smart's p-adic Hensel-lift attack solving ECDLP in O(log p) on anomalous curves (`#E(F_p) = p`) vs. non-anomalous validation.
- **C468 (`c468_merkle_hellman_knapsack_lll_recovery.py`)**: Merkle-Hellman low-density (`d < 0.941`) superincreasing knapsack inversion vs. modern lattice KEMs.
- **C469 (`c469_rsa_boneh_glenn_partial_key_exposure_lsb.py`)**: RSA partial key exposure (known LSBs of `d` factoring `N` via Boneh-Durfee-Frankel relation).
- **C470 (`c470_ecdsa_polynonce_quadratic_relation_recovery.py`)**: ECDSA affine/polynonce recurrence algebraic key recovery vs. RFC 6979 deterministic nonces.
- **C471 (`c471_aes_impossible_differential_4round_distinguisher.py`)**: Reduced-round AES MDS impossible-zero differential distinguisher vs. random/full-round AES.
- **C472 (`c472_salsa20_differential_bias_3round_distinguisher.py`)**: Reduced-round Salsa20/1 differential bias distinguisher (`200/200`) vs. full Salsa20/20 (`0/200`).
- **C473 (`c473_rsa_wiener_large_e_continued_fractions.py`)**: Small-`d` 1024-bit RSA continued-fraction factoring (Wiener) vs. standard `e=65537`.
- **C474 (`c474_pedersen_commitment_discrete_log_trapdoor_break.py`)**: Pedersen commitment known `log_g(h)` trapdoor equivocation vs. NUMS hash-to-group generator.
- **C475 (`c475_pollard_kangaroo_bounded_dlog.py`)**: Pollard's Kangaroo (Lambda) bounded-range DLOG recovery in `O(sqrt(W))` vs. full-range 256-bit scalars.
- **C476 (`c476_babystep_giantstep_ecdlp_small_subgroup.py`)**: Shanks Baby-Step Giant-Step (BSGS) exact ECDLP solver on `E(F_65537)` vs. 256-bit curves.
- **C477 (`c477_williams_p_plus_1_lucas_factoring.py`)**: Williams' `p+1` Lucas-sequence factoring of RSA modulus with smooth `p+1` vs. strong primes.
- **C478 (`c478_berlekamp_massey_lfsr_keystream_recovery.py`)**: Berlekamp-Massey exact degree-16 LFSR synthesis from `2L` bits predicting `100/100` future bits.
- **C479 (`c479_rc4_fluhrer_mantin_shamir_key_bias.py`)**: RC4 Mantin-Shamir second-byte bias (`P(Z_2=0) ~ 2/256`) distinguisher vs. uniform stream.
- **C480 (`c480_elgamal_malleable_ciphertext_homomorphism.py`)**: ElGamal multiplicative ciphertext malleability CCA decryption vs. ECIES MAC authentication.
- **C481 (`c481_rsa_rabin_chosen_ciphertext_root_factoring.py`)**: Rabin cryptosystem CCA square-root factoring via `gcd(r - s, N)` vs. Rabin-OAEP padding.
- **C482 (`c482_ecdsa_lattice_biased_msb_hnp_2d.py`)**: ECDSA Hidden Number Problem (HNP) 2D Lagrange-Gauss lattice reduction key recovery from MSB-biased nonces.
- **C483 (`c483_ecdsa_psychic_signature_zero_r_cve_2022_21449.py`)**: Java Psychic Signatures (CVE-2022-21449) forging ANY ECDSA signature with `(0, 0)` vs. strict `1 <= r, s < n`.
- **C484 (`c484_rsa_bleichenbacher_06_cube_root_forge.py`)**: Bleichenbacher '06 forging RSA-2048 `e=3` signatures via integer cube root (zero key knowledge) vs. strict PKCS#1 v1.5.
- **C485 (`c485_crime_breach_compression_oracle_secret_recovery.py`)**: CRIME / BREACH decrypting AES-256-GCM traffic byte-by-byte via ciphertext length alone vs. disabling compression.
- **C486 (`c486_dsks_ecdsa_public_key_recovery_claim.py`)**: Duplicate-Signature Key Selection (DSKS) crafting `pk_bob != pk_alice` verifying Alice's exact `(r, s)` vs. `H(pk || m)`.
- **C487 (`c487_merkle_damgard_herding_nostradamus_attack.py`)**: Kelsey-Kohno Nostradamus/Herding attack funneling post-event prefix into a pre-committed hash via 16-leaf diamond.
- **C488 (`c488_polyglot_collision_dual_execution_branch.py`)**: Polyglot hash collision executing opposite payloads under the exact same weak-MD digest vs. SHA-256.
- **C489 (`c489_shamir_blind_homomorphic_secret_mutation.py`)**: Shamir blind homomorphic share transformation mutating `S -> 2S+777` without reconstructing `S` vs. Feldman VSS.
- **C490 (`c490_quantum_grover_amplitude_amplification_sqrt_search.py`)**: Grover's quantum amplitude amplification finding a 10-bit key in 25 queries (`p > 0.999` vs. `0.024` classical).
- **C491 (`c491_aes_ecb_penguin_structural_leak.py`)**: The ECB Penguin leaking 64/64 silhouette pixels through unbroken AES-256 vs. randomized-IV CTR.
- **C492 (`c492_rsa_parity_lsb_binary_search_decrypt.py`)**: 1-bit RSA parity oracle decrypting 256-bit RSA ciphertext via binary search vs. RSA-OAEP.
- **C493 (`c493_joux_multicollision_2k_collisions_in_k_steps.py`)**: Joux's multicollision building `2^16 = 65,536` colliding messages in 16 steps vs. SHA-256.
- **C494 (`c494_sha1_shambles_chosen_prefix_cert_collision.py`)**: Chosen-prefix certificate collision with predictable CA serials vs. 64-bit CSPRNG serials + SHA-256.
- **C495 (`c495_aes_gcm_short_tag_truncation_forgery.py`)**: Truncated 12-bit AES-GCM tag forgery (Ferguson principle) vs. full 128-bit tags.
- **C496 (`c496_ecdh_twist_security_invalid_curve_leak.py`)**: Quadratic-twist CRT private-key extraction using off-curve points vs. on-curve/twist-secure validation.
- **C497 (`c497_bellcore_single_bit_fault_factors_rsa.py`)**: Single-bit RAM fault in `sq` factoring 512-bit RSA in 1 GCD (Bellcore) vs. verify-before-release.
- **C498 (`c498_zip_crc32_known_plaintext_key_recovery.py`)**: Legacy PKZIP Biham-Kocher backward CRC32+LCG 96-bit key-state inversion from 12 known bytes.
- **C499 (`c499_rsa_coppersmith_franklin_reiter_affine_gcd.py`)**: Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD.
- **C500 (`c500_quincentennial_milestone_gate.py`)**: Quincentennial Milestone Integrity & Coverage Gate (C1-C500).
- **C501 (`c501_fhe_bgv_noise_flooding_overflow_wrap.py`)**: BGV/BFV FHE Noise-Budget Overflow Wraparound Decryption Corruption.
- **C502 (`c502_zk_snark_underconstrained_iszero_gadget.py`)**: ZK-SNARK Underconstrained IsZero Gadget Witness Forgery.
- **C503 (`c503_zk_stark_fri_low_degree_grinding_weak_pow.py`)**: STARK FRI Low-Degree Proof Grinding Without PoW Nonce.
- **C504 (`c504_pairing_bls12_381_subgroup_check_missing.py`)**: Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery.
- **C505 (`c505_ecdsa_sighash_single_bug_bitcoin_zero_hash.py`)**: Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug.
- **C506 (`c506_rsa_roca_coppersmith_primorial_fingerprint.py`)**: ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting.
- **C507 (`c507_aes_cbc_lucky13_mac_then_encrypt_timing.py`)**: Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing.
- **C508 (`c508_tls_drown_sslv2_bleichenbacher_cross_protocol.py`)**: DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack.
- **C509 (`c509_tls_logjam_512bit_export_dh_downgrade.py`)**: Logjam (CVE-2015-4000) 512-bit Export DH Downgrade & Precomputation.
- **C510 (`c510_tls_freak_export_rsa_512_factoring.py`)**: FREAK (CVE-2015-0204) Export RSA-512 Key-Exchange Downgrade.
- **C511 (`c511_jwt_kid_sql_injection_key_confusion.py`)**: JWT `kid` Header Path-Traversal / SQLi Key Confusion.
- **C512 (`c512_jwt_jku_untrusted_jwks_ssrf_forgery.py`)**: JWT `jku` Untrusted JWKS URL Forgery.
- **C513 (`c513_pgp_efail_cfb_malleability_exfiltration.py`)**: EFAIL OpenPGP CFB Gadget Malleability Exfiltration.
- **C514 (`c514_ssh_cbc_plaintext_recovery_cpni_2008.py`)**: SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle.
- **C515 (`c515_hmac_truncated_1byte_timing_oracle.py`)**: 8-Bit Truncated MAC Online Forgery (1/256 Success).
- **C516 (`c516_x509_null_byte_cn_spoofing_moxie.py`)**: X.509 Null-Byte CommonName Spoofing (`bank.com.evil.com`).
- **C517 (`c517_ecdsa_minerva_bitlength_timing_hnp.py`)**: Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing Leak.
- **C518 (`c518_tpm_fail_ecdsa_timing_leak.py`)**: TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel.
- **C519 (`c519_kyber_slash_division_timing_oracle.py`)**: KyberSlash Variable-Time Division in ML-KEM Decapsulation.
- **C520 (`c520_rsa_marvin_pkcs1_v15_timing_oracle.py`)**: Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression.
- **C521 (`c521_aes_xts_sector_tweak_reuse_malleability.py`)**: Disk Encryption AES-XTS Snapshot-Diff Malleability.
- **C522 (`c522_ecdsa_secp256k1_endomorphism_glv_check.py`)**: secp256k1 GLV Endomorphism Cube-Root-of-Unity Verification.
- **C523 (`c523_ed25519_zip215_cofactor_ambiguity_split.py`)**: Ed25519 ZIP-215 vs. Strict Consensus Chain-Split Edge Case.
- **C524 (`c524_schnorr_taproot_tweak_missing_even_y.py`)**: BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch.
- **C525 (`c525_post_quantum_hybrid_combiner_downgrade.py`)**: Hybrid PQ+Classical KEM Combiner Missing Transcript Binding.
- **C526 (`c526_rsa_bleichenbacher_million_msg_interval_shrink.py`)**: Bleichenbacher Million-Message Interval Shrinkage.
- **C527 (`c527_ecdsa_ladderleak_1bit_nonce_fourier.py`)**: ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery.
- **C528 (`c528_chacha20_poly1305_r_clamp_verification.py`)**: RFC 8439 Poly1305 Key-Clamping Bitmask Verification.
- **C529 (`c529_x25519_all_zero_shared_secret_check.py`)**: RFC 7748 X25519 All-Zero Low-Order Shared Secret Rejection.
- **C530 (`c530_ed448_goldilocks_cofactor_4_validation.py`)**: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection.
- **C531 (`c531_secp256r1_invalid_point_infinity_bypass.py`)**: NIST P-256 Point-at-Infinity Public Key Verification Bypass.
- **C532 (`c532_tls13_0rtt_replay_anti_replay_cache.py`)**: TLS 1.3 0-RTT Early-Data Replay Attack vs. Single-Use Ticket Cache.
- **C533 (`c533_quic_initial_packet_amplification_3x_cap.py`)**: QUIC (RFC 9000) Anti-Amplification 3x Limit Bypass.
- **C534 (`c534_dtls_cookie_exchange_stateless_dos.py`)**: DTLS 1.3 Stateless HelloRetryRequest Cookie DoS Protection.
- **C535 (`c535_http3_qpack_compression_breach_sidechannel.py`)**: HTTP/3 QPACK Dynamic-Table Compression Side-Channel.
- **C536 (`c536_grpc_mtls_missing_san_uri_verification.py`)**: mTLS / SPIFFE Missing SAN URI Identity Verification.
- **C537 (`c537_ocsp_stapling_expired_response_replay.py`)**: OCSP Stapling Expired `nextUpdate` Revoked-Cert Replay.
- **C538 (`c538_crl_missing_crl_number_rollback.py`)**: X.509 CRL Rollback Attack via Ignored `cRLNumber`.
- **C539 (`c539_ct_gossip_split_view_sth_equivocation.py`)**: Certificate Transparency Split-View STH Equivocation Detection.
- **C540 (`c540_sigstore_fulcio_rekor_missing_inclusion.py`)**: Sigstore / Rekor Missing Transparency-Log Inclusion Proof.
- **C541 (`c541_tuf_freeze_attack_missing_timestamp_exp.py`)**: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry.
- **C542 (`c542_tuf_mix_and_match_snapshot_mismatch.py`)**: TUF Mix-and-Match Attack Without Snapshot Metadata Binding.
- **C543 (`c543_slsa_provenance_unpinned_builder_id.py`)**: SLSA Build Provenance Unpinned `builder.id` Spoofing.
- **C544 (`c544_cosign_keyless_missing_oidc_issuer_pin.py`)**: Keyless Cosign Missing OIDC Issuer & Subject Pinning.
- **C545 (`c545_hsm_pkcs11_cka_extractable_wrap_leak.py`)**: PKCS#11 HSM `CKA_WRAP` + `CKA_DECRYPT` Key-Extraction Conflict.
- **C546 (`c546_sgx_enclave_missing_mrenclave_check.py`)**: TEE / SGX Remote Attestation Missing `MRENCLAVE` Pinning.
- **C547 (`c547_amd_sev_snp_missing_tcb_version_check.py`)**: AMD SEV-SNP Attestation Missing Minimum `TCB_VERSION` Check.
- **C548 (`c548_smartcard_emv_pin_verify_mitm_bypass.py`)**: EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify Spoofing.
- **C549 (`c549_bluetooth_ble_knob_entropy_downgrade.py`)**: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade.
- **C550 (`c550_milestone_integrity_gate.py`)**: 550-Challenge Milestone Integrity & Coverage Gate (C1-C550).
- **C551 (`c551_wpa3_dragonblood_timing_sidechannel.py`)**: WPA3 Dragonblood (CVE-2019-9494) SAE Hunt-and-Peck Timing Leak.
- **C552 (`c552_wpa2_krack_ptk_nonce_reinstall_zero.py`)**: WPA2 KRACK (CVE-2017-13077) 4-Way Handshake Message-3 Nonce Reset.
- **C553 (`c553_macsec_pn_exhaustion_sak_rotation.py`)**: MACsec (802.1AE) 32-Bit Packet-Number Exhaustion Without XPN/SAK Rotation.
- **C554 (`c554_ipsec_ikev2_null_auth_downgrade.py`)**: IPsec IKEv2 Missing `AUTH` Payload Method Pinning.
- **C555 (`c555_bgpsec_rpki_roa_missing_maxlength.py`)**: RPKI ROA `maxLength` Sub-Prefix Hijack Validation.
- **C556 (`c556_tor_onion_v3_key_blinding_unlinkability.py`)**: Tor v3 Onion Service Periodic Key Blinding Unlinkability.
- **C557 (`c557_zcash_sapling_diversified_base_check.py`)**: Zcash Sapling Diversified Generator Non-Identity Check.
- **C558 (`c558_monero_bulletproof_plus_transcript_sep.py`)**: Monero Bulletproofs+ Multi-Output Transcript Domain Separation.
- **C559 (`c559_ethereum_ecrecover_zero_address_bypass.py`)**: Ethereum `ecrecover` Returning `0x0` Address Bypass.
- **C560 (`c560_eip712_missing_chainid_cross_chain_replay.py`)**: EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay.
- **C561 (`c561_erc2612_permit_missing_nonce_replay.py`)**: ERC-2612 `permit()` Missing Nonce Increment Replay.
- **C562 (`c562_solana_ed25519_sysvar_missing_program_id.py`)**: Solana Ed25519 Precompile Missing Instruction Program-ID Check.
- **C563 (`c563_cosmos_ibc_light_client_untrusted_header.py`)**: IBC Light Client Missing Trust-Period Expiry Check.
- **C564 (`c564_starknet_cairo_pedersen_shift_point.py`)**: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding.
- **C565 (`c565_circom_eddsa_babyjubjub_cofactor_8.py`)**: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA.
- **C566 (`c566_halo2_ipa_missing_blind_zero_knowledge.py`)**: Halo2 / IPA Polynomial Commitment Missing Blinding Factor.
- **C567 (`c567_nova_folding_missing_cross_term_commit.py`)**: Nova IVC Folding Scheme Missing Cross-Term `T` Commitment.
- **C568 (`c568_groth16_malleability_r_s_rescaling.py`)**: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling.
- **C569 (`c569_plonk_permutation_copy_constraint_missing.py`)**: PLONK Missing Copy-Constraint Wiring Forgery.
- **C570 (`c570_lookup_plookup_missing_table_commitment.py`)**: Plookup / Caulk Missing Preprocessed Table Commitment Binding.
- **C571 (`c571_dilithium_mldsa_hint_weight_overflow.py`)**: ML-DSA (FIPS 204) Signature Hint-Vector Weight Overflow Forgery.
- **C572 (`c572_falcon_ffsampling_floating_point_drift.py`)**: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift.
- **C573 (`c573_sphincs_slh_dsa_fors_few_time_reuse.py`)**: SLH-DSA (FIPS 205) FORS Few-Time Signature Index Reuse.
- **C574 (`c574_xmss_stateful_ots_index_rollback_vm.py`)**: XMSS / LMS Stateful Hash-Based Signature VM-Snapshot Index Rollback.
- **C575 (`c575_classic_mceliece_goppa_support_leak.py`)**: Classic McEliece Secret Goppa Support Permutation Leakage.
- **C576 (`c576_hqc_decryption_failure_amplification.py`)**: HQC Code-Based KEM Multi-Ciphertext Decoding Failure Check.
- **C577 (`c577_sqisign_isogeny_backtracking_leak.py`)**: SQIsign Isogeny Signature Backtracking-Step Leakage.
- **C578 (`c578_fhe_tfhe_bootstrapping_lut_noise.py`)**: TFHE Programmable Bootstrapping Test-Polynomial Rounding Margin.
- **C579 (`c579_mpc_spdz_missing_mac_check_active_cheat.py`)**: SPDZ Dishonest-Majority MPC Missing Global MAC Check.
- **C580 (`c580_garbled_circuits_free_xor_delta_lsb.py`)**: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement.
- **C581 (`c581_oblivious_ram_path_oram_stash_overflow.py`)**: Path ORAM Stash-Size Side-Channel Leakage.
- **C582 (`c582_differential_privacy_laplace_float_snap.py`)**: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov).
- **C583 (`c583_federated_learning_gradient_inversion_dlg.py`)**: Federated Learning Deep Leakage from Gradients (Single-Batch Inversion).
- **C584 (`c584_blind_ecdsa_ros_concurrent_sessions.py`)**: Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions).
- **C585 (`c585_vdf_wesolowski_small_order_element_forgery.py`)**: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery.
- **C586 (`c586_accumulators_rsa_missing_coprime_poe.py`)**: RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check.
- **C587 (`c587_verifiable_encryption_missing_dleq_binding.py`)**: Verifiable Encryption Missing Ciphertext-to-Commitment Binding.
- **C588 (`c588_group_signature_revocation_list_bypass.py`)**: Group Signature Missing Revocation-List Check.
- **C589 (`c589_attribute_based_encryption_collusion_test.py`)**: ABE (CP-ABE) User Collusion Resistance Randomization Check.
- **C590 (`c590_proxy_reencryption_bidirectional_abuse.py`)**: Proxy Re-Encryption (PRE) Unintended Bidirectional Key Reversal.
- **C591 (`c591_timelock_puzzle_rsw_missing_phi_wipe.py`)**: RSW Time-Lock Puzzle Leaked `phi(N)` Trapdoor Bypass.
- **C592 (`c592_commit_reveal_front_running_missing_salt.py`)**: Commit-Reveal Auction Front-Running Without High-Entropy Salt.
- **C593 (`c593_sealed_bid_auction_missing_deposit_abort.py`)**: Sealed-Bid Commit-Reveal Free-Option Abort Attack.
- **C594 (`c594_randomness_beacon_last_revealer_bias.py`)**: Commit-Reveal Randomness Beacon Last-Revealer 1-Bit Bias.
- **C595 (`c595_threshold_bls_dkg_missing_complaint_phase.py`)**: Threshold BLS DKG Missing Complaint / Qualification Phase.
- **C596 (`c596_secret_sharing_proactive_refresh_zero_poly.py`)**: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug.
- **C597 (`c597_hw_aes_cache_evict_reload_t_table.py`)**: AES T-Table Cache-Timing Side-Channel vs. Constant-Time Bit-Sliced / AES-NI.
- **C598 (`c598_spectre_v1_bounds_check_bypass_mask.py`)**: Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking.
- **C599 (`c599_quantum_shor_period_finding_modular_order.py`)**: Shor's Algorithm Exact Modular Order Finding (`a^r == 1 mod N`) & Factoring.
- **C600 (`c600_sexcentennial_milestone_gate.py`)**: Sexcentennial Milestone Integrity & Coverage Gate (C1-C600).

## Frontier Wave: Advanced ZK, PQC/Quantum & Cryptographic Engineering (`C601`–`C615`)

| ID | Challenge | Domain | Root Cause | Remediation |
|---|---|---|---|---|
| **C601** | `c601_zk_r1cs_underconstrained_num2bits_alias.py` | Advanced ZK | `Num2Bits` missing `< p` range check allows `x + p` field-wrap aliasing | Use canonical `Num2Bits_strict` (`< p` comparator) |
| **C602** | `c602_zk_fri_low_degree_proximity_gap_forgery.py` | Advanced ZK | Fixed/predictable FRI folding challenge `alpha` lets high-deg poly cancel | Derive `alpha` via Fiat-Shamir over committed Merkle root |
| **C603** | `c603_zk_stark_air_missing_boundary_constraint.py` | Advanced ZK | STARK AIR omits final boundary constraint, accepting forged public output | Enforce initial, transition, and final boundary constraints |
| **C604** | `c604_zk_logup_multiplicity_overflow_soundness.py` | Advanced ZK | LogUp multiplicity wrap-around mod `p` cancels bogus witness entries | Enforce `witness_len < p` and range-check `0 <= m_j <= witness_len` |
| **C605** | `c605_zk_recursive_snark_frozen_heart_fiat_shamir.py` | Advanced ZK | Recursive SNARK Fiat-Shamir omits `pub_in`, allowing statement replay | Absorb `VK || pub_in || R` into Fiat-Shamir transcript |
| **C606** | `c606_pqc_uov_kipnis_shamir_oil_subspace_attack.py` | PQC / Algebraic | Balanced OV (`v = o`) leaves oil subspace invariant under `P1^-1 * P2` | Use unbalanced UOV (`v >= 2*o`) |
| **C607** | `c607_pqc_ntru_overstretched_subfield_norm_leak.py` | PQC / Algebraic | Overstretched NTRU modulus `q >> N^2` leaks short vector via subfield norm | Keep NTRU modulus tight (`q ~ O(N)`) |
| **C608** | `c608_pqc_rlwe_non_spherical_error_bias_distinguisher.py` | PQC / Algebraic | Non-zero-mean LWE error distribution creates trivial distinguisher | Sample noise from zero-mean Centered Binomial Distribution (CBD) |
| **C609** | `c609_quantum_simon_even_mansour_period_recovery.py` | Quantum | 1-round Even-Mansour has hidden XOR period `k1` recoverable in `O(n)` Simon queries | Use multi-round Q2-secure constructions / larger block sizes |
| **C610** | `c610_pqc_qrom_fiat_shamir_rewinding_trapdoor.py` | PQC / Quantum | Non-collapsing / truncated commitment breaks QROM Fiat-Shamir binding | Use full-width collapsing hash commitments (SHA-256) |
| **C611** | `c611_asn1_ber_vs_der_signature_malleability.py` | Crypto Eng | Lax BER parser accepts redundant leading `0x00` in ECDSA signatures | Enforce strict canonical DER (BIP-66) |
| **C612** | `c612_x509_name_constraints_san_cn_bypass.py` | Crypto Eng | Checking Name Constraints only against `CN` misses rogue `SAN` dNSNames | Validate every `SAN` dNSName per RFC 5280 §4.2.1.10 |
| **C613** | `c613_openpgp_efail_cfb_malleability_gadget.py` | Crypto Eng | Unauthenticated OpenPGP CFB allows known-plaintext XOR gadget injection | Mandate AEAD or strict MDC verification |
| **C614** | `c614_dual_ec_drbg_backdoor_state_recovery.py` | Crypto Eng | Kleptographic `P = e * Q` trapdoor recovers next Dual_EC_DRBG state from `r0` | Use NIST SP 800-90A `CTR_DRBG` or `Hash_DRBG` |
| **C615** | `c615_pkcs11_hsm_wrap_key_attribute_oracle.py` | Crypto Eng | `CKA_EXTRACTABLE=True` + untrusted `CKA_WRAP` key leaks `CKA_SENSITIVE` key | Set `CKA_EXTRACTABLE=False` or `CKA_WRAP_WITH_TRUSTED=True` |

## Frontier Wave 2: Hardware/Silicon, MPC/Threshold/FHE & E2EE/Identity (`C616`–`C630`)

| ID | Challenge | Domain | Root Cause | Remediation |
|---|---|---|---|---|
| **C616** | `c616_hw_aes_dfa_piret_quisquater_last_round_fault.py` | Hardware / Silicon | Last-round AES byte fault collapses 256 key candidates to unique byte | Redundant computation / fault-detection before output |
| **C617** | `c617_hw_ed25519_deterministic_nonce_fault_recovery.py` | Hardware / Silicon | Single fault on Ed25519 hash `h` with deterministic `r` leaks scalar `a` | Verify-after-sign (`S*B == R + h*A`) before release |
| **C618** | `c618_hw_hertzbleed_dvfs_frequency_throttling_leak.py` | Hardware / Silicon | DVFS frequency throttling leaks Hamming weight via wall-clock timing | Dual-rail / constant-Hamming-weight masking |
| **C619** | `c619_hw_masked_b2a_glitch_probing_leak.py` | Hardware / Silicon | Combinational glitch recombines 1st-order masked shares `(x0, x1)` | Pipeline register barrier (DOM / TI) |
| **C620** | `c620_hw_second_order_cpa_masked_aes_sbox.py` | Hardware / Silicon | 2nd-order centered-product CPA breaks 1st-order Boolean masking | 2nd-order (3-share) masking |
| **C621** | `c621_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py` | MPC / Threshold | Small-factor Paillier modulus `N` without `fac` ZK proof leaks share via CRT | CGGMP21 Paillier-Blum + no-small-factors ZK proofs |
| **C622** | `c622_mpc_frost_musig2_rogue_key_aggregation_attack.py` | MPC / Threshold | Naive Schnorr multisig `X1 * X2` allows rogue-key cancellation `g^d * X1^-1` | MuSig2/FROST KeyAgg coefficients `a_i = H(L || X_i)` |
| **C623** | `c623_fhe_ckks_ind_cpad_approximate_key_recovery.py` | FHE | CKKS approximate decryption leaks exact noise `e`, recovering `s` in 1 query | Statistical noise-flooding (smudging) before decryption |
| **C624** | `c624_mpc_ot_chou_orlandi_malleability_check.py` | MPC / OT | Chou-Orlandi OT without subgroup check accepts `B = 1` collapsing `k0` | Enforce `1 < B < p` and `B^q == 1` + transcript KDF |
| **C625** | `c625_mpc_psi_ca_malicious_receiver_size_probe.py` | MPC / PSI | Undeduplicated PSI-CA receiver multiset amplifies membership signal | Deduplicate receiver inputs / OPRF set-uniqueness |
| **C626** | `c626_e2ee_mls_treekem_blank_node_epoch_fork.py` | E2EE / MLS | MLS epoch derivation omitting `tree_hash` allows Delivery Service group fork | Bind full RFC 9420 `GroupContext` (`tree_hash`, `epoch`) |
| **C627** | `c627_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py` | E2EE / PQXDH | Naive `H(ss1 || ss2)` hybrid KEM combiner fails IND-CCA2 on malleable `ct1` | X-Wing combiner `H(ss1 || ss2 || ct1 || ct2 || pk)` |
| **C628** | `c628_auth_webauthn_fido2_rpid_origin_confusion.py` | Identity / FIDO2 | WebAuthn verifier skipping `rpIdHash` and `origin` accepts phishing replay | Verify `rpIdHash == SHA256(rpId)`, `origin`, and `UP` bit |
| **C629** | `c629_auth_oauth2_pkce_downgrade_plain_bypass.py` | Identity / OAuth2 | PKCE server accepting `plain` downgrade lets intercepted challenge redeem code | Mandate `S256` and reject `plain` / missing verifier |
| **C630** | `c630_auth_opaque_pake_error_oracle_enumeration.py` | Identity / PAKE | Distinct `USER_NOT_FOUND` error in OPAQUE enables account enumeration | Return deterministic fake-envelope response from server seed |

## Multi-Stage Exploit-Chain Suite (`C631`–`C638`)

| ID | Challenge | Chain | Defense-in-Depth Gate |
|---|---|---|---|
| **C631** | `c631_chain_enterprise_sso_identity_takeover.py` | `C630 → C629 → C511 → C628` | Fixing any stage 1..4 breaks SSO takeover |
| **C632** | `c632_chain_pki_tls_downgrade_replay.py` | `C612 → C526 → C532` | Fixing any stage 1..3 breaks PKI/TLS replay |
| **C633** | `c633_chain_silicon_to_hsm_key_extraction.py` | `C618 → C617 → C615` | Fixing any stage 1..3 breaks HSM extraction |
| **C634** | `c634_chain_zk_rollup_l2_bridge_drain.py` | `C601 → C605 → C603 → C560` | Fixing any stage 1..4 breaks L2 bridge drain |
| **C635** | `c635_chain_threshold_custody_wallet_drain.py` | `C621 → C622 → C611` | Fixing any stage 1..3 breaks custody drain |
| **C636** | `c636_chain_e2ee_group_messaging_silent_wiretap.py` | `C627 → C626 → C449` | Fixing any stage 1..3 breaks silent wiretap |
| **C637** | `c637_chain_kleptographic_rng_pqc_compromise.py` | `C614 → C608 → C606` | Fixing any stage 1..3 breaks RNG→PQC chain |
| **C638** | `c638_chain_encrypted_mail_storage_exfiltration.py` | `C613 → C351 → C515` | Fixing any stage 1..3 breaks exfiltration |
| **C639** | `c639_chain_classic_rsa_key_recovery_forgery.py` | `C14 → C9 → C23 → C18` | Fixing any stage 1..4 breaks RSA/CBC chain |
| **C640** | `c640_chain_classic_ecdsa_nonce_to_wallet.py` | `C21/C28 → C6 → C36` | Fixing any stage 1..3 breaks ECDSA wallet chain |
| **C641** | `c641_chain_classic_aead_mac_collapse.py` | `C22 → C17 → C35 → C43` | Fixing any stage 1..4 breaks AEAD/MAC collapse |
| **C642** | `c642_chain_classic_dh_subgroup_ssh_hijack.py` | `C15 → C38/C16 → C280` | Fixing any stage 1..3 breaks DH/SSH hijack |
| **C643** | `c643_chain_classic_lattice_coppersmith_exposure.py` | `C4 → C20 → C30` | Fixing any stage 1..3 breaks RSA-lattice chain |
| **C644** | `c644_chain_classic_sidechannel_to_ecdsa_key.py` | `C27 → C11 → C284` | Fixing any stage 1..3 breaks side-channel HNP chain |
| **C645** | `c645_chain_web_jwt_cose_kerberos_escalation.py` | `C440 → C450 → C376 → C511` | Fixing any stage 1..4 breaks enterprise auth chain |
| **C646** | `c646_chain_aead_stream_compression_oracle.py` | `C319 → C396 → C535 → C533` | Fixing any stage 1..4 breaks transport/QPACK chain |
| **C647** | `c647_chain_supply_chain_sigstore_tuf_takeover.py` | `C540 → C541 → C542` | Fixing any stage 1..3 breaks supply-chain takeover |
| **C648** | `c648_chain_wireless_ble_wpa_emv_downgrade.py` | `C548 → C549 → C551 → C552` | Fixing any stage 1..4 breaks wireless/EMV chain |
| **C649** | `c649_chain_web3_ecrecover_permit_groth16_exploit.py` | `C559 → C561 → C568 → C570` | Fixing any stage 1..4 breaks Web3/Groth16 chain |
| **C650** | `c650_chain_ai_dp_mpc_beacon_manipulation.py` | `C579 → C582 → C583 → C594` | Fixing any stage 1..4 breaks AI/DP/MPC/beacon chain |

## Next-Horizon Wave: TEEs, Code/Isogeny PQC, KZG/Folding, Cloud/SAML/C2PA & Compiler CT (`C651`–`C660`)

| ID | Challenge | Domain | Root Cause | Remediation |
|---|---|---|---|---|
| **C651** | `c651_hw_tee_sgx_sev_attestation_quote_replay.py` | Hardware / TEE | TEE quote verifier omits fresh challenge `nonce` in `report_data` | Verify `report_data == SHA256(nonce)` + `MRENCLAVE` |
| **C652** | `c652_hw_tee_cipherleaks_deterministic_aes_xts_leak.py` | Hardware / TEE | Deterministic GPA memory encryption leaks plaintext equality | Per-write randomized tweak / memory-oblivious access |
| **C653** | `c653_pqc_mceliece_gjs_reaction_decoding_failure.py` | PQC / Code | Non-negligible DFR leaks secret parity-check distances (GJS) | FO-transform IND-CCA2 + negligible DFR (`< 2^-128`) |
| **C654** | `c654_pqc_sidh_castryck_decru_torsion_hint_leak.py` | PQC / Isogeny | Auxiliary torsion-point hints leak secret isogeny (Castryck–Decru) | Torsion-free PQC (ML-KEM FIPS 203, CSIDH, SQIsign) |
| **C655** | `c655_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py` | Advanced ZK | Leaked KZG trusted-setup `tau` forges arbitrary opening proofs | Multi-party Powers-of-Tau or transparent FRI/IPA |
| **C656** | `c656_zk_hypernova_folding_missing_slack_error_term.py` | Advanced ZK | Folding verifier omits cross-term `T` check, accepting forged `E'` | Commit to `T` before `r` and verify `E' == E1 + rT + r^2 E2` |
| **C657** | `c657_cloud_kms_envelope_confused_deputy_aad.py` | Cloud / KMS | Shared KMS key without `EncryptionContext` leaks cross-tenant data | Mandatory tenant-bound `EncryptionContext` AAD |
| **C658** | `c658_auth_saml_xml_signature_wrapping_xsw.py` | Identity / SAML | SP verifies signed `<Assertion>` by ID but reads first unsigned node | Bind claim extraction to exact verified DOM node |
| **C659** | `c659_provenance_c2pa_metadata_stripping_rebinding.py` | Provenance | Verifying C2PA manifest sig without recomputing asset hash | Recompute and verify hard-binding SHA-256 asset hash |
| **C660** | `c660_ct_compiler_cmov_to_jcc_value_barrier.py` | Compiler / CT | `-O3` compiler turns branchless logic into secret `jcc` | Automated `objdump` `0 jcc` CT-ASM gate across all 28 kernels |

## Real-Library Conformance: Project Wycheproof & RFC 5869 (`C661`–`C665`)

| ID | Challenge | Domain | Verified Edge Cases |
|---|---|---|---|
| **C661** | `c661_wycheproof_ecdsa_p256_strict_der.py` | Wycheproof / ECC | OpenSSL ECDSA P-256 valid DER, trailing-garbage & `(0,0)` rejection |
| **C662** | `c662_wycheproof_aes_gcm_edge_cases.py` | Wycheproof / AEAD | OpenSSL AES-256-GCM empty-PT AAD, 1-bit tag flip, AAD mismatch, 0-byte IV |
| **C663** | `c663_wycheproof_x25519_low_order_points.py` | Wycheproof / ECC | OpenSSL X25519 RFC 7748 low-order point rejection |
| **C664** | `c664_rfc5869_hkdf_sha256_test_vector.py` | RFC 5869 / KDF | OpenSSL HKDF-SHA256 byte-for-byte Appendix A.1 conformance |
| **C665** | `c665_wycheproof_chacha20_poly1305_rfc8439.py` | Wycheproof / AEAD | OpenSSL ChaCha20-Poly1305 RFC 8439 §2.8.2 tag + tamper rejection |

## Septingentennial Conformance & Protocol Wave (`C666`–`C700`)

| ID | Challenge | Domain | Verified Standard / Invariant |
|---|---|---|---|
| **C666** | `c666_wycheproof_ed25519_rfc8032_conformance.py` | Wycheproof / ECC | OpenSSL Ed25519 RFC 8032 §7.1 vector + tamper rejection |
| **C667** | `c667_wycheproof_rsa_pss_sha256_conformance.py` | Wycheproof / RSA | OpenSSL RSA-2048 PSS-SHA256 verification + tamper rejection |
| **C668** | `c668_wycheproof_rsa_oaep_sha256_conformance.py` | Wycheproof / RSA | OpenSSL RSA-2048 OAEP-SHA256 round-trip + flip rejection |
| **C669** | `c669_rfc7914_scrypt_kdf_conformance.py` | RFC 7914 / KDF | OpenSSL Scrypt §12 vector 1 byte-for-byte |
| **C670** | `c670_rfc6070_pbkdf2_hmac_sha1_conformance.py` | RFC 6070 / KDF | PBKDF2-HMAC-SHA1 §2 vector byte-for-byte |
| **C671** | `c671_rfc7748_x448_conformance.py` | RFC 7748 / ECC | OpenSSL X448 DH agreement + all-zero point rejection |
| **C672** | `c672_rfc8032_ed448_conformance.py` | RFC 8032 / ECC | OpenSSL Ed448 sign/verify + 1-bit tamper rejection |
| **C673** | `c673_wycheproof_aes_ccm_conformance.py` | Wycheproof / AEAD | OpenSSL AES-128-CCM AAD binding + tag rejection |
| **C674** | `c674_wycheproof_aes_ocb3_conformance.py` | Wycheproof / AEAD | OpenSSL AES-128-OCB3 round-trip + tag flip rejection |
| **C675** | `c675_wycheproof_aes_gcmsiv_conformance.py` | Wycheproof / AEAD | OpenSSL AES-256-GCM-SIV round-trip + tag flip rejection |
| **C676** | `c676_fips202_sha3_shake256_conformance.py` | FIPS 202 / Hash | SHA3-256 & SHAKE256 empty-string reference digests |
| **C677** | `c677_rfc7693_blake2b_blake2s_conformance.py` | RFC 7693 / Hash | BLAKE2b-512 & BLAKE2s-256 `'abc'` reference digests |
| **C678** | `c678_rfc4231_hmac_sha256_conformance.py` | RFC 4231 / MAC | HMAC-SHA256 Test Case 1 byte-for-byte |
| **C679** | `c679_rfc4493_aes_cmac_conformance.py` | RFC 4493 / MAC | OpenSSL AES-128-CMAC Example 1 byte-for-byte |
| **C680** | `c680_rfc3394_aes_keywrap_conformance.py` | RFC 3394 / KEK | OpenSSL AES-128 Key Wrap §4.1 byte-for-byte |
| **C681**–**C699** | `c681`–`c699` | Protocols / HW / ZK / PQC | ACME HTTP-01 (`C681`), DNSSEC NSEC3 (`C682`), OCSP Must-Staple (`C683`), CT SCT (`C684`), BFT Equivocation (`C685`), RFC 9381 ECVRF (`C686`), RFC 9180 HPKE (`C687`), Noise IK KCI (`C688`), WireGuard MAC2 (`C689`), SSH-CA Principals (`C690`), TPM 2.0 PCR (`C691`), FIDO2 `signCount` (`C692`), FIPS 140-3 HSM Zeroize (`C693`), Hybrid TLS Downgrade Binder (`C694`), Lasso/Jolt (`C695`), PLONK Grand Product (`C696`), Beaver Triple Reuse (`C697`), BGV ModSwitch (`C698`), CT GF(2^8) (`C699`) |
| **C700** | `c700_septingentennial_milestone_gate.py` | Meta-Gate | Septingentennial 700-challenge integrity, docstring, registry & `v12.0.0` version-sync gate |
| **C701**–**C716** | `c701`–`c716` | Next-Gen Core & Agentic | ML-KEM FO (`C701`), FROST Nonce Reuse (`C702`), PlonK Lookup (`C703`), TEE TCB (`C704`), Hybrid PQC-TLS (`C705`), FHE Noise (`C706`), WebAuthn `uv`/`rpId` (`C707`), MCP Replay (`C708`), ZK Fiat–Shamir (`C709`), ML-DSA ACVP Conformance (`C710`), OAuth2 DPoP (`C711`), COSE/CBOR Dup-Key (`C712`), Masked AES Glitch+CPA (`C713`), KZG SRS (`C714`), HPKE Seq (`C715`), C2PA Strip (`C716`) |
| **C717**–**C724** | `c717`–`c724` | PQC & Lattice | SLH-DSA WOTS+ Fault (`C717`), Falcon CDT (`C718`), FrodoKEM (`C719`), HQC (`C720`), ML-KEM Noise Reuse (`C721`), XMSS/LMS Index (`C722`), BIKE QC-MDPC (`C723`), NTRU Prime (`C724`) |
| **C725**–**C732** | `c725`–`c732` | ZK & Verifiable Compute | Nova IVC (`C725`), PlonK Permutation (`C726`), STARK FRI (`C727`), Circom Div-Zero (`C728`), zkVM Alignment (`C729`), Groth16 Malleability (`C730`), Recursive SNARK Limbs (`C731`), ZK AliasCheck (`C732`) |
| **C733**–**C738** | `c733`–`c738` | MPC, Threshold & FHE | GG20 Paillier Range (`C733`), Threshold EdDSA (`C734`), CKKS Scale (`C735`), TFHE PBS LUT (`C736`), Beaver Triple (`C737`), DKG PoP (`C738`) |
| **C739**–**C744** | `c739`–`c744` | Hardware & Microarch | Spectre-v1 (`C739`), PortSmash (`C740`), ECC EM Template (`C741`), RSA-CRT Laser (`C742`), Rowhammer Key (`C743`), 2nd-Order DPA (`C744`) |
| **C745**–**C750** | `c745`–`c750` | Protocols, Supply-Chain & A2A | MLS Epoch Fork (`C745`), OIDC `at_hash` (`C746`), Sigstore Rekor Time (`C747`), TUF Freeze (`C748`), SAML Comment-Split (`C749`), MCP/A2A Capability (`C750`) |
| **C751**–**C754** | `c751`–`c754` | NIST Additional PQC Signature Guards (`KIND = "model"`) | MAYO oil-space/whipped-rank parameter guard (`C751`), CROSS salt & seed-tree domain separation (`C752`), HAWK Gram-matrix & norm verifier (`C753`), FAEST AES-VOLE consistency over GF(2^128) (`C754`) |
| **C755**–**C762** | `c755`–`c762` | ZK Folding & IETF 2025–2026 Guards (`KIND = "model"`) | LogUp pole soundness (`C755`), Binius binary-tower (`C756`), HyperNova folding degree (`C757`), RISC-V zkVM ecall (`C758`), PQ3 ratchet (`C759`), TLS ECH `retry_configs` (`C760`), Privacy Pass (`C761`), OHTTP encap replay (`C762`) |
| **C763**–**C770** | `c763`–`c770` | Microarch, PQC CT & Confidential AI (`KIND = "model"`) | GoFetch/DMP pointer blinding (`C763`), KyberSlash CT div (`C764`), ML-DSA CT norm (`C765`), Confidential GPU DMA (`C766`), zkML quantization (`C767`), Bridge finality (`C768`), Passkey MDS CA (`C769`), Agentic attenuation (`C770`) |
| **C771**–**C780** | `c771`–`c780` | PQC, ZK & TEE Guards (`KIND = "model"`) | LMS/HSS exhaustion (`C771`), Classic McEliece syndrome (`C772`), Jolt/Lasso subtable (`C773`), Spartan sum-check (`C774`), UltraHonk permutation (`C775`), SEV-SNP/TDX nonce (`C776`), TPM 2.0 quote (`C777`), TEE model weights (`C778`), BIKE CT decoder (`C779`), HQC FO CT (`C780`) |
| **C781**–**C790** | `c781`–`c790` | PQC, ZK & Identity Guards (`KIND = "model"`) | XMSS^MT state (`C781`), SQIsign norm (`C782`), FN-DSA norm (`C783`), ProtoGalaxy fold (`C784`), Plonky3 FRI (`C785`), SHPlonk (`C786`), SD-JWT-VC (`C787`), OpenID4VP (`C788`), Signal PQXDH (`C789`), Arm CCA (`C790`) |
| **C791**–**C800** | `c791`–`c800` | Hardware, AI & Protocol Guards (`KIND = "model"`) | CXL 3.0 IDE (`C791`), AI KV-cache (`C792`), WebAuthn PRF (`C793`), OIDC logout (`C794`), SSH PQ KEX (`C795`), QUIC 0-RTT (`C796`), Cosign bundle (`C797`), KMS envelope (`C798`), MPC presig (`C799`), Octingentennial gate (`C800`) |
| **C801**–**C810** | `c801`–`c810` | Quantum, TEE, AI & Web3 Guards (`KIND = "model"`) | Surface-code threshold (`C801`), Intel TDX MRTD/RTMR (`C802`), RISC-V PMP (`C803`), PCIe 6.0 IDE (`C804`), zkML ONNX ops (`C805`), DP-SGD RDP (`C806`), FL SecAgg (`C807`), ERC-4337 low-s (`C808`), EIP-4844 KZG (`C809`), Intent replay (`C810`) |
| **C811**–**C820** | `c811`–`c820` | Microarch, PQC & Cloud/Identity Guards (`KIND = "model"`) | Downfall/GDS (`C811`), Spectre-v2/Retbleed (`C812`), Zenbleed/Inception (`C813`), X-Wing combiner (`C814`), SLH-DSA FORS (`C815`), NTRU CT poly mul (`C816`), SPIFFE SVID (`C817`), SLSA v1.0 (`C818`), AWS Nitro PCR (`C819`), FIDO2 crossOrigin (`C820`) |
| **C821**–**C830** | `c821`–`c830` | ZK, Messaging & Cloud/AI Guards (`KIND = "model"`) | Halo2 custom gate (`C821`), zkVM Groth16 journal (`C822`), FRI Merkle-cap (`C823`), MLS external proposal (`C824`), Megolm ratchet (`C825`), Sealed-Sender cert (`C826`), Confidential Space (`C827`), TPM NV counter (`C828`), MCP schema pin (`C829`), TLS PQ HRR (`C830`) |
| **C831**–**C840** | `c831`–`c840` | PQC, Web3 & Enterprise Guards (`KIND = "model"`) | ML-KEM ek modulus (`C831`), ML-DSA hedged rnd (`C832`), SLH-DSA HT root (`C833`), ERC-4337 time range (`C834`), BLS12-381 subgroup (`C835`), L1-to-L2 nonce (`C836`), Fulcio OIDC SAN (`C837`), SPIFFE JWT-SVID (`C838`), SSH KRL serial (`C839`), Cosign keyless (`C840`) |
| **C841**–**C850** | `c841`–`c850` | Confidential Compute, Web & PQC/ZK Guards (`KIND = "model"`) | SEV-SNP `POLICY.DEBUG` (`C841`), SGX `MRSIGNER` (`C842`), PUF helper MAC (`C843`), RFC 9421 HTTP sig (`C844`), OAuth 2.1 PAR (`C845`), ACME `keyAuthorization` (`C846`), FrodoKEM matrix-A (`C847`), PlonK `public_inputs` (`C848`), Verkle IPA (`C849`), CT `memzero` (`C850`) |
| **C851**–**C860** | `c851`–`c860` | `web3_supply_ai` & `hardware_faults` Guards (`KIND = "model"`) | Sigstore SBOM (`C851`), TUF delegation (`C852`), EIP-712 contract (`C853`), DP clipping (`C854`), FL median (`C855`), Clock-glitch dual-rail (`C856`), Laser FI redundant (`C857`), SGX DCAP TCB (`C858`), SEV-SNP launch (`C859`), PKCS#11 policy (`C860`) |
| `C861` | `zk_verifiable` | `model` | C861 [MODEL]: PlonK Copy-Constraint Permutation Wiring Guard. |
| `C862` | `zk_verifiable` | `model` | C862 [MODEL]: Groth16 Verifier IC-Length & Public-Input Count Guard. |
| `C863` | `zk_verifiable` | `model` | C863 [MODEL]: Halo2 Lookup-Table Membership & Range-Check Guard. |
| `C864` | `zk_verifiable` | `model` | C864 [MODEL]: Nova IVC Step-Counter Monotonicity & Initial-State Guard. |
| `C865` | `zk_verifiable` | `model` | C865 [MODEL]: STARK AIR Transition-Constraint Degree & Blowup Guard. |
| `C866` | `web3_supply_ai` | `model` | C866 [MODEL]: Ethereum `ecrecover` Zero-Address (`0x0`) Rejection Guard. |
| `C867` | `web3_supply_ai` | `model` | C867 [MODEL]: ERC-2612 `permit` Deadline Expiry & Sequential Nonce Guard. |
| `C868` | `web3_supply_ai` | `model` | C868 [MODEL]: EIP-712 Domain-Separator `salt` Anti-Collision Guard. |
| `C869` | `web3_supply_ai` | `model` | C869 [MODEL]: Sigstore Transparency-Log Checkpoint Witness Co-Signature Guard. |
| `C870` | `web3_supply_ai` | `model` | C870 [MODEL]: TUF Root-Key Rotation Threshold & Version-Increment Guard. |
| `C871` | `general` | `model` | C871: OAuth2/OIDC PKCE Downgrade & Auth-Code Replay Guard. |
| `C872` | `rsa_factoring` | `model` | C872: JWT kid Path-Traversal & Key-Confusion Chain Guard. |
| `C873` | `protocols_mpc` | `model` | C873: TLS 1.3 0-RTT Early-Data Replay & Ticket-Key Guard. |
| `C874` | `rsa_factoring` | `model` | C874: Rowhammer RSA-CRT Parameter Fault-Check Guard. |
| `C875` | `general` | `model` | C875: Intel TDX TDREPORT MRTD/RTMR & REPORTDATA Guard. |
| `C876` | `general` | `model` | C876: RISC-V PMP Lock-Bit & TOR-Range Overlap Guard. |
| `C877` | `symmetric_hash` | `model` | C877: ERC-4337 Paymaster Signature Domain & Time-Window Guard. |
| `C878` | `general` | `model` | C878: Optimistic Bridge Challenge-Window & Finality Guard. |
| `C879` | `general` | `model` | C879: AI Agent Tool-Call Capability-Token Scope & Nonce Guard. |
| `C880` | `general` | `model` | C880: FROST Threshold Schnorr Commitment-Reuse & Binding Guard. |
| `C881` | `ecc_dlog` | `model` | C881: Threshold ECDSA MtA Range-Proof & Identifiable-Abort Guard. |
| `C882` | `protocols_mpc` | `model` | C882: WebAuthn/Passkey Backup-State & signCount Rollback Guard. |
| `C883` | `general` | `attack` | C883: KZG Degree-Bound Omission Forgery Attack & Guard. |
| `C884` | `zk_verifiable` | `attack` | C884: HyperNova/ProtoStar Cross-Term Omission Attack & Guard. |
| `C885` | `general` | `attack` | C885: zkVM Memory-Timestamp Stale-Read Forgery Attack & Guard. |
| `C886` | `hardware_faults` | `attack` | C886: Spectre v1 Bounds-Check Bypass Leak Attack & Index-Masking Guard. |
| `C887` | `general` | `attack` | C887: Branchy Montgomery Ladder Key-Bit Leak Attack & Branchless Guard. |
| `C888` | `symmetric_hash` | `attack` | C888: AES T-Table Cache-Line Leak Attack & Constant-Index Guard. |
| `C889` | `general` | `attack` | C889: Hybrid KEM Combiner Transcript-Confusion Attack & Guard. |
| `C890` | `ct_sidechannel` | `attack` | C890: Falcon Gaussian Rejection-Sampling Timing Leak Attack & Guard. |
| `C891` | `general` | `attack` | C891: LMS/XMSS Stateful OTS Index-Reuse Attack & Monotonic Guard. |
| `C892` | `ecc_dlog` | `attack` | C892: Ed25519 Non-Canonical S >= L & Small-Order Malleability Attack & Guard. |
| `C893` | `general` | `attack` | C893: BLS12-381 Hash-to-Curve DST-Collision Replay Attack & Guard. |
| `C894` | `ecc_dlog` | `attack` | C894: X25519 Small-Order All-Zero Shared-Secret Attack & Guard. |
| `C895` | `rsa_factoring` | `attack` | C895: RSA-OAEP MGF1 Mask-Length Truncation Attack & Guard. |
| `C896` | `rsa_factoring` | `attack` | C896: RSA PKCS#1 v1.5 0x00 0x02 Padding-Oracle Leak Attack & Implicit-Rejection Guard. |
| `C897` | `symmetric_hash` | `attack` | C897: AES-GCM Non-96-bit IV GHASH Collision Attack & 96-bit IV Guard. |
| `C898` | `general` | `attack` | C898: BLAKE3/SHA-3 Domain-Separation Suffix-Extension Attack & Guard. |
| `C899` | `symmetric_hash` | `attack` | C899: Argon2/scrypt Low-Memory-Cost Parameter Downgrade Attack & Guard. |
| `C900` | `general` | `attack` | C900: CSPRNG Fork-State PID-Reuse Prediction Attack & Reseed Guard. |
| `C901` | `general` | `attack` | C901: Smart-Contract delegatecall Storage-Slot Collision Attack & Guard. |
| `C902` | `general` | `attack` | C902: SLSA Provenance Materials Digest-Substitution Attack & Guard. |
| `C903` | `general` | `attack` | C903: SAML XML-Signature Wrapping (XSW) Attack & Canonical-ID Guard. |
| `C904` | `ct_sidechannel` | `attack` | C904: OAuth2 redirect_uri Open-Redirect Token-Theft Chain Attack & Guard. |
| `C905` | `hardware_faults` | `attack` | C905: Voltage-Glitch AES-GCM Tag-Comparison Loop Bypass Attack & Guard. |
| `C906` | `general` | `attack` | C906: PCIe IDE/CXL Link-Encryption Replay-Counter Rollback Attack & Guard. |
| `C907` | `general` | `attack` | C907: ML-DSA (Dilithium) Context-String Stripping Attack & Guard. |
| `C908` | `symmetric_hash` | `attack` | C908: MLS TreeKEM Unmerged-Leaf Epoch Desync Attack & Guard. |
| `C909` | `general` | `attack` | C909: Noise Protocol Prologue-Bypass MITM Attack & Transcript Guard. |
| `C910` | `symmetric_hash` | `attack` | C910: Fiat-Shamir Weak-Transcript Challenge Grinding Attack & Guard. |
| `C911` | `general` | `attack` | C911: EVM Precompile Gas-Exhaustion Silent-Failure Attack & Guard. |
| `C912` | `general` | `attack` | C912: EIP-4844 Blob-KZG Versioned-Hash Mismatch Attack & Guard. |
| `C913` | `general` | `attack` | C913: SEV-SNP / TDX Host State-Rollback Attack & Monotonic vTPM Counter Guard. |
| `C914` | `general` | `attack` | C914: Arm CCA Realm Token-Substitution Attack & Dual-Measurement Guard. |
| `C915` | `rsa_factoring` | `attack` | C915: RSA Sliding-Window Flush+Reload Cache-Timing Attack & Scatter-Gather Guard. |
| `C916` | `general` | `attack` | C916: MCP Tool-Poisoning / Rug-Pull Schema Mutation Attack & Digest-Pinning Guard. |
| `C917` | `ct_sidechannel` | `attack` | C917: Indirect Prompt Injection via RAG/Repo Metadata Attack & Taint-Boundary Guard. |
| `C918` | `general` | `attack` | C918: Model-Weight Pickle Deserialization RCE Attack & Safetensors Guard. |
| `C919` | `ct_sidechannel` | `attack` | C919: Compiler -O2 Constant-Time Branch Elimination Attack & Barrier Guard. |
| `C920` | `hardware_faults` | `attack` | C920: Spectre-RSB Return-Stack Underflow Attack & Retpoline/RSB-Stuffing Guard. |
| `C921` | `general` | `attack` | C921: OIDC id_token Nonce-Omission Replay Attack & Single-Use Nonce Guard. |
| `C922` | `protocols_mpc` | `attack` | C922: WebAuthn rpIdHash Subdomain-Confusion Attack & Exact-Domain Guard. |
| `C923` | `general` | `attack` | C923: CORS Origin: null + Allow-Credentials Leak Attack & Origin-Allowlist Guard. |
| `C924` | `ct_sidechannel` | `attack` | C924: GitHub Actions pull_request_target Artifact-Poisoning Attack & Guard. |
| `C925` | `general` | `attack` | C925: Cloud IMDSv1 SSRF Credential-Exfiltration Attack & IMDSv2 Token Guard. |
| `C926` | `symmetric_hash` | `attack` | C926: Kubernetes ServiceAccount JWT Audience-Confusion Attack & Guard. |
| `C927` | `pqc_lattice` | `attack` | C927: CKKS Approximate-Decryption Key-Recovery Attack (Li-Micciancio) & Noise-Flooding Guard. |
| `C928` | `general` | `attack` | C928: BFV/BGV Noise-Budget Overflow Plaintext-Wrap Attack & Margin Guard. |
| `C929` | `general` | `attack` | C929: DKG Last-Mover Rogue-Key Biasing Attack & Commit-Reveal PoP Guard. |
| `C930` | `symmetric_hash` | `attack` | C930: Feldman VSS Share-Substitution Attack & Commitment-Verification Guard. |
| `C931` | `ct_sidechannel` | `attack` | C931: X.509 NameConstraints Bypass & CT SCT-Omission Attack & Guard. |
| `C932` | `exploit_chains` | `attack` | C932: DNSSEC DS-Chain Stripping & Expired-RRSIG Fallback Attack & Guard. |
| `C933` | `general` | `attack` | C933: Deterministic DB Encryption Frequency-Analysis Leak Attack & Guard. |
| `C934` | `general` | `attack` | C934: CRIME/BREACH Compression-Length Oracle Attack & No-Compression Guard. |
| `C935` | `ecc_dlog` | `attack` | C935: PQXDH/X3DH One-Time Prekey Exhaustion Downgrade Attack & Guard. |
| `C936` | `protocols_mpc` | `attack` | C936: Double Ratchet MAX_SKIP Exhaustion DoS Attack & Bounded-Skip Guard. |
| `C937` | `protocols_mpc` | `attack` | C937: BLE KNOB Key-Entropy Downgrade Attack & 128-bit Minimum Floor Guard. |
| `C938` | `ct_sidechannel` | `attack` | C938: WPA3 Dragonblood hunt-and-peck Timing Leak Attack & SSWU Guard. |
| `C939` | `general` | `attack` | C939: RPKI ROA maxLength Sub-Prefix Hijack Attack & Valid-Only Filter Guard. |
| `C940` | `protocols_mpc` | `attack` | C940: QUIC Unvalidated-Address Amplification Attack & 3x Cap / RETRY Guard. |
| `C941` | `general` | `attack` | C941: Dependency Confusion Public-vs-Private Registry Attack & Hash-Lock Guard. |
| `C942` | `protocols_mpc` | `attack` | C942: Mutable Git Tag Hijack Attack & Signed-Tag / Commit-SHA Pinning Guard. |
| `C943` | `general` | `attack` | C943: mXSS Parser-Differential Attack & CSP Nonce / Trusted-Types Guard. |
| `C944` | `general` | `attack` | C944: postMessage Wildcard targetOrigin & Missing event.origin Attack & Guard. |
| `C945` | `ecc_dlog` | `attack` | C945: TOCTOU seccomp Pointer-Dereference Race Attack & Snapshot Guard. |
| `C946` | `general` | `attack` | C946: Container CAP_SYS_ADMIN / cgroup release_agent Escape Attack & Guard. |
| `C947` | `general` | `attack` | C947: 5G SUCI Null-Scheme Downgrade Attack & ECIES Profile A/B Guard. |
| `C948` | `hardware_faults` | `attack` | C948: EMV Unpredictable-Number (UN) Replay Attack & Fresh-UN CDOL1 Guard. |
| `C949` | `general` | `attack` | C949: C2PA Content-Credentials Hard-Binding Hash Mismatch Attack & Guard. |
| `C950` | `general` | `attack` | C950: HLS #EXT-X-KEY URI SSRF Attack & HTTPS / Private-IP Blocklist Guard. |
| `C951` | `protocols_mpc` | `attack` | C951: Polyglot PNG/ZIP File-Signature Confusion Attack & Strict-Trailer Guard. |
| `C952` | `general` | `attack` | C952: Trojan Source Bidi-Override (U+202E RLO) Spoofing Attack & Guard. |
| `C953` | `general` | `attack` | C953: Curve25519 Cofactor-8 Torsion-Component Key-Leak Attack & Clamping Guard. |
| `C954` | `ct_sidechannel` | `attack` | C954: IEEE-754 Subnormal / NaN Slow-Path Timing Leak Attack & FTZ/DAZ Guard. |
| `C955` | `protocols_mpc` | `attack` | C955: STARTTLS Pre-Upgrade Plaintext Buffer Injection Attack & Flush Guard. |
| `C956` | `general` | `attack` | C956: HTTP/2 CONTINUATION Flood / HPACK Bomb Attack & Frame-Cap Guard. |
| `C957` | `general` | `attack` | C957: NTP / Leap-Second Clock-Stepback Token Replay Attack & Monotonic Guard. |
| `C958` | `general` | `attack` | C958: Page-Table PTE Single-Bit Flip (U/S or NX) Attack & SMEP/SMAP/ECC Guard. |
| `C959` | `rsa_factoring` | `attack` | C959: UTF-8 Overlong Encoding (%c0%af) Path-Traversal Attack & Guard. |
| `C960` | `general` | `attack` | C960: ZIP Slip / Symlink-Extraction Path-Traversal Attack & Guard. |
| `C961` | `general` | `attack` | C961: ROCA (CVE-2017-15361) Weak-Prime Fingerprint Attack & Screening Guard. |
| `C962` | `symmetric_hash` | `attack` | C962: AEAD Key-Commitment (Invisible Salamanders) Attack & CTX Guard. |
| `C963` | `general` | `attack` | C963: DNS Rebinding (TTL=0 Internal-IP Pivot) Attack & Host/IP-Pinning Guard. |
| `C964` | `general` | `attack` | C964: TCP Off-Path Blind RST Injection Attack & RFC 6528 ISN Guard. |
| `C965` | `protocols_mpc` | `attack` | C965: Cold-Boot DRAM Remanence Key-Recovery Attack & TME/SME Encryption Guard. |
| `C966` | `protocols_mpc` | `attack` | C966: Thunderbolt/USB4 Pre-Boot DMA Evil-Maid Attack & VT-d/IOMMU Guard. |
| `C967` | `rsa_factoring` | `attack` | C967: RSA-CRT qinv Sign-Bit / Negative-Remainder Leak Attack & Guard. |
| `C968` | `pqc_lattice` | `attack` | C968: Boneh-Durfee Lattice Bound (d < N^0.292) Attack & Minimum-d Guard. |
| `C969` | `rsa_factoring` | `attack` | C969: RSA Partial Key Exposure (LSB/MSB of p) Attack & Zeroization Guard. |
| `C970` | `general` | `attack` | C970: PKCS#1 v1.5 Bleichenbacher 0x00 Null-Byte Injection in DigestInfo Attack & Guard. |
| `C971` | `rsa_factoring` | `attack` | C971: RSA Multi-Prime (p*q*r) Unbalanced Factor-Size Attack & Balanced-Prime Guard. |
| `C972` | `ecc_dlog` | `attack` | C972: ECDSA k-Bit-Length Bias (Minerva / TPM-Fail) Attack & Constant-Time Scalar Guard. |
| `C973` | `ecc_dlog` | `attack` | C973: SM2 / ECDSA Cross-Curve Key-Reuse Nonce-Recovery Attack & Domain Guard. |
| `C974` | `ecc_dlog` | `attack` | C974: Short-Weierstrass Quadratic-Twist DLog Attack & On-Curve Validation Guard. |
| `C975` | `general` | `attack` | C975: BLS12-381 Naive Aggregate-Signature Rogue-Key Attack & PoP Guard. |
| `C976` | `ecc_dlog` | `attack` | C976: Ed25519ph vs PureEd25519 Domain-Confusion Attack & dom2 Guard. |
| `C977` | `symmetric_hash` | `attack` | C977: AES-GCM-SIV Nonce-Misuse GHASH Subkey-Recovery Attack & Unique-Nonce Guard. |
| `C978` | `rsa_factoring` | `attack` | C978: RSA-PSS Salt-Length 0 Deterministic-Signing Attack & Minimum-Salt Guard. |
| `C979` | `rsa_factoring` | `attack` | C979: Manger's B-Oracle Attack on RSA-OAEP & Constant-Time Uniform-Error Guard. |
| `C980` | `rsa_factoring` | `attack` | C980: Common-Factor Batch-GCD on IoT/Embedded Routers & CSPRNG-Entropy Guard. |
| `C981` | `rsa_factoring` | `attack` | C981: RSA Small CRT Exponent (dp < N^0.15) Attack & Minimum-dp Guard. |
| `C982` | `rsa_factoring` | `attack` | C982: Franklin-Reiter Related-Message Linear-Padding Attack & OAEP Guard. |
| `C983` | `ecc_dlog` | `attack` | C983: ECDSA r=0 / s=0 Zero-Check Omission Forgery Attack & Range Guard. |
| `C984` | `ecc_dlog` | `attack` | C984: Ladderleak (<1-bit Nonce Side-Channel) Fourier Bias Attack & Constant-Time Guard. |
| `C985` | `ecc_dlog` | `attack` | C985: SECP256K1 GLV Endomorphism Scalar-Fault Attack & Dual-Check Guard. |
| `C986` | `general` | `attack` | C986: Brainpool / Custom-Curve a=-3 Jacobian Formula Mismatch Attack & Guard. |
| `C987` | `ecc_dlog` | `attack` | C987: Ed448 / Goldilocks Cofactor-4 Torsion-Point Injection Attack & Guard. |
| `C988` | `symmetric_hash` | `attack` | C988: AES-XTS Sector-Tweak Reuse & Block-Swap Malleability Attack & Guard. |
| `C989` | `symmetric_hash` | `attack` | C989: Poly1305 s-Addition 128-bit Carry-Wrap Bug Attack & Mod-2^128 Guard. |
| `C990` | `symmetric_hash` | `attack` | C990: HMAC Key-Length > Block-Size Pre-Hash Omission Attack & RFC 2104 Guard. |
| `C991` | `symmetric_hash` | `attack` | C991: CBC-MAC Variable-Length Message Extension Attack & Length-Prefix Guard. |
| `C992` | `pqc_lattice` | `attack` | C992: ML-KEM (Kyber) FO Re-Encryption Skip CCA-Oracle Attack & Guard. |
| `C993` | `pqc_lattice` | `attack` | C993: ML-DSA (Dilithium) z-Norm Bound Omission Attack & FIPS 204 Guard. |
| `C994` | `pqc_lattice` | `attack` | C994: SLH-DSA (SPHINCS+) WOTS+ Checksum Omission Chain-Advance Forgery Attack & Guard. |
| `C995` | `zk_verifiable` | `attack` | C995: Under-Constrained R1CS Booleanity (x*(x-1)==0 Omitted) Attack & Guard. |
| `C996` | `zk_verifiable` | `attack` | C996: Groth16 Proof Malleability (rA, r^-1 B, C) Attack & Nullifier Guard. |
| `C997` | `zk_verifiable` | `attack` | C997: Circom Unassigned Output Signal (<-- without ===) Attack & Guard. |
| `C998` | `ct_sidechannel` | `attack` | C998: Hardware div/idiv Early-Exit Bit-Length Timing Leak Attack & Barrett Guard. |
| `C999` | `general` | `attack` | C999: Store-to-Load Forwarding (STLF) 4KB-Aliasing Stall Side-Channel Attack & Guard. |
| `C1000` | `general` | `attack` | C1000: Embedded/MCU Zero-Value Multiplier Fast-Path Timing Leak Attack & Guard. |
| `C1001` | `protocols_mpc` | `attack` | C1001: SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack & Strict-KEX Guard. |
| `C1002` | `protocols_mpc` | `attack` | C1002: OAuth2 DPoP (RFC 9449) ath Omission Attack & Access-Token Binding Guard. |
| `C1003` | `general` | `attack` | C1003: SPDM VCA Transcript Downgrade Attack & L1/L2 Hash-Binding Guard. |
| `C1004` | `symmetric_hash` | `attack` | C1004: EMFI AES Round-9 rcon/MixColumns Differential Fault Attack & Redundancy Guard. |
| `C1005` | `general` | `attack` | C1005: RISC-V mstatus.MPRV=1 Privilege-Escalation Attack & Trap-Handler Guard. |
| `C1006` | `general` | `attack` | C1006: PCIe ACS Disabled Peer-to-Peer DMA IOMMU Bypass Attack & ACS Guard. |
| `C1007` | `general` | `attack` | C1007: HTTP/1.1 CL.TE / TE.CL Request Smuggling Attack & Strict-Framing Guard. |
| `C1008` | `general` | `attack` | C1008: SSRF IPv6-Mapped IPv4 (::ffff:127.0.0.1) Bypass Attack & Canonical-IP Guard. |
| `C1009` | `symmetric_hash` | `attack` | C1009: JWT jku/x5u SSRF + Self-Signed JWKS Injection Attack & Allowlist Guard. |
| `C1010` | `general` | `attack` | C1010: EVM CREATE2 + SELFDESTRUCT Metamorphic Contract Swap Attack & Guard. |
| `C1011` | `symmetric_hash` | `attack` | C1011: ERC-4626 Vault First-Depositor Share-Inflation Attack & Virtual-Offset Guard. |
| `C1012` | `general` | `attack` | C1012: AI Agent MCP sampling/createMessage Cross-Server Exfiltration Attack & Guard. |
| `C1013` | `general` | `attack` | C1013: BLAKE2s/SHA-256 Tree-Mode Leaf-vs-Internal Node-Depth Confusion Attack & Guard. |
| `C1014` | `general` | `attack` | C1014: Ascon/Sponge AEAD Nonce-Misuse Keystream-Recovery Attack & Guard. |
| `C1015` | `ct_sidechannel` | `attack` | C1015: HKDF-Extract Salt-Omission Weak-IKM Entropy Collapse Attack & Guard. |
| `C1016` | `pqc_lattice` | `attack` | C1016: ML-KEM (Kyber) ek Coefficient >= q (3329) NTT Wrap-Around Attack & Guard. |
| `C1017` | `pqc_lattice` | `attack` | C1017: ML-DSA (Dilithium) SampleInBall c-Challenge Sparse-Weight Bias Attack & Guard. |
| `C1018` | `ct_sidechannel` | `attack` | C1018: Classic McEliece Berlekamp-Massey Variable-Degree Timing Leak Attack & Guard. |
| `C1019` | `zk_verifiable` | `attack` | C1019: Halo2 Advice Column Unconstrained-Cell Padding Injection Attack & Guard. |
| `C1020` | `zk_verifiable` | `attack` | C1020: STARK DEEP-ALI Out-of-Domain Point z in Evaluation Domain Attack & Guard. |
| `C1021` | `symmetric_hash` | `attack` | C1021: Recursive SNARK Cycle-of-Curves Base-Field Scalar-Truncation Aliasing Attack & Guard. |
| `C1022` | `general` | `attack` | C1022: 32-bit Two's-Complement abs(INT_MIN) Signedness Overflow Attack & Guard. |
| `C1023` | `ct_sidechannel` | `attack` | C1023: YAML !!python/object Unsafe Deserialization Gadget RCE Attack & safe_load Guard. |
| `C1024` | `general` | `attack` | C1024: Unicode NFKC Normalization Auth-Bypass (\u212a Kelvin K -> k) Attack & Guard. |
| `C1025` | `general` | `attack` | C1025: AVX-512 Frequency-Throttling Downclocking Side-Channel Attack & Guard. |
| `C1026` | `general` | `attack` | C1026: PortSmash SMT Execution-Port Contention Side-Channel Attack & Guard. |
| `C1027` | `general` | `attack` | C1027: Hardware Stride Prefetcher Secret-Dependent Address Leak Attack & Guard. |
| `C1028` | `hardware_faults` | `attack` | C1028: JTAG/SWD Debug-Port Re-Enable via Boot-ROM Fuse-Read Glitch Attack & Guard. |
| `C1029` | `general` | `attack` | C1029: External SPI-Flash XIP TOCTOU Firmware-Swap Attack & Internal-SRAM Guard. |
| `C1030` | `general` | `attack` | C1030: TPM 2.0 PCR Reset/Replay Across S3 Sleep/Resume Attack & Guard. |
| `C1031` | `protocols_mpc` | `attack` | C1031: TLS 1.3 PskBinderEntry Truncation Attack & Exact-Length HMAC Guard. |
| `C1032` | `protocols_mpc` | `attack` | C1032: QUIC Version-Negotiation Downgrade Attack & RFC 9368 Version-Info Guard. |
| `C1033` | `general` | `attack` | C1033: Noise IK Key-Compromise Impersonation (KCI) Attack & Ephemeral-Static Guard. |
| `C1034` | `general` | `attack` | C1034: HTTP/2 h2c Cleartext Upgrade Smuggling Attack & Hop-by-Hop Strip Guard. |
| `C1035` | `general` | `attack` | C1035: Cross-Site WebSocket Hijacking (CSWSH) Missing Origin Attack & Guard. |
| `C1036` | `general` | `attack` | C1036: Tomcat/Spring ;/..;/ Path-Normalization Auth-Bypass Attack & Guard. |
| `C1037` | `general` | `attack` | C1037: EVM tx.origin Phishing Authorization Bypass Attack & msg.sender Guard. |
| `C1038` | `general` | `attack` | C1038: NPM/PyPI postinstall/setup.py Build-Hook RCE Attack & Wheel-Only Guard. |
| `C1039` | `general` | `attack` | C1039: LoRA/Adapter Weight Sleeper Backdoor Trigger Attack & Guard. |
| `C1040` | `general` | `attack` | C1040: Regex Catastrophic Backtracking (ReDoS) Attack & Linear-Time Guard. |
| `C1041` | `general` | `attack` | C1041: Hash-Table HashDoS Bucket-Collision O(n^2) Attack & SipHash-Seed Guard. |
| `C1042` | `general` | `attack` | C1042: /tmp Predictable Filename O_CREAT Without O_EXCL Symlink-Race Attack & Guard. |
| `C1043` | `ct_sidechannel` | `attack` | C1043: RSA Blinding-Omission Modular-Exponentiation Timing Attack & Blinding Guard. |
| `C1044` | `rsa_factoring` | `attack` | C1044: RSA Shared-Prime Weak-RNG Factorization Attack & Entropy Guard. |
| `C1045` | `rsa_factoring` | `attack` | C1045: Textbook RSA e=3 Small-Message Integer Cube-Root Attack & OAEP Guard. |
| `C1046` | `ecc_dlog` | `attack` | C1046: ECDH Point-at-Infinity (O) Identity-Injection Attack & Validation Guard. |
| `C1047` | `ecc_dlog` | `attack` | C1047: ECDSA LCG-Generated Nonce Prediction Attack & RFC 6979 Guard. |
| `C1048` | `ecc_dlog` | `attack` | C1048: Naive Schnorr MuSig Rogue-Key Cancellation Attack & MuSig2 KeyAgg Guard. |
| `C1049` | `symmetric_hash` | `attack` | C1049: AES-CBC IV/Ciphertext Bit-Flipping Malleability Attack & EtM Guard. |
| `C1050` | `symmetric_hash` | `attack` | C1050: Merkle-Tree Second-Preimage Attack via Missing 0x00/0x01 Prefix & Guard. |
| `C1051` | `symmetric_hash` | `attack` | C1051: ChaCha20-Poly1305 Nonce-Reuse Keystream XOR Leak Attack & Guard. |
| `C1052` | `general` | `attack` | C1052: FrodoKEM seed_A Reuse Precomputation Amortization Attack & Fresh-Seed Guard. |
| `C1053` | `pqc_lattice` | `attack` | C1053: NTRU Ternary-Polynomial Decryption-Failure Oracle Attack & FO Guard. |
| `C1054` | `ct_sidechannel` | `attack` | C1054: BIKE/HQC QC-MDPC Bit-Flipping Decoder Iteration Timing Attack & Guard. |
| `C1055` | `zk_verifiable` | `attack` | C1055: PlonK Custom-Gate Mutually-Exclusive Selector Overlap Attack & Guard. |
| `C1056` | `zk_verifiable` | `attack` | C1056: FRI Low-Degree Test Insufficient Query-Floor Soundness Attack & Guard. |
| `C1057` | `zk_verifiable` | `attack` | C1057: Plookup/Halo2 Duplicate Table-Entry Soundness Attack & Dedup Guard. |
| `C1058` | `hardware_faults` | `attack` | C1058: Spectre-BTI (Spectre v2) Indirect-Branch BTB Training Attack & Retpoline Guard. |
| `C1059` | `ct_sidechannel` | `attack` | C1059: JS/WASM NaN-Boxing Type-Confusion Timing Leak Attack & Constant-Time Tag Guard. |
| `C1060` | `ct_sidechannel` | `attack` | C1060: L1D Cache-Bank (mod 64B) Simultaneous Load Conflict Side-Channel Attack & Guard. |
