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

- **C299 (`c299_sidh_torsion_aux.py`)**: SIDH / isogeny torsion-point auxiliary-information 2-adic bit recovery (Castryck-Decru model) vs. CSIDH/SQIsign without auxiliary torsion images (`10/10` vs `0/10`).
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
- **C414 (`c414_frost_threshold_schnorr_drijvers_parallel.py`)**: FROST / MuSig1 unbound parallel-session nonce linearity key extraction vs. per-participant binding factor `rho_i`.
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
- **C487 (`c487_merkle_damgard_herding_nostradamus.py`)**: Kelsey-Kohno Nostradamus/Herding attack funneling post-event prefix into a pre-committed hash via 16-leaf diamond.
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
| **C606** | `c606_pqc_uov_kipnis_shamir_oil_subspace.py` | PQC / Algebraic | Balanced OV (`v = o`) leaves oil subspace invariant under `P1^-1 * P2` | Use unbalanced UOV (`v >= 2*o`) |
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
| **C622** | `c622_mpc_frost_musig2_rogue_key_aggregation.py` | MPC / Threshold | Naive Schnorr multisig `X1 * X2` allows rogue-key cancellation `g^d * X1^-1` | MuSig2/FROST KeyAgg coefficients `a_i = H(L || X_i)` |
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

<!-- BEGIN GENERATED REGISTRY INDEX -->
## Auto-Generated Registry Index (`C1`–`C1060`: `389` attack, `671` model; strength: `16` vector, `324` library, `720` self-built)

*Generated by `scripts/generate_weaknesses_doc.py` from `challenges/registry.py`.*

| ID | Script | Category | Kind | Strength | Summary |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `C1` | `c1_c2a_verify.py` | `general` | `model` | `self-built` | C1 (RSA-896) and C2A (RSA-250) Published Factorization Verification. |
| `C2B` | `c2b_factoring_ladder.py` | `rsa_factoring` | `model` | `self-built` | C2B: Scaled RSA Factoring Ladder (Pollard's rho + Brent) across 35-bit, 48-bit, and 60-bit semiprimes. |
| `C3` | `c3_batch_gcd.py` | `rsa_factoring` | `model` | `library` | C3: Shared-Prime Key Corpus (Batch GCD via Product Tree & Remainder Tree). |
| `C4` | `c4_wiener_sweep.py` | `rsa_factoring` | `model` | `self-built` | C4: Wiener Small-d Attack Sweep across delta in {0.20, 0.25, 0.28, 0.30, 0.33, 0.40}. |
| `C5` | `c5_hnp_fpylll_grid.py` | `ecc_dlog` | `model` | `library` | C5: ECDSA Biased-Nonce HNP Grid (P-256 & P-384) using fpylll LLL. |
| `C6` | `c6_ecdsa_nonce_reuse.py` | `ecc_dlog` | `attack` | `library` | C6: ECDSA Nonce Reuse on P-256 and P-384 (1,000 pairs per curve + 1,000 negative controls). |
| `C7` | `c7_coppersmith.sage` | `rsa_factoring` | `attack` | `library` | """ |
| `C8` | `c8_hastad_broadcast.py` | `rsa_factoring` | `attack` | `library` | C8: Hastad Broadcast Attack (e=3, k=3 recipients, 2048-bit moduli, 200 seeds) |
| `C9` | `c9_crt_fault.py` | `rsa_factoring` | `attack` | `library` | C9: Bellcore / CRT Fault Attack on 2048-bit RSA-CRT (1,000 signatures) |
| `C10` | `c10_bleichenbacher.py` | `rsa_factoring` | `model` | `library` | C10: Bleichenbacher (1998) PKCS#1 v1.5 Padding-Oracle Attack (1024-bit RSA). |
| `C11` | `c11_ascad_pca.py` | `ct_sidechannel` | `attack` | `vector` | C11: ASCAD Real Side-Channel Trace Evaluation (1st/2nd-order CPA + PCA Class-Mean Template). |
| `C12` | `c12_shor_and_resources.py` | `pqc_lattice` | `model` | `library` | C12: Shor's Period-Finding on N = 15, 21, 35 (20 runs each) |
| `C13` | `c13_pqc_acvp.py` | `pqc_lattice` | `model` | `vector` | C13: Post-Quantum Cryptography (FIPS 203 ML-KEM & FIPS 204 ML-DSA) ACVP Verification. |
| `C14` | `c14_common_modulus.py` | `rsa_factoring` | `attack` | `library` | C14: RSA Common Modulus Attack (2048-bit, 200 seeded trials). |
| `C15` | `c15_pohlig_hellman.py` | `ecc_dlog` | `attack` | `self-built` | C15: Pohlig-Hellman Discrete Log on Smooth-Order Multiplicative Group (50 seeded trials). |
| `C16` | `c16_invalid_curve_ecdh.py` | `ecc_dlog` | `attack` | `self-built` | C16: Invalid-Curve Attack on ECDH (Weierstrass curve without point-on-curve validation). |
| `C17` | `c17_aes_gcm_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | C17: AES-GCM Nonce-Reuse (Joux's Forbidden Attack). |
| `C18` | `c18_cbc_padding_oracle.py` | `symmetric_hash` | `attack` | `library` | C18: AES-CBC PKCS#7 Padding Oracle Attack (20 seeded messages). |
| `C19` | `c19_fermat_close_primes.py` | `rsa_factoring` | `attack` | `self-built` | C19: Fermat's Close-Prime RSA Factorization (2048-bit, \|p - q\| < 2^520, 20 seeded trials). |
| `C20` | `c20_franklin_reiter.py` | `rsa_factoring` | `attack` | `library` | C20: Franklin-Reiter Related-Message RSA Attack (e=3, 2048-bit, 50 seeded trials). |
| `C21` | `c21_mt19937_clone.py` | `general` | `attack` | `self-built` | C21: MT19937 State Cloning (Weak Randomness, 100/100 future outputs predicted). |
| `C22` | `c22_hash_length_extension.py` | `general` | `attack` | `self-built` | C22: SHA-256 Hash Length-Extension Attack on H(key \|\| msg) (20 seeded trials). |
| `C23` | `c23_e3_sig_forgery.py` | `rsa_factoring` | `attack` | `library` | C23: Bleichenbacher e=3 Signature Forgery (Lax PKCS#1 v1.5 Verifier, 2048-bit). |
| `C24` | `c24_lwe_bkz_ladder.py` | `pqc_lattice` | `attack` | `library` | C24: LWE / SIS Scaling Ladder with fpylll BKZ (n = 20, 30, 40; q = 3329). |
| `C25` | `c25_sha1_space_probes.py` | `symmetric_hash` | `attack` | `library` | C25: Three Cryptanalytic Space Probes on SHA-1 (Differential, Algebraic, Grover). |
| `C26` | `c26_boneh_durfee.sage` | `rsa_factoring` | `attack` | `library` | """ |
| `C27` | `c27_kocher_timing.py` | `ct_sidechannel` | `attack` | `library` | C27: Kocher-Style Differential Timing Attack on Variable-Time ModExp. |
| `C28` | `c28_ecdsa_lcg_nonces.py` | `ecc_dlog` | `attack` | `library` | C28: ECDSA with Linear-Congruential (LCG) Nonces k_i = (a*k_{i-1} + c) mod n. |
| `C29` | `c29_cayley_tensor_qubit.py` | `general` | `attack` | `library` | C29: Cayley-Unitary Tensor-Cell Qubit Simulator (GPU-ready). |
| `C30` | `c30_babai_cvp.py` | `pqc_lattice` | `attack` | `library` | C30: Babai's Nearest Plane CVP & LLL Orthogonality Defect. |
| `C31` | `c31_lwe_babai_cvp.py` | `pqc_lattice` | `attack` | `library` | C31: LWE-to-CVP Reduction via Babai's Nearest Plane & LLL/BKZ. |
| `C32` | `c32_bleichenbacher_fft_ecdsa.py` | `rsa_factoring` | `attack` | `library` | C32: Bleichenbacher-Style Fourier / Bias Attack on ECDSA Nonces. |
| `C33` | `c33_coppersmith_stereotyped.sage` | `rsa_factoring` | `attack` | `library` | """ |
| `C34` | `c34_rsa_lsb_oracle.py` | `rsa_factoring` | `model` | `library` | C34: RSA LSB / Parity Oracle Attack (1024-bit RSA). |
| `C35` | `c35_cbc_bitflip.py` | `symmetric_hash` | `attack` | `library` | C35: AES-CBC Bit-Flipping / Malleability Attack. |
| `C36` | `c36_ecdsa_malleability.py` | `ecc_dlog` | `attack` | `library` | C36: ECDSA Signature Malleability (s vs n - s) & Low-s Canonicalization. |
| `C37` | `c37_hastad_e5.py` | `rsa_factoring` | `attack` | `library` | C37: Hastad Broadcast Attack (e = 5, 1024-bit RSA). |
| `C38` | `c38_dh_small_subgroup.py` | `ecc_dlog` | `attack` | `self-built` | C38: Diffie-Hellman Small-Subgroup Confinement Attack. |
| `C39` | `c39_aes_ctr_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | C39: AES-CTR Nonce-Reuse Keystream Recovery (Many-Time Pad). |
| `C40` | `c40_weak_kdf_vs_pbkdf2.py` | `symmetric_hash` | `model` | `self-built` | C40: Weak Unsalted SHA-256 KDF Brute-Force vs PBKDF2-HMAC-SHA256 Stretch. |
| `C41` | `c41_weak_prng_rsa.py` | `rsa_factoring` | `attack` | `library` | C41: Weak-PRNG RSA Shared-Prime Keygen Attack. |
| `C42` | `c42_aes_ecb_distinguisher.py` | `symmetric_hash` | `attack` | `library` | C42: AES-ECB IND-CPA Distinguisher (Block-Repetition Leak). |
| `C43` | `c43_hmac_timing.py` | `ct_sidechannel` | `attack` | `self-built` | C43: HMAC Early-Exit Timing Side-Channel vs hmac.compare_digest. |
| `C44` | `c44_shamir_feldman_vss.py` | `symmetric_hash` | `model` | `self-built` | C44: Shamir Secret Sharing (t-of-n) & Feldman VSS Share-Forgery Detection. |
| `C45` | `c45_chacha20_poly1305_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | C45: ChaCha20-Poly1305 Nonce-Reuse Poly1305 Key Recovery & Forgery. |
| `C46` | `c46_rsa_blinding.py` | `ct_sidechannel` | `model` | `library` | C46: RSA Blinding Side-Channel Mitigation Demo. |
| `C47` | `c47_schnorr_rogue_key.py` | `ecc_dlog` | `attack` | `self-built` | C47: Schnorr Nonce-Reuse Key Recovery & Naive Multi-Sig Rogue-Key Attack. |
| `C48` | `c48_x25519_small_order.py` | `ecc_dlog` | `model` | `library` | C48: X25519 / Ed25519 Small-Order Point (Cofactor-8 Torsion) Check. |
| `C49` | `c49_merkle_second_preimage.py` | `symmetric_hash` | `model` | `self-built` | C49: Merkle Tree Second-Preimage / Leaf-Node Confusion Attack. |
| `C50` | `c50_jwt_key_confusion.py` | `symmetric_hash` | `model` | `library` | C50: JWT alg:none & RS256-to-HS256 Key-Confusion Forgery. |
| `C51` | `c51_dh_mitm_vs_signed_ecdhe.py` | `ecc_dlog` | `model` | `library` | C51: Unauthenticated Diffie-Hellman MitM vs Signed-Ephemeral ECDHE. |
| `C52` | `c52_hkdf_domain_separation.py` | `symmetric_hash` | `model` | `library` | C52: HKDF-SHA256 Domain-Separation & Key-Reuse Collision Demo. |
| `C53` | `c53_crt_fault_native_guard.py` | `rsa_factoring` | `attack` | `library` | C53: Native C++20 RSA-CRT Fault Guard & OpenMP Batched ModExp Verification. |
| `C54` | `c54_aes_gcm_non96_iv.py` | `symmetric_hash` | `model` | `library` | C54: AES-GCM Non-96-bit IV GHASH Collision Demo. |
| `C55` | `c55_textbook_rsa_homomorphism.py` | `rsa_factoring` | `attack` | `library` | C55: Textbook RSA Multiplicative Homomorphism & Existential Signature Forgery. |
| `C56` | `c56_shamir_biased_coeff.py` | `symmetric_hash` | `attack` | `self-built` | C56: Shamir Secret Sharing Biased-Coefficient Leak vs Full-Field CSPRNG. |
| `C57` | `c57_rsa_pss_vs_pkcs1v15.py` | `rsa_factoring` | `model` | `library` | C57: RSA-PSS Randomized Salt vs PKCS#1 v1.5 Deterministic Signature Comparison. |
| `C58` | `c58_chacha20_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | C58: ChaCha20 Stream-Cipher Nonce-Reuse Keystream Recovery (Two-Time Pad). |
| `C59` | `c59_ct_sbox_lookup.py` | `ct_sidechannel` | `model` | `library` | C59: Constant-Time C++20 AES S-Box Lookup (`c_sbox_ct_lookup`) Verification. |
| `C60` | `c60_ed25519_context_sep.py` | `ecc_dlog` | `model` | `library` | C60: Ed25519 Deterministic Signing & Domain-Separation Context Check. |
| `C61` | `c61_ct_memcmp.py` | `ct_sidechannel` | `attack` | `library` | C61: Constant-Time C++20 `c_memcmp_ct` Kernel Verification. |
| `C62` | `c62_manger_oracle.py` | `rsa_factoring` | `attack` | `library` | C62: RSA-OAEP Manger's Attack (1-Bit >= B Oracle) vs Uniform-Error Control. |
| `C63` | `c63_x25519_clamping.py` | `ecc_dlog` | `model` | `self-built` | C63: X25519 Scalar Clamping & Bit-Masking Invariants (RFC 7748). |
| `C64` | `c64_hybrid_x25519_mlkem.py` | `pqc_lattice` | `attack` | `library` | C64: Post-Quantum Hybrid KEM (X25519 + ML-KEM-768 via HKDF-SHA256). |
| `C65` | `c65_ct_select_u64.py` | `ct_sidechannel` | `model` | `library` | C65: Constant-Time C++20 `c_select_u64_ct` Conditional-Select Kernel. |
| `C66` | `c66_siv_nonce_misuse_resistant.py` | `pqc_lattice` | `attack` | `library` | C66: Nonce-Misuse-Resistant Synthetic-IV (SIV) AEAD Concept Demo. |
| `C67` | `c67_hybrid_ed25519_mldsa.py` | `pqc_lattice` | `attack` | `library` | C67: Post-Quantum Hybrid Signature (Ed25519 + ML-DSA-65). |
| `C68` | `c68_wiener_vs_bd_boundary.py` | `rsa_factoring` | `model` | `library` | C68: RSA Small-d Boundary Summary (Wiener 0.25 vs Boneh-Durfee 0.292). |
| `C69` | `c69_pollard_rho_dlog.py` | `rsa_factoring` | `model` | `self-built` | C69: Pollard's Rho Discrete-Log Attack (Floyd Cycle-Finding). |
| `C70` | `c70_birthday_collision.py` | `general` | `model` | `self-built` | C70: Birthday Collision Attack on Truncated Hash (32-bit SHA-256 Prefix). |
| `C71` | `c71_cbcmac_forgery.py` | `symmetric_hash` | `attack` | `library` | C71: CBC-MAC Variable-Length Message Forgery vs Length-Prefixed / HMAC Control. |
| `C72` | `c72_rsa_leaked_dp.py` | `rsa_factoring` | `attack` | `library` | C72: RSA-CRT Prime Recovery from Leaked d_p Only. |
| `C73` | `c73_pollard_p_minus_1.py` | `rsa_factoring` | `attack` | `library` | C73: Pollard's p - 1 Smooth-Prime RSA Factoring. |
| `C74` | `c74_williams_p_plus_1.py` | `rsa_factoring` | `attack` | `library` | C74: Williams' p + 1 Smooth-Order RSA Factoring (Lucas Sequences). |
| `C75` | `c75_lenstra_ecm.py` | `rsa_factoring` | `attack` | `library` | C75: Lenstra Elliptic-Curve Method (ECM) Small-Factor Extraction. |
| `C76` | `c76_ct_cswap_u64.py` | `ct_sidechannel` | `model` | `library` | C76: Constant-Time C++20 `c_ct_cswap_u64` Conditional-Swap Kernel Verification. |
| `C77` | `c77_suite_pca_telemetry.py` | `ct_sidechannel` | `model` | `vector` | C77: Suite-Wide PCA Telemetry over RESULTS.json (C1-C130). |
| `C78` | `c78_hastad_linear_scale.py` | `rsa_factoring` | `attack` | `library` | C78: Hastad Broadcast Attack with Known Scaling (m_i = a_i * m, e = 3). |
| `C79` | `c79_aes_gcm_multiblock_aad.py` | `symmetric_hash` | `attack` | `library` | C79: AES-GCM Forbidden-Attack Multi-Block + Non-Empty AAD Forgery. |
| `C80` | `c80_ct_add_sub_mod64.py` | `ct_sidechannel` | `model` | `library` | C80: Constant-Time C++20 `c_add_mod64_ct` & `c_sub_mod64_ct` Verification. |
| `C81` | `c81_ct_mul_inv_mod64.py` | `ct_sidechannel` | `model` | `library` | C81: Constant-Time C++20 `c_mul_mod64_ct` & `c_inv_mod64_ct` (Fermat Inversion). |
| `C82` | `c82_rsa_cross_mode_confusion.py` | `rsa_factoring` | `model` | `library` | C82: RSA PKCS#1 v1.5 Cross-Mode Padding Confusion (0x00 0x02 vs 0x00 0x01). |
| `C83` | `c83_elgamal_malleability_reuse.py` | `protocols_mpc` | `model` | `self-built` | C83: ElGamal Ciphertext Malleability & Signature Nonce-Reuse Key Recovery. |
| `C84` | `c84_sha3_sponge_immunity.py` | `symmetric_hash` | `attack` | `self-built` | C84: SHA-3 (Keccak Sponge) Length-Extension Immunity vs SHA-256. |
| `C85` | `c85_paillier_malleability.py` | `protocols_mpc` | `attack` | `library` | C85: Paillier Additive Homomorphic Malleability vs Authenticated Ciphertext. |
| `C86` | `c86_crt_fault_vs_native.py` | `rsa_factoring` | `attack` | `library` | C86: RSA-CRT Unguarded Fault Recovery vs Native C++20 Guarded Verification. |
| `C87` | `c87_scrypt_vs_sha256.py` | `symmetric_hash` | `model` | `self-built` | C87: Memory-Hard Scrypt KDF vs Unsalted SHA-256 Rainbow-Table Precomputation. |
| `C88` | `c88_ct_eq_lt_u64.py` | `ct_sidechannel` | `model` | `library` | C88: Constant-Time C++20 `c_ct_eq_u64` & `c_ct_lt_u64` Comparison Kernels. |
| `C89` | `c89_ct_zero_nonzero.py` | `ct_sidechannel` | `model` | `library` | C89: Constant-Time C++20 `c_ct_zero_u64` & `c_ct_nonzero_u64` Predicates. |
| `C90` | `c90_rsa_e3_low_msg.py` | `rsa_factoring` | `attack` | `library` | C90: RSA e=3 Low-Message Cube-Root Attack (Single Ciphertext, No Broadcast). |
| `C91` | `c91_forward_secrecy_ecdhe.py` | `ecc_dlog` | `attack` | `library` | C91: Static-Static DH Forward-Secrecy Failure vs Ephemeral ECDHE. |
| `C92` | `c92_chacha20_aad_tag_integrity.py` | `symmetric_hash` | `attack` | `library` | C92: ChaCha20-Poly1305 AAD Tampering & Tag-Corruption Rejection. |
| `C93` | `c93_ed25519_batch_verify.py` | `ecc_dlog` | `model` | `library` | C93: Ed25519 Batch Verification & Single-Invalid-Signature Detection. |
| `C94` | `c94_hkdf_entropy_extract.py` | `symmetric_hash` | `model` | `library` | C94: HKDF-Extract Entropy Extraction from Biased IKM. |
| `C95` | `c95_ct_memzero.py` | `ct_sidechannel` | `model` | `library` | C95: Volatile Secure Memory Zeroization (c_ct_memzero) |
| `C96` | `c96_aes_gcm_tag_truncation.py` | `symmetric_hash` | `model` | `library` | C96: AES-GCM Tag Truncation Blind Forgery |
| `C97` | `c97_sig_size_speed_bench.py` | `general` | `model` | `library` | C97: Signature Size & Verification Benchmark (RSA-PSS vs Ed25519 vs ECDSA P-256) |
| `C98` | `c98_dh_generator_validation.py` | `ecc_dlog` | `model` | `self-built` | C98: Diffie-Hellman Malicious Peer Public Key (pub=1 / pub=p-1) Collapse |
| `C99` | `c99_lamport_ots_reuse.py` | `general` | `model` | `self-built` | C99: Lamport One-Time Signature (OTS) Key-Reuse Exposure |
| `C100` | `c100_milestone_integrity.py` | `general` | `model` | `vector` | C100: Suite-Wide Milestone Integrity Gate (C1-C1060) |
| `C101` | `c101_wots_checksum_forgery.py` | `pqc_lattice` | `model` | `self-built` | C101: Winternitz One-Time Signature (WOTS) Checksum Omission Forgery |
| `C102` | `c102_hpke_context_binding.py` | `protocols_mpc` | `attack` | `library` | C102: HPKE (X25519 + HKDF-SHA256 + AES-256-GCM) Context Binding |
| `C103` | `c103_ct_memcpy_if.py` | `ct_sidechannel` | `model` | `library` | C103: Constant-Time Conditional Buffer Copy (c_ct_memcpy_if) |
| `C104` | `c104_hmac_short_key_bruteforce.py` | `pqc_lattice` | `attack` | `self-built` | C104: Weak 16-Bit HMAC Key Exhaustive Search vs 256-Bit Key Control |
| `C105` | `c105_pbkdf2_salt_reuse.py` | `symmetric_hash` | `attack` | `self-built` | C105: Password-Hash Salt Reuse Collision vs Per-User Random Salt |
| `C106` | `c106_merkle_inclusion_proof.py` | `symmetric_hash` | `attack` | `self-built` | C106: RFC 6962 Domain-Separated Merkle Inclusion Proofs |
| `C107` | `c107_aead_key_commitment.py` | `symmetric_hash` | `attack` | `library` | C107: AEAD Key Commitment (SHA-256 Key-Commitment Tag) |
| `C108` | `c108_ct_cswap_bytes.py` | `ct_sidechannel` | `model` | `library` | C108: Constant-Time Conditional Byte-Buffer Swap (c_ct_cswap_bytes) |
| `C109` | `c109_ecdsa_rfc6979_determinism.py` | `ecc_dlog` | `model` | `self-built` | C109: RFC 6979 Deterministic ECDSA Nonce Derivation (HMAC-DRBG) |
| `C110` | `c110_shamir_share_refresh.py` | `symmetric_hash` | `attack` | `self-built` | C110: Proactive Secret Sharing (Shamir 3-of-5 Share Refresh) |
| `C111` | `c111_rsa_pss_salt_length.py` | `rsa_factoring` | `model` | `library` | C111: RSA-PSS Salt Length (salt_length=0 Deterministic vs MAX_LENGTH) |
| `C112` | `c112_hkdf_expand_limit.py` | `symmetric_hash` | `model` | `library` | C112: RFC 5869 HKDF-SHA256 Output Length Limit (255 * HashLen) |
| `C113` | `c113_aes_gcm_zero_iv_leak.py` | `symmetric_hash` | `attack` | `library` | C113: AES-GCM Fixed/Zero-IV Deterministic Ciphertext Equality Leak |
| `C114` | `c114_ct_minmax_u64.py` | `ct_sidechannel` | `model` | `library` | C114: Constant-Time C++20 min/max on uint64_t (c_ct_min_u64 / c_ct_max_u64) |
| `C115` | `c115_ed25519_canonical_s_check.py` | `ecc_dlog` | `attack` | `library` | C115: Ed25519 RFC 8032 Canonical S < L Malleability Rejection |
| `C116` | `c116_rsa_oaep_label_binding.py` | `rsa_factoring` | `attack` | `library` | C116: RSA-OAEP Label Context Binding |
| `C117` | `c117_hmac_truncation_forgery.py` | `symmetric_hash` | `model` | `self-built` | C117: 8-Bit Truncated HMAC-SHA512 Blind Forgery vs Full 512-Bit Tag |
| `C118` | `c118_p256_offcurve_point_rejection.py` | `general` | `model` | `library` | C118: NIST P-256 ECDH Off-Curve Public Key Point Rejection |
| `C119` | `c119_aes_gmac_aad_only.py` | `symmetric_hash` | `attack` | `library` | C119: AES-GMAC (AAD-Only Authentication with Empty Plaintext) |
| `C120` | `c120_ct_rotate_u64.py` | `ct_sidechannel` | `model` | `library` | C120: Constant-Time UB-Free 64-Bit Bit Rotations (c_ct_rotl64 / c_ct_rotr64) |
| `C121` | `c121_x448_key_agreement.py` | `general` | `model` | `library` | C121: RFC 7748 X448 (Curve448) 56-Byte ECDH Key Agreement |
| `C122` | `c122_ed448_sign_verify.py` | `ecc_dlog` | `attack` | `library` | C122: RFC 8032 Ed448 (114-Byte Signature) Sign/Verify & Tamper Rejection |
| `C123` | `c123_aes_key_wrap_rfc3394.py` | `symmetric_hash` | `attack` | `library` | C123: RFC 3394 AES Key Wrap Integrity & Tamper Rejection |
| `C124` | `c124_poly1305_mac_standalone.py` | `symmetric_hash` | `attack` | `library` | C124: Standalone Poly1305 One-Time MAC Integrity & Tamper Rejection |
| `C125` | `c125_aes_key_wrap_with_padding.py` | `symmetric_hash` | `model` | `library` | C125: RFC 5649 AES Key Wrap with Padding (Non-Aligned Key Lengths) |
| `C126` | `c126_ct_bswap_popcount64.py` | `ct_sidechannel` | `model` | `library` | C126: Constant-Time SWAR 64-Bit Byte-Swap & Popcount (c_ct_bswap64 / popcount64) |
| `C127` | `c127_blake2b_keyed_mac.py` | `symmetric_hash` | `attack` | `self-built` | C127: BLAKE2b Keyed MAC & Personalization Domain Separation |
| `C128` | `c128_shake256_xof_domain_sep.py` | `symmetric_hash` | `model` | `self-built` | C128: SHAKE256 XOF Prefix-Collision vs Domain Separation |
| `C129` | `c129_aes_ccm_aead.py` | `symmetric_hash` | `attack` | `library` | C129: RFC 3610 AES-256-CCM Authenticated Encryption |
| `C130` | `c130_hkdf_expand_equivalence.py` | `symmetric_hash` | `model` | `library` | C130: RFC 5869 HKDFExpand Equivalence vs Full HKDF |
| `C131` | `c131_aes_gcmsiv_nonce_misuse.py` | `symmetric_hash` | `attack` | `library` | C131: RFC 8452 AES-256-GCM-SIV Nonce-Misuse Resistance |
| `C132` | `c132_scrypt_cost_scaling.py` | `general` | `model` | `self-built` | C132: RFC 7914 Scrypt Cost-Parameter Scaling (n=2^12 vs n=2^14) |
| `C133` | `c133_ct_clz_ctz64.py` | `ct_sidechannel` | `model` | `library` | C133: Constant-Time UB-Free 64-Bit CLZ & CTZ (c_ct_clz64 / c_ct_ctz64) |
| `C134` | `c134_ecdsa_secp256k1_low_s.py` | `ecc_dlog` | `attack` | `library` | C134: secp256k1 ECDSA Sign/Verify & BIP-62 Low-S Canonicalization |
| `C135` | `c135_sha512_256_distinct_iv.py` | `ct_sidechannel` | `model` | `self-built` | C135: FIPS 180-4 SHA-512/256 Distinct IVs vs Naive Truncated SHA-512 |
| `C136` | `c136_x509_ed25519_cert_verify.py` | `ecc_dlog` | `attack` | `library` | C136: X.509 v3 Ed25519 Self-Signed Certificate Verification & TBS Tamper Check |
| `C137` | `c137_aes_ocb3_aead.py` | `symmetric_hash` | `attack` | `library` | C137: RFC 7253 AES-256-OCB3 Authenticated Encryption |
| `C138` | `c138_x509_ca_chain_verify.py` | `protocols_mpc` | `attack` | `library` | C138: 2-Level X.509 v3 Root CA -> Leaf Ed25519 Certificate Chain Verification |
| `C139` | `c139_ct_absdiff_satsub_u64.py` | `ct_sidechannel` | `model` | `library` | C139: Constant-Time 64-Bit abs_diff & sat_sub (c_ct_abs_diff_u64 / sat_sub_u64) |
| `C140` | `c140_hkdf_sha512_ceiling.py` | `symmetric_hash` | `model` | `library` | C140: RFC 5869 HKDF-SHA512 vs HKDF-SHA256 & 16,320-Byte Ceiling |
| `C141` | `c141_rsa_oaep_ind_cpa.py` | `rsa_factoring` | `attack` | `library` | C141: RSA-2048 OAEP IND-CPA Randomization & Ciphertext Tamper Rejection |
| `C142` | `c142_hmac_sha3_256_integrity.py` | `symmetric_hash` | `attack` | `self-built` | C142: HMAC-SHA3-256 Message Authentication & Tamper Rejection |
| `C143` | `c143_aes_ecb_byte_at_a_time.py` | `symmetric_hash` | `attack` | `library` | C143: AES-ECB Byte-at-a-Time Chosen-Plaintext Oracle Attack (Cryptopals #12) |
| `C144` | `c144_aes_cbc_iv_equals_key.py` | `symmetric_hash` | `attack` | `library` | C144: AES-CBC IV == Key Key-Recovery Attack (Cryptopals #27) |
| `C145` | `c145_ecdsa_related_nonce_offset.py` | `ecc_dlog` | `attack` | `self-built` | C145: ECDSA P-256 Related-Nonce Key Recovery (k2 = k1 + delta) |
| `C146` | `c146_rsa_blind_sig_forgery.py` | `rsa_factoring` | `attack` | `library` | C146: Textbook RSA Unconstrained Blind-Signature Forgery |
| `C147` | `c147_rc4_second_byte_bias.py` | `symmetric_hash` | `model` | `library` | C147: RC4 Mantin-Shamir Second-Byte Zero Bias Attack |
| `C148` | `c148_truncated_lcg_crack.py` | `general` | `attack` | `self-built` | C148: Truncated 48-Bit LCG (java.util.Random-Style) State Recovery |
| `C149` | `c149_aes_ecb_cut_and_paste.py` | `symmetric_hash` | `attack` | `library` | C149: AES-ECB Cut-and-Paste Block-Splicing Attack (Cryptopals #13) |
| `C150` | `c150_aes_ctr_bitflip_privilege.py` | `symmetric_hash` | `attack` | `library` | C150: AES-CTR Unauthenticated Bit-Flipping Attack (Cryptopals #26) |
| `C151` | `c151_repeating_key_xor_crack.py` | `symmetric_hash` | `attack` | `library` | C151: Repeating-Key XOR / Vigenere Cryptanalysis (Cryptopals #6) |
| `C152` | `c152_rsa_leaked_d_factoring.py` | `rsa_factoring` | `attack` | `library` | C152: RSA Factoring from Leaked (N, e, d) via Square-Root of Unity |
| `C153` | `c153_xorshift32_state_inversion.py` | `symmetric_hash` | `attack` | `self-built` | C153: Xorshift32 Bijective State Inversion Attack |
| `C154` | `c154_rabin_cca_factoring.py` | `rsa_factoring` | `attack` | `library` | C154: Rabin (e = 2) Chosen-Ciphertext Factoring Attack |
| `C155` | `c155_aes_ecb_random_prefix_oracle.py` | `symmetric_hash` | `attack` | `library` | C155: AES-ECB Byte-at-a-Time with Unknown Random Prefix (Cryptopals #14) |
| `C156` | `c156_ctr_many_time_pad_crack.py` | `symmetric_hash` | `attack` | `library` | C156: AES-CTR Fixed-Nonce Many-Time-Pad Attack (Cryptopals #20) |
| `C157` | `c157_srp_zero_key_bypass.py` | `general` | `attack` | `self-built` | C157: SRP-6a Zero-Client-Key (A = 0 mod N) Login Bypass (Cryptopals #37) |
| `C158` | `c158_ecdsa_small_k_bruteforce.py` | `ecc_dlog` | `attack` | `self-built` | C158: ECDSA P-256 16-Bit Nonce (k < 65536) Single-Signature Key Recovery |
| `C159` | `c159_cbc_mac_iv_forgery.py` | `symmetric_hash` | `attack` | `library` | C159: CBC-MAC Attacker-Controlled IV Forgery (Cryptopals #49) |
| `C160` | `c160_joux_multicollision.py` | `general` | `attack` | `self-built` | C160: Joux's Merkle-Damgard 2^k Multicollision Attack |
| `C161` | `c161_knapsack_lll_break.py` | `general` | `attack` | `library` | C161: Merkle-Hellman Knapsack Cryptosystem Break via fpylll LLL |
| `C162` | `c162_rsa_leaked_phi_factoring.py` | `rsa_factoring` | `attack` | `library` | C162: RSA-2048 Closed-Form Factoring from Leaked phi(N) |
| `C163` | `c163_hill_cipher_kpa_break.py` | `symmetric_hash` | `attack` | `library` | C163: Hill Cipher (4x4 mod 251) Known-Plaintext Matrix Inversion Attack |
| `C164` | `c164_mitm_double_aes.py` | `symmetric_hash` | `attack` | `library` | C164: Meet-in-the-Middle Attack on Double-AES (12-Bit Reduced Keys) |
| `C165` | `c165_lfsr_berlekamp_massey.py` | `general` | `attack` | `library` | C165: LFSR Stream Cipher Break via Berlekamp-Massey Algorithm |
| `C166` | `c166_bsgs_dlog_32bit.py` | `ecc_dlog` | `attack` | `self-built` | C166: Baby-Step Giant-Step (BSGS) O(sqrt(q)) Discrete-Log Attack |
| `C167` | `c167_crc32_linearity_forgery.py` | `general` | `attack` | `self-built` | C167: CRC32 Linearity / Unkeyed Integrity Forgery |
| `C168` | `c168_ecdsa_cross_user_nonce_reuse.py` | `ecc_dlog` | `attack` | `self-built` | C168: ECDSA Cross-User Nonce Reuse Attack |
| `C169` | `c169_affine_cipher_kpa_break.py` | `symmetric_hash` | `attack` | `library` | C169: Affine Cipher (C = a*P + b mod 256) Known-Plaintext Key Recovery |
| `C170` | `c170_aes_cfb_bitflip_forgery.py` | `symmetric_hash` | `attack` | `library` | C170: AES-128-CFB Unauthenticated Bit-Flipping Forgery |
| `C171` | `c171_aes_ofb_iv_reuse.py` | `symmetric_hash` | `attack` | `library` | C171: AES-128-OFB IV-Reuse Keystream Recovery |
| `C172` | `c172_dixon_random_squares.py` | `general` | `model` | `self-built` | C172: Dixon's Random Squares Factoring Attack |
| `C173` | `c173_shamir_additive_malleability.py` | `symmetric_hash` | `attack` | `self-built` | C173: Unauthenticated Shamir Secret Sharing Additive Malleability |
| `C174` | `c174_elgamal_small_order_gen.py` | `protocols_mpc` | `attack` | `self-built` | C174: ElGamal Small-Order Generator (q = 257) Key Recovery |
| `C175` | `c175_feistel_2round_kpa_break.py` | `symmetric_hash` | `attack` | `library` | C175: 2-Round Feistel Cipher Chosen-Plaintext Key Recovery |
| `C176` | `c176_rsa_common_prime_multi_target.py` | `rsa_factoring` | `attack` | `library` | C176: Multi-Target RSA Shared-Prime GCD Corpus Attack (50 Keys) |
| `C177` | `c177_aes_cbc_chosen_iv_distinguisher.py` | `symmetric_hash` | `attack` | `library` | C177: AES-CBC Predictable-IV IND-CPA Distinguisher (BEAST-Style) |
| `C178` | `c178_caesar_chi_squared_break.py` | `symmetric_hash` | `attack` | `library` | C178: Caesar / Byte-Shift Cipher Automated Chi-Squared Break |
| `C179` | `c179_ecdsa_zero_sig_bypass.py` | `ecc_dlog` | `model` | `self-built` | C179: ECDSA r=0 / s=0 Signature Verification Bypass (Psychic Signatures) |
| `C180` | `c180_rsa_degenerate_e1.py` | `rsa_factoring` | `attack` | `library` | C180: RSA Degenerate Exponent (e = 1) Trivial Encryption & Signature Forgery |
| `C181` | `c181_otp_crib_drag_recovery.py` | `general` | `model` | `self-built` | C181: Two-Time-Pad (OTP Key Reuse) Automated Crib-Dragging Attack |
| `C182` | `c182_pollard_pm1_factoring.py` | `rsa_factoring` | `attack` | `library` | C182: Pollard's p-1 Factoring on B-Smooth RSA Primes |
| `C183` | `c183_pollard_rho_dlog.py` | `rsa_factoring` | `attack` | `library` | C183: Pollard's Rho Discrete Logarithm (Floyd Cycle Detection) |
| `C184` | `c184_rsa_small_m_cuberoot.py` | `rsa_factoring` | `attack` | `library` | C184: RSA e=3 Unpadded Small-Message Cube-Root Recovery |
| `C185` | `c185_dh_unauthenticated_mitm.py` | `ecc_dlog` | `attack` | `library` | C185: Unauthenticated Diffie-Hellman Active MITM Attack |
| `C186` | `c186_cbcmac_length_extension.py` | `symmetric_hash` | `attack` | `library` | C186: CBC-MAC Variable-Length Message Extension Forgery |
| `C187` | `c187_vigenere_ic_break.py` | `symmetric_hash` | `attack` | `library` | C187: Vigenere Cipher Index-of-Coincidence & Chi-Squared Break |
| `C188` | `c188_rsa_crt_dp_dq_mismatch.py` | `rsa_factoring` | `attack` | `library` | C188: RSA-CRT dp/dq Fault-Injection Key Recovery |
| `C189` | `c189_ecb_block_reordering.py` | `symmetric_hash` | `attack` | `library` | C189: AES-ECB Ciphertext Block-Reordering Forgery |
| `C190` | `c190_dsa_nonce_reuse_recovery.py` | `general` | `attack` | `library` | C190: Classic DSA (Z_p*) Nonce-Reuse Private Key Recovery |
| `C191` | `c191_hmac_equivalent_keys.py` | `symmetric_hash` | `attack` | `self-built` | C191: HMAC-SHA256 Equivalent-Key Collisions |
| `C192` | `c192_columnar_transposition_break.py` | `general` | `attack` | `library` | C192: Columnar Transposition Cipher Automated Crib Break |
| `C193` | `c193_rsa_small_crt_dp.py` | `rsa_factoring` | `attack` | `library` | C193: RSA Small CRT Exponent (dp) Factoring Attack |
| `C194` | `c194_cbc_tail_truncation_forgery.py` | `symmetric_hash` | `attack` | `library` | C194: AES-CBC Unauthenticated Tail-Truncation Forgery |
| `C195` | `c195_ecdsa_partial_nonce_search.py` | `ecc_dlog` | `attack` | `library` | C195: ECDSA Single-Signature Partial-Nonce Suffix Search |
| `C196` | `c196_paillier_reused_r_leak.py` | `protocols_mpc` | `attack` | `library` | C196: Paillier Encryption Reused-Randomness Plaintext-Difference Leak |
| `C197` | `c197_rail_fence_cipher_break.py` | `symmetric_hash` | `attack` | `library` | C197: Rail-Fence Transposition Cipher Automated Crib Break |
| `C198` | `c198_xtea_reduced_round_diff.py` | `symmetric_hash` | `model` | `self-built` | C198: Reduced-Round (2-Round) XTEA Differential Distinguisher |
| `C199` | `c199_schnorr_nonce_reuse_recovery.py` | `ecc_dlog` | `attack` | `library` | C199: Schnorr Signature Nonce-Reuse Private Key Recovery |
| `C200` | `c200_bicentennial_milestone_gate.py` | `general` | `model` | `vector` | C200: Bicentennial Milestone Integrity & Coverage Gate (C1-C200) |
| `C201` | `c201_aes_gcm_siv_vs_gcm_nonce_reuse.py` | `symmetric_hash` | `attack` | `library` | C201: AES-GCM Nonce-Reuse Keystream Recovery vs AES-GCM-SIV Resistance |
| `C202` | `c202_rsa_pkcs1v15_bleichenbacher_06_cube.py` | `rsa_factoring` | `attack` | `library` | C202: Bleichenbacher '06 RSA e=3 Signature Forgery (Trailing Garbage) |
| `C203` | `c203_ecdsa_sighash_single_bug.py` | `ecc_dlog` | `attack` | `library` | C203: Bitcoin SIGHASH_SINGLE Constant-Hash (0x01...00) Replay Forgery |
| `C204` | `c204_md_chosen_prefix_collision.py` | `general` | `attack` | `self-built` | C204: Toy Merkle-Damgard Chosen-Prefix Collision Attack |
| `C205` | `c205_substitution_cipher_bigram_break.py` | `general` | `attack` | `library` | C205: Monoalphabetic Substitution Cipher Frequency-Order Break |
| `C206` | `c206_rsa_small_e_coppersmith_pad.py` | `rsa_factoring` | `attack` | `library` | C206: RSA e=3 Known-Prefix Short-Suffix Recovery |
| `C207` | `c207_chacha20_poly1305_poly_key_reuse.py` | `symmetric_hash` | `model` | `self-built` | C207: Poly1305 One-Time Key Reuse MAC Forgery |
| `C208` | `c208_jwt_alg_none_bypass.py` | `symmetric_hash` | `attack` | `self-built` | C208: JWT `alg: none` Signature-Stripping Authentication Bypass |
| `C209` | `c209_ecdh_twist_security_leak.py` | `ecc_dlog` | `model` | `self-built` | C209: Elliptic Curve Quadratic-Twist ECDH Small-Subgroup Key-Bit Leak |
| `C210` | `c210_des_weak_key_involution.py` | `symmetric_hash` | `attack` | `library` | C210: Feistel / DES Weak-Key Involution Property (E_K(E_K(P)) = P) |
| `C211` | `c211_pbkdf2_hmac_key_wrap_equiv.py` | `symmetric_hash` | `attack` | `self-built` | C211: PBKDF2-HMAC-SHA256 Long-Password Equivalence Collision |
| `C212` | `c212_rsa_malleable_unpadded_multiply.py` | `rsa_factoring` | `attack` | `library` | C212: Unpadded RSA Chosen-Ciphertext Multiplicative Blinding Attack |
| `C213` | `c213_aes_gcm_short_nonce_collision.py` | `pqc_lattice` | `attack` | `library` | C213: AES-GCM Short (20-bit) Nonce Birthday Collision & Keystream Recovery |
| `C214` | `c214_ecdsa_pubkey_recovery_ambiguity.py` | `ecc_dlog` | `attack` | `self-built` | C214: ECDSA Public-Key Recovery Ambiguity (Missing Recovery ID `v`) |
| `C215` | `c215_elgamal_ciphertext_malleability.py` | `protocols_mpc` | `attack` | `library` | C215: ElGamal Multiplicative Ciphertext Malleability Forgery |
| `C216` | `c216_sha256_xor_mac_forgery.py` | `symmetric_hash` | `attack` | `self-built` | C216: Naive XOR-of-Block-Hashes MAC Forgery |
| `C217` | `c217_rc4_weak_iv_fms_bias.py` | `symmetric_hash` | `attack` | `library` | C217: RC4 Fluhrer-Mantin-Shamir (FMS) Weak-IV Key-Byte Recovery |
| `C218` | `c218_playfair_digraph_symmetry_break.py` | `symmetric_hash` | `attack` | `library` | C218: Playfair Cipher Reverse-Digraph Symmetry Distinguisher |
| `C219` | `c219_rsa_multi_prime_shared_factor.py` | `rsa_factoring` | `attack` | `library` | C219: Multi-Prime RSA (N = p*q*r) Shared-Factor GCD Corpus Recovery |
| `C220` | `c220_aes_cbc_iv_first_block_forge.py` | `symmetric_hash` | `attack` | `library` | C220: AES-CBC First-Block Arbitrary Forgery via IV Manipulation |
| `C221` | `c221_ed25519_small_order_pubkey_bypass.py` | `ecc_dlog` | `model` | `self-built` | C221: Ed25519 Cofactor / Identity Public-Key Verification Bypass |
| `C222` | `c222_dh_composite_modulus_crt.py` | `ecc_dlog` | `attack` | `library` | C222: Diffie-Hellman Composite-Modulus CRT Discrete Log Reduction |
| `C223` | `c223_hmac_prefix_oracle_forgery.py` | `symmetric_hash` | `attack` | `self-built` | C223: Byte-by-Byte HMAC Forgery via Early-Exit Prefix-Length Oracle |
| `C224` | `c224_feistel_slide_attack_distinguisher.py` | `symmetric_hash` | `attack` | `self-built` | C224: Identical-Round-Key Feistel Slide-Attack Distinguisher |
| `C225` | `c225_aes_ctr_counter_wrap_reuse.py` | `symmetric_hash` | `attack` | `library` | C225: AES-CTR Small-Counter (8-bit) Wraparound Keystream Reuse |
| `C226` | `c226_rsa_fermat_imbalanced_shift.py` | `rsa_factoring` | `attack` | `library` | C226: Generalized Fermat Factoring on Small-Ratio Primes (p ~ k*q) |
| `C227` | `c227_aes_gcm_zero_ghash_key_forgery.py` | `symmetric_hash` | `attack` | `library` | C227: AES-GCM Zero GHASH Subkey (H = 0) Universal Tag Forgery |
| `C228` | `c228_ecdsa_hash_truncation_confusion.py` | `ecc_dlog` | `attack` | `library` | C228: ECDSA Raw-Message Truncation Confusion Forgery |
| `C229` | `c229_shamir_threshold_boundary.py` | `symmetric_hash` | `model` | `self-built` | C229: Shamir (t, n) Secret Sharing Threshold Boundary Verification |
| `C230` | `c230_speck_reduced_round_diff.py` | `symmetric_hash` | `model` | `self-built` | C230: Reduced-Round (1-Round) Speck32/64 Differential Distinguisher |
| `C231` | `c231_crc16_linearity_patch.py` | `general` | `attack` | `self-built` | C231: CRC-16/CCITT Linearity Forgery (Arbitrary Payload Patching) |
| `C232` | `c232_atbash_involution_break.py` | `symmetric_hash` | `attack` | `library` | C232: Atbash / Fixed-Involution Cipher Automated Recovery |
| `C233` | `c233_rsa_reused_prime_different_e.py` | `rsa_factoring` | `attack` | `library` | C233: RSA Shared-Prime Cross-Key Private-Exponent Recovery |
| `C234` | `c234_aes_cbc_iv_reuse_prefix_leak.py` | `symmetric_hash` | `attack` | `library` | C234: AES-CBC Static-IV Common-Prefix Distinguisher |
| `C235` | `c235_ecdsa_cross_domain_k_reuse.py` | `ecc_dlog` | `attack` | `library` | C235: ECDSA Cross-Domain Deterministic-Nonce Reuse Key Recovery |
| `C236` | `c236_hkdf_salt_zero_vs_empty.py` | `symmetric_hash` | `attack` | `library` | C236: HKDF-SHA256 RFC 5869 `salt=None` vs All-Zero Salt Equivalence |
| `C237` | `c237_tea_equivalent_keys_property.py` | `symmetric_hash` | `attack` | `library` | C237: TEA (Tiny Encryption Algorithm) Equivalent-Key Collision |
| `C238` | `c238_rot13_self_inverse_break.py` | `general` | `attack` | `library` | C238: ROT13 Self-Inverse Substitution Automated Recovery |
| `C239` | `c239_merkle_tree_odd_leaf_duplication.py` | `symmetric_hash` | `attack` | `self-built` | C239: Bitcoin Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459) |
| `C240` | `c240_rsa_wiener_small_d_512.py` | `rsa_factoring` | `attack` | `library` | C240: RSA Wiener Continued-Fraction Recovery on 512-bit Small-d Keys |
| `C241` | `c241_aes_ecb_known_block_dictionary.py` | `symmetric_hash` | `attack` | `library` | C241: AES-ECB Known-Block Dictionary Attack on Status Tokens |
| `C242` | `c242_ecdsa_low_r_grinding_distinguisher.py` | `ecc_dlog` | `attack` | `library` | C242: ECDSA Low-r Signature Grinding Bias Distinguisher |
| `C243` | `c243_chacha20_counter_overlap_reuse.py` | `symmetric_hash` | `attack` | `library` | C243: ChaCha20 Overlapping Block-Counter Keystream Reuse |
| `C244` | `c244_pbkdf2_iter1_pin_crack.py` | `symmetric_hash` | `attack` | `self-built` | C244: PBKDF2-HMAC-SHA256 Single-Iteration (iter=1) Low-Entropy PIN Crack |
| `C245` | `c245_polybius_square_break.py` | `symmetric_hash` | `attack` | `library` | C245: Polybius Square Coordinate Substitution Automated Recovery |
| `C246` | `c246_sha256_concat_field_confusion.py` | `symmetric_hash` | `attack` | `self-built` | C246: SHA-256 Flat-Concatenation Multi-Field Hash Ambiguity |
| `C247` | `c247_mlkem_fo_implicit_rejection.py` | `pqc_lattice` | `model` | `self-built` | C247: ML-KEM Fujisaki-Okamoto Implicit vs. Explicit Rejection CCA Oracle |
| `C248` | `c248_ed25519ph_domain_confusion.py` | `ecc_dlog` | `attack` | `library` | C248: Ed25519 vs. Ed25519ph Domain-Separation Confusion |
| `C249` | `c249_aead_invisible_salamander_commitment.py` | `symmetric_hash` | `attack` | `self-built` | C249: AEAD Key-Commitment (Invisible Salamander) vs. Committing Tag Binding |
| `C250` | `c250_quarter_millennium_milestone_gate.py` | `general` | `model` | `vector` | C250: Quarter-Millennium Milestone Integrity & Coverage Gate (C1-C250) |
| `C251` | `c251_frozen_heart_fiat_shamir.py` | `symmetric_hash` | `attack` | `self-built` | C251: Frozen Heart — Fiat-Shamir Weak Transcript Forgery in Schnorr ZK Proofs |
| `C252` | `c252_rlwe_decryption_failure_reaction.py` | `pqc_lattice` | `model` | `self-built` | C252: Ring-LWE / NTRU Decryption-Failure Reaction Key-Recovery Attack |
| `C253` | `c253_ecdsa_ladderleak_hnp_lll.py` | `ecc_dlog` | `model` | `self-built` | C253: ECDSA LadderLeak — Sub-Byte (3-Bit MSB) Biased Nonce HNP Recovery |
| `C254` | `c254_frost_ros_concurrent_forgery.py` | `general` | `attack` | `self-built` | C254: Threshold Schnorr Concurrent-Session ROS Forgery vs. FROST Binding |
| `C255` | `c255_aes128_4round_square_attack.py` | `symmetric_hash` | `attack` | `library` | C255: AES-128 4-Round Square / Integral Key-Recovery Attack |
| `C256` | `c256_roca_primorial_factoring.py` | `rsa_factoring` | `model` | `self-built` | C256: ROCA (CVE-2017-15361) Primorial-Structured RSA Prime Factoring |
| `C257` | `c257_bls_rogue_key_aggregate_forgery.py` | `general` | `attack` | `self-built` | C257: BLS Aggregate Signature Rogue-Key Forgery vs. Proof-of-Possession (PoP) |
| `C258` | `c258_noisy_robot_bleichenbacher_oracle.py` | `rsa_factoring` | `model` | `self-built` | C258: Noise-Resilient Bleichenbacher / ROBOT Padding Oracle Attack |
| `C259` | `c259_smart_anomalous_ecdlp.py` | `general` | `model` | `self-built` | C259: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p) |
| `C260` | `c260_mov_supersingular_ecdlp.py` | `general` | `model` | `self-built` | C260: MOV / Low-Embedding-Degree Supersingular ECDLP Reduction |
| `C261` | `c261_mldsa_nonce_reuse_recovery.py` | `pqc_lattice` | `model` | `self-built` | C261: Dilithium / ML-DSA Masking-Nonce Reuse Secret-Key Recovery |
| `C262` | `c262_rfc6979_glitch_fault.py` | `hardware_faults` | `attack` | `self-built` | C262: RFC 6979 Deterministic Nonce Glitch Fault Injection vs. Hedged Signing |
| `C263` | `c263_lucky13_mte_block_oracle.py` | `general` | `model` | `self-built` | C263: TLS 1.2 Lucky13 MAC-then-Encrypt Block-Boundary Oracle vs. Encrypt-then-MAC |
| `C264` | `c264_rsa_small_crt_dp_gcd.py` | `rsa_factoring` | `model` | `self-built` | C264: RSA Small CRT Exponent (d_p) Factorization via Fermat-GCD Search |
| `C265` | `c265_zksnark_underconstrained_wrap.py` | `general` | `model` | `self-built` | C265: zk-SNARK Under-Constrained Arithmetic Circuit Modular Wrap-Around Forgery |
| `C266` | `c266_sponge_mac_state_continuation.py` | `symmetric_hash` | `attack` | `self-built` | C266: Unpadded Sponge-Hash MAC State-Continuation Forgery vs. Keyed BLAKE2b |
| `C267` | `c267_kzg_toxic_waste_forgery.py` | `general` | `model` | `self-built` | C267: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (tau) Forgery |
| `C268` | `c268_aes_gcm_gf2_128_root_recovery.py` | `symmetric_hash` | `model` | `self-built` | C268: AES-GCM Forbidden Attack — Exact GF(2^128) GHASH Key Recovery |
| `C269` | `c269_sphincs_fors_fts_degradation.py` | `general` | `model` | `self-built` | C269: SPHINCS+ / FORS Few-Time Signature (FTS) Multi-Signature Degradation |
| `C270` | `c270_ed25519_cofactor_malleability.py` | `ecc_dlog` | `attack` | `self-built` | C270: Ed25519 Cofactor (h = 8) Torsion-Component Signature Malleability |
| `C271` | `c271_chacha20_2round_diff.py` | `symmetric_hash` | `model` | `self-built` | C271: ChaCha20 Reduced-Round (2-Round) ARX Differential Distinguisher |
| `C272` | `c272_shamir_tompa_woll_cheating.py` | `symmetric_hash` | `model` | `self-built` | C272: Shamir Secret Sharing — Tompa-Woll Share-Modification Attack vs. Feldman VSS |
| `C273` | `c273_rsa_e3_bleichenbacher_suffix.py` | `rsa_factoring` | `attack` | `self-built` | C273: RSA e=3 Bleichenbacher'06 Cube-Root Signature Forgery with Trailing Garbage |
| `C274` | `c274_dh_subgroup_pohlig_crt.py` | `ecc_dlog` | `model` | `self-built` | C274: Diffie-Hellman Small-Subgroup Confinement + Pohlig-Hellman CRT Recovery |
| `C275` | `c275_curveball_cve_2020_0601.py` | `general` | `model` | `self-built` | C275: Curveball (CVE-2020-0601) — ECC Custom Generator Spoofing |
| `C276` | `c276_psychic_signatures_cve_2022_21449.py` | `general` | `attack` | `self-built` | C276: Psychic Signatures (CVE-2022-21449) — ECDSA (r=0, s=0) Bypass |
| `C277` | `c277_plonk_fiat_shamir_last_challenge.py` | `zk_verifiable` | `attack` | `self-built` | C277: Plonk / Halo2 Fiat-Shamir Missing-Commitment "Last-Challenge" Forgery |
| `C278` | `c278_ntru_odlyzko_mitm_sparse.py` | `pqc_lattice` | `model` | `self-built` | C278: NTRU / Lattice Meet-in-the-Middle (Odlyzko) Sparse Ternary Key Search |
| `C279` | `c279_aes_cbcr_arbitrary_forgery.py` | `symmetric_hash` | `attack` | `library` | C279: AES-CBC-R — Arbitrary Ciphertext Forgery via Padding Oracle |
| `C280` | `c280_ssh_terrapin_cve_2023_48795.py` | `protocols_mpc` | `model` | `self-built` | C280: SSH Terrapin (CVE-2023-48795) — Prefix-Truncation Sequence Manipulation |
| `C281` | `c281_rsa_partial_key_msb_d.py` | `rsa_factoring` | `model` | `self-built` | C281: RSA Partial Key Exposure — Recovering Private Exponent `d` from Top Half of `d` |
| `C282` | `c282_gg18_mta_range_proof_extraction.py` | `general` | `model` | `self-built` | C282: Threshold ECDSA (GG18/GG20) MtA Missing Paillier Range-Proof Key Extraction |
| `C283` | `c283_ckks_li_micciancio_key_recovery.py` | `pqc_lattice` | `model` | `self-built` | C283: FHE (CKKS) Approximate-Decryption Key Recovery (Li-Micciancio EUROCRYPT'21) |
| `C284` | `c284_minerva_cve_2019_1547.py` | `general` | `model` | `self-built` | C284: Minerva (CVE-2019-1547) — ECDSA Nonce Bit-Length Timing Side-Channel |
| `C285` | `c285_double_ratchet_skip_replay.py` | `protocols_mpc` | `attack` | `self-built` | C285: Signal Double Ratchet — Skipped-Message Key Exhaustion & Replay Desync |
| `C286` | `c286_noise_kci_impersonation.py` | `general` | `attack` | `self-built` | C286: Static-Static DH Key-Compromise Impersonation (KCI) vs. Noise IK / WireGuard |
| `C287` | `c287_tls13_0rtt_early_data_replay.py` | `protocols_mpc` | `attack` | `self-built` | C287: TLS 1.3 0-RTT Early-Data Replay Attack vs. Anti-Replay Strike Register |
| `C288` | `c288_uov_oil_subspace_linearization.py` | `pqc_lattice` | `model` | `self-built` | C288: Multivariate Quadratic (UOV) Oil-Space Linearization Attack |
| `C289` | `c289_mceliece_prange_isd.py` | `general` | `model` | `self-built` | C289: Code-Based Cryptography (McEliece) Prange Information-Set Decoding (ISD) |
| `C290` | `c290_ecvrf_cofactor_uniqueness.py` | `general` | `model` | `self-built` | C290: ECVRF Non-Unique Output Grinding via Cofactor Torsion vs. RFC 9381 |
| `C291` | `c291_poseidon_mimc_interpolation.py` | `general` | `model` | `self-built` | C291: Poseidon / MiMC Reduced-Round Algebraic Low-Degree Interpolation Attack |
| `C292` | `c292_falcon_gaussian_skew_recovery.py` | `pqc_lattice` | `model` | `self-built` | C292: Falcon / NTRU Discrete-Gaussian Sampler Skewness Side-Channel Key Recovery |
| `C293` | `c293_oprf_missing_dleq_tagging.py` | `general` | `model` | `self-built` | C293: OPRF / PrivacyPass Missing DLEQ Proof Key-Mismatch Tagging Attack |
| `C294` | `c294_crime_breach_compression_oracle.py` | `general` | `model` | `self-built` | C294: CRIME / BREACH Compression-Length Side-Channel Oracle |
| `C295` | `c295_paillier_evoting_ballot_stuffing.py` | `protocols_mpc` | `model` | `self-built` | C295: Homomorphic E-Voting (Paillier) Ballot-Stuffing via Missing 0/1 ZK Proof |
| `C296` | `c296_nonce_birthday_collision_bound.py` | `general` | `model` | `self-built` | C296: Random Nonce Birthday Collision Bound vs. Extended 192-Bit / Counter Nonces |
| `C297` | `c297_batch_verify_rogue_cancellation.py` | `general` | `attack` | `self-built` | C297: Schnorr / EdDSA Batch-Verification Rogue Cancellation (Missing Random Weights) |
| `C298` | `c298_blind_rsa_factor_reuse_link.py` | `rsa_factoring` | `model` | `self-built` | C298: Blind-RSA (RFC 9474) Unlinkability Break on Blinding-Factor Reuse |
| `C299` | `c299_sidh_torsion_aux.py` | `ecc_dlog` | `model` | `self-built` | C299: SIDH / Isogeny Torsion-Point Auxiliary-Information Attack (Castryck-Decru Model) |
| `C300` | `c300_tricentennial_milestone_gate.py` | `general` | `model` | `vector` | C300: Tricentennial Milestone Integrity & Coverage Gate (C1-C300) |
| `C301` | `c301_bip32_nonhardened_key_escalation.py` | `general` | `model` | `self-built` | C301: BIP-32 HD Wallet Non-Hardened Child Private-Key Escalation to Master Key |
| `C302` | `c302_pedersen_trapdoor_equivocation.py` | `protocols_mpc` | `model` | `self-built` | C302: Pedersen Commitment Binding Break via Known Discrete-Log Trapdoor |
| `C303` | `c303_jwe_invalid_curve_cve_2017_11424.py` | `ecc_dlog` | `model` | `self-built` | C303: JWE ECDH-ES Invalid-Curve Key Recovery (CVE-2017-11424) |
| `C304` | `c304_rainbow_table_vs_salted_scrypt.py` | `protocols_mpc` | `model` | `self-built` | C304: Unsalted Fast-Hash Rainbow-Table Precomputation vs. Salted Memory-Hard scrypt |
| `C305` | `c305_cross_chain_replay_eip155.py` | `general` | `model` | `library` | C305: Cross-Chain Transaction Signature Replay vs. EIP-155 Chain-ID Domain Binding |
| `C306` | `c306_aead_partitioning_oracle.py` | `symmetric_hash` | `model` | `self-built` | C306: AEAD Multi-Key Partitioning-Oracle Key Recovery (Len-Grubbs-Ristenpart'21) |
| `C307` | `c307_webauthn_rpid_relay.py` | `protocols_mpc` | `attack` | `library` | C307: WebAuthn / Passkey Missing `rpIdHash` & `origin` Phishing Relay Attack |
| `C308` | `c308_aes128_2r_structural_diff.py` | `symmetric_hash` | `attack` | `library` | C308: AES-128 2-Round Structural Zero-Difference (Impossible-Differential) Distinguisher |
| `C309` | `c309_rsa_crt_fault_unknown_msg.py` | `rsa_factoring` | `model` | `self-built` | C309: RSA-CRT Fault Attack with Unknown Message (s vs. Faulty s') |
| `C310` | `c310_musig1_ksum_vs_musig2.py` | `general` | `model` | `self-built` | C310: MuSig1 Two-Round Concurrent k-Sum Forgery vs. MuSig2 Nonce Binding |
| `C311` | `c311_mlkem_fips203_modulus_check.py` | `pqc_lattice` | `model` | `self-built` | C311: ML-KEM (FIPS 203) Encapsulation-Key Modulus-Overflow Validation Bypass |
| `C312` | `c312_merkle_leaf_node_confusion.py` | `symmetric_hash` | `attack` | `self-built` | C312: Merkle Tree Internal-Node / Leaf Domain-Confusion Second-Preimage Forgery |
| `C313` | `c313_elgamal_cca_blinding_oracle.py` | `ct_sidechannel` | `attack` | `self-built` | C313: ElGamal Multiplicative Homomorphism — IND-CCA2 Chosen-Ciphertext Oracle |
| `C314` | `c314_xmss_stateful_index_reuse.py` | `general` | `attack` | `self-built` | C314: XMSS / LMS Stateful Hash-Based Signature Index-Reuse WOTS+ Forgery |
| `C315` | `c315_oauth2_pkce_code_interception.py` | `protocols_mpc` | `model` | `self-built` | C315: OAuth 2.0 / OIDC Missing PKCE `code_verifier` Code-Interception Attack |
| `C316` | `c316_drown_cross_protocol_rsa.py` | `rsa_factoring` | `model` | `self-built` | C316: TLS 1.2 DROWN Cross-Protocol Shared-RSA-Key Oracle Decryption |
| `C317` | `c317_bulletproofs_zero_challenge.py` | `zk_verifiable` | `model` | `self-built` | C317: Bulletproofs / Inner-Product Argument Zero-Challenge Soundness Break |
| `C318` | `c318_noisy_manger_oaep_oracle.py` | `rsa_factoring` | `model` | `self-built` | C318: RSA-OAEP Manger's Attack with Noisy (>= B) Timing Oracle |
| `C319` | `c319_aead_stream_reorder_truncation.py` | `symmetric_hash` | `model` | `library` | C319: Streaming AEAD Chunk Reordering & Truncation vs. STREAM AAD Binding |
| `C320` | `c320_mldsa_norm_check_forgery.py` | `pqc_lattice` | `model` | `self-built` | C320: ML-DSA (Dilithium) Missing `\|\|z\|\|_inf < gamma_1 - beta` Norm-Check Forgery |
| `C321` | `c321_reflection_attack_role_sep.py` | `general` | `model` | `self-built` | C321: Symmetric Challenge-Response Reflection Attack vs. Role-Separated MAC |
| `C322` | `c322_pss_zero_constant_refresh.py` | `general` | `model` | `self-built` | C322: Proactive Secret Sharing (PSS) Missing Zero-Constant Refresh Check |
| `C323` | `c323_openpgp_efail_cfb_malleability.py` | `protocols_mpc` | `model` | `library` | C323: OpenPGP EFAIL (CVE-2017-17688) — CFB Malleability Without MDC Integrity |
| `C324` | `c324_quic_retry_token_forgery.py` | `protocols_mpc` | `model` | `library` | C324: QUIC Retry-Token Address-Validation Forgery vs. AEAD-Bound Token |
| `C325` | `c325_mls_treekem_confirmation_fork.py` | `protocols_mpc` | `model` | `self-built` | C325: MLS (RFC 9420) TreeKEM Epoch-Forking via Missing `confirmation_tag` Check |
| `C326` | `c326_aes128_related_key_1r.py` | `symmetric_hash` | `model` | `library` | C326: AES-128 1-Round Related-Key Cancellation vs. Full 10-Round Key Schedule |
| `C327` | `c327_rsa_pss_zero_salt_fault.py` | `rsa_factoring` | `model` | `self-built` | C327: RSA-PSS Zero-Salt Deterministic-EM CRT Fault vs. Randomized Salt (sLen=32) |
| `C328` | `c328_lagrange_duplicate_x_dos.py` | `general` | `model` | `self-built` | C328: Threshold Lagrange Interpolation Duplicate-x Zero-Division DoS |
| `C329` | `c329_lwe_cpa_bitflip_vs_fo_cca.py` | `pqc_lattice` | `model` | `self-built` | C329: Raw LWE / Kyber IND-CPA PKE Ciphertext Bit-Flipping vs. FO-CCA Transform |
| `C330` | `c330_enclave_attestation_replay.py` | `general` | `model` | `library` | C330: Hardware Enclave Remote-Attestation Quote Replay vs. Fresh Nonce Binding |
| `C331` | `c331_saml_xsw_signature_wrapping.py` | `general` | `attack` | `library` | C331: SAML XML Signature Wrapping (XSW) — Signed-Element Detachment Bypass |
| `C332` | `c332_dh_logjam_precomputation.py` | `ecc_dlog` | `model` | `self-built` | C332: Diffie-Hellman Logjam (CVE-2015-4000) — Shared-Prime Precomputation |
| `C333` | `c333_rsa_sign_decrypt_key_reuse.py` | `rsa_factoring` | `model` | `self-built` | C333: RSA Key Reuse Across Signing & Decryption — Blinding Decryption Oracle |
| `C334` | `c334_stark_fri_query_soundness.py` | `zk_verifiable` | `model` | `self-built` | C334: ZK-STARK / FRI Insufficient-Query Soundness Bypass vs. 40-Query Verification |
| `C335` | `c335_aead_counter_wrap_rekey.py` | `symmetric_hash` | `model` | `library` | C335: AEAD Transport 16-Bit Sequence-Counter Nonce Wrap-Around vs. Rekey Limit |
| `C336` | `c336_dkg_missing_complaint_bias.py` | `general` | `model` | `self-built` | C336: Threshold DKG Missing Complaint Phase — Share-Withholding Key Bias |
| `C337` | `c337_hqc_syndrome_timing_oracle.py` | `ct_sidechannel` | `model` | `self-built` | C337: Code-Based (HQC / McEliece) Early-Exit Syndrome-Weight Timing Oracle |
| `C338` | `c338_jwt_kid_path_traversal.py` | `rsa_factoring` | `model` | `self-built` | C338: JWT `kid` Path-Traversal Empty-Key (`/dev/null`) HMAC Forgery |
| `C339` | `c339_aead_tag_truncation_amp.py` | `symmetric_hash` | `model` | `self-built` | C339: AEAD Tag-Truncation Forgery Amplification (12-Bit Tag vs. 128-Bit Tag) |
| `C340` | `c340_ecdh_twist_confinement.py` | `ecc_dlog` | `model` | `self-built` | C340: x-Only ECDH Quadratic-Twist Confinement Attack vs. Twist-Secure Curve25519 |
| `C341` | `c341_iot_batch_gcd_shared_prime.py` | `rsa_factoring` | `model` | `self-built` | C341: Embedded IoT Shared-Entropy RSA Multi-Target Batch-GCD Recovery |
| `C342` | `c342_hkdf_low_entropy_pin_misuse.py` | `symmetric_hash` | `model` | `self-built` | C342: HKDF-Extract Low-Entropy PIN Misuse vs. Memory-Hard scrypt Pre-Stretching |
| `C343` | `c343_tls13_keyupdate_seq_reset.py` | `protocols_mpc` | `model` | `library` | C343: TLS 1.3 KeyUpdate Non-Atomic Sequence Reset Nonce Reuse vs. RFC 8446 |
| `C344` | `c344_groth16_proof_malleability.py` | `zk_verifiable` | `attack` | `self-built` | C344: Groth16 zk-SNARK Proof Malleability (Scalar Re-Randomization) vs. Nullifier |
| `C345` | `c345_ed25519_unclamped_identity_key.py` | `ecc_dlog` | `attack` | `self-built` | C345: Ed25519 / Schnorr Unclamped Zero/Order-Multiple Scalar Small-Subgroup Key |
| `C346` | `c346_merkle_ots_missing_adrs.py` | `symmetric_hash` | `model` | `self-built` | C346: Merkle Hash-Based OTS Missing Leaf-Index (`ADRS`) Binding Swap Attack |
| `C347` | `c347_dnssec_nsec_zone_walking.py` | `general` | `model` | `self-built` | C347: DNSSEC NSEC Cleartext Zone-Walking Enumeration vs. NSEC3 Salted Hashes |
| `C348` | `c348_bleichenbacher_si_narrowing.py` | `rsa_factoring` | `model` | `self-built` | C348: RSA-PKCS#1 v1.5 Bleichenbacher Adaptive `s_i` Interval-Narrowing Step |
| `C349` | `c349_handshake_transcript_downgrade.py` | `symmetric_hash` | `attack` | `library` | C349: TLS / SSH Cipher-Suite Downgrade via Missing Handshake Transcript Hash |
| `C350` | `c350_milestone_integrity_gate.py` | `general` | `model` | `vector` | C350: 350-Challenge Milestone Integrity & Coverage Gate (C1-C350) |
| `C351` | `c351_aes_xts_sector_swap_malleability.py` | `symmetric_hash` | `model` | `library` | C351: AES-XTS Disk-Encryption Tweak-Reuse Block-Swapping Malleability vs. AEAD |
| `C352` | `c352_threshold_partial_sig_sabotage.py` | `protocols_mpc` | `model` | `self-built` | C352: Threshold Schnorr Unverified Partial-Signature Sabotage vs. Per-Share Check |
| `C353` | `c353_lattice_sis_small_modulus_collision.py` | `pqc_lattice` | `model` | `self-built` | C353: Post-Quantum Lattice SIS (Short Integer Solution) Collision on Small Modulus |
| `C354` | `c354_jwt_jwk_header_injection.py` | `symmetric_hash` | `model` | `library` | C354: JWT Embedded `jwk` Header Self-Signed Key Injection (CVE-2018-0114) |
| `C355` | `c355_tls12_triple_handshake_ems.py` | `symmetric_hash` | `model` | `self-built` | C355: TLS 1.2 Triple-Handshake Session-Resumption Bind vs. Extended Master Secret |
| `C356` | `c356_bidirectional_aead_nonce_clash.py` | `symmetric_hash` | `model` | `library` | C356: Bidirectional AEAD Shared-Key Counter Nonce Clash vs. Directional HKDF |
| `C357` | `c357_rsa_d_to_pq_miller_rabin.py` | `rsa_factoring` | `model` | `self-built` | C357: RSA Factoring `(N, e, d) -> (p, q)` via Miller-Rabin Square-Root Extraction |
| `C358` | `c358_zk_pool_unvalidated_root.py` | `zk_verifiable` | `attack` | `self-built` | C358: ZK Privacy-Pool Unvalidated Merkle-Root Forgery vs. On-Chain Root History |
| `C359` | `c359_lwr_rounding_noise_recovery.py` | `general` | `model` | `self-built` | C359: Learning With Rounding (LWR / Saber) Insufficient Rounding-Noise Recovery |
| `C360` | `c360_ecdsa_public_only_nonce.py` | `ecc_dlog` | `model` | `self-built` | C360: ECDSA Public-Input-Only Nonce (`k = H(msg)`) Total Key Recovery vs. RFC 6979 |
| `C361` | `c361_aead_aad_omission_replay.py` | `symmetric_hash` | `model` | `library` | C361: AEAD Unauthenticated Associated-Data (AAD) Omission Cross-Tenant Replay |
| `C362` | `c362_tls_wildcard_rfc6125.py` | `protocols_mpc` | `model` | `self-built` | C362: TLS Hostname Wildcard Verification Bypass vs. RFC 6125 Single-Label Check |
| `C363` | `c363_kerberos_asrep_roasting.py` | `protocols_mpc` | `attack` | `self-built` | C363: Kerberos AS-REP Roasting (Pre-Auth Disabled) vs. Pre-Auth + High-Entropy Key |
| `C364` | `c364_rsa_oaep_label_confusion.py` | `rsa_factoring` | `model` | `self-built` | C364: RSA-OAEP Ignored Label (`lHash`) Cross-Context Ciphertext Confusion |
| `C365` | `c365_vm_fork_prng_ecdsa_reuse.py` | `ecc_dlog` | `model` | `self-built` | C365: Forked-VM PRNG State Reuse — Cross-Process ECDSA Nonce Collision |
| `C366` | `c366_range_proof_missing_lower_bound.py` | `general` | `model` | `self-built` | C366: Range-Proof Missing Lower-Bound (`val >= 0`) Negative-Transfer Forgery |
| `C367` | `c367_mlkem_cbd_noise_bias.py` | `pqc_lattice` | `model` | `self-built` | C367: ML-KEM (Kyber) Biased Noise Sampler Distinguisher vs. Centered Binomial CBD_2 |
| `C368` | `c368_aes_gcm_forged_tag_from_h.py` | `symmetric_hash` | `model` | `self-built` | C368: AES-GCM Arbitrary Tag Forgery After Nonce-Reuse GHASH Key (`H`) Recovery |
| `C369` | `c369_x509_basic_constraints_ca_false.py` | `protocols_mpc` | `attack` | `library` | C369: X.509 Certificate Chain `BasicConstraints(CA:FALSE)` Leaf-as-CA Bypass |
| `C370` | `c370_lamport_ots_complement_extraction.py` | `general` | `attack` | `self-built` | C370: Lamport OTS Chosen-Message 2-Signature Complete Private-Key Extraction |
| `C371` | `c371_aes_cbc_zero_iv_prefix_leak.py` | `symmetric_hash` | `model` | `library` | C371: AES-CBC Static Zero-IV Multi-Message Prefix Equality Leak |
| `C372` | `c372_rsa_imbalanced_prime_rho.py` | `rsa_factoring` | `model` | `self-built` | C372: Imbalanced RSA Primes (`p << q`) Fast Pollard-Rho Factoring Exposure |
| `C373` | `c373_ed25519_noncanonical_r_encoding.py` | `ecc_dlog` | `attack` | `self-built` | C373: Ed25519 / Schnorr Non-Canonical Field Encoding (`x + p`) Malleability |
| `C374` | `c374_wesolowski_vdf_prover_prime.py` | `general` | `model` | `self-built` | C374: Wesolowski VDF Missing Fiat-Shamir Prime Check — Prover-Chosen `l` Forgery |
| `C375` | `c375_ring_lwe_cyclic_eval_leak.py` | `pqc_lattice` | `model` | `self-built` | C375: Ring-LWE Cyclic (`X^n - 1`) vs. Negacyclic (`X^n + 1`) Evaluation Leak |
| `C376` | `c376_ecb_cookie_block_splicing.py` | `symmetric_hash` | `model` | `library` | C376: Unauthenticated AES-ECB Session-Cookie Block-Splicing Privilege Escalation |
| `C377` | `c377_multisig_duplicate_signer_quorum.py` | `general` | `model` | `library` | C377: Multisig / Threshold Quorum Duplicate-Signer Bypass vs. Unique-Signer Set |
| `C378` | `c378_merkle_unpinned_root_forgery.py` | `symmetric_hash` | `model` | `self-built` | C378: Merkle Inclusion Proof Unpinned Self-Signed Root Forgery vs. Pinned Root |
| `C379` | `c379_aead_multimsg_crib_drag.py` | `symmetric_hash` | `model` | `library` | C379: Multi-Message AEAD Nonce-Reuse Keystream Crib-Dragging Recovery |
| `C380` | `c380_rsa_pkcs1_short_ps_check.py` | `pqc_lattice` | `attack` | `self-built` | C380: RSA-PKCS#1 v1.5 Missing Minimum Padding-Length Check (`len(PS) >= 8`) |
| `C381` | `c381_mldsa_missing_ctilde_check.py` | `pqc_lattice` | `attack` | `self-built` | C381: ML-DSA (Dilithium) Missing `c_tilde` Challenge-Hash Recomputation Forgery |
| `C382` | `c382_groth16_public_input_aliasing.py` | `zk_verifiable` | `model` | `self-built` | C382: Groth16 / zk-SNARK Public-Input Field Aliasing (`x + P_BN254`) Double-Spend |
| `C383` | `c383_tls_static_stekey_fs_break.py` | `protocols_mpc` | `model` | `library` | C383: TLS Session-Ticket Static Encryption Key (`STEKey`) Forward-Secrecy Break |
| `C384` | `c384_hmac_long_key_equivalence.py` | `symmetric_hash` | `model` | `self-built` | C384: HMAC-SHA256 Long-Key (`len(K) > 64`) Equivalence to `SHA256(K)` (RFC 2104) |
| `C385` | `c385_cached_ephemeral_dh_leak.py` | `ecc_dlog` | `model` | `self-built` | C385: Cached Server Ephemeral DH Key Compromise vs. True Per-Session Ephemeral |
| `C386` | `c386_shamir_degenerate_zero_slope.py` | `symmetric_hash` | `model` | `self-built` | C386: Shamir Secret Sharing Degenerate Zero-Slope Polynomial (`a_1 = 0`) Leak |
| `C387` | `c387_export_key_truncation_bruteforce.py` | `general` | `model` | `library` | C387: Export-Grade Symmetric Key-Length Truncation (12-Bit Key vs. 128-Bit AES) |
| `C388` | `c388_rsa_common_modulus_bezout.py` | `rsa_factoring` | `model` | `self-built` | C388: RSA Multi-Recipient Common-Modulus Bezout Recovery (`gcd(e_1, e_2) = 1`) |
| `C389` | `c389_ntru_noninvertible_f_ntt.py` | `pqc_lattice` | `model` | `self-built` | C389: NTRU / Falcon Non-Invertible Secret Polynomial `f` NTT-Zero Fault |
| `C390` | `c390_zk_public_nullifier_linkability.py` | `zk_verifiable` | `attack` | `self-built` | C390: ZK Privacy-Pool Public-Only Nullifier Linkability vs. Secret-Bound Nullifier |
| `C391` | `c391_truncated_kdf_key_collision.py` | `symmetric_hash` | `model` | `self-built` | C391: Truncated KDF Output Multi-User Key Collision vs. Full 256-Bit HKDF |
| `C392` | `c392_schnorr_identity_point_bypass.py` | `ecc_dlog` | `attack` | `self-built` | C392: Schnorr / EdDSA Missing Identity-Point Rejection (`R = O`, `pk = O`, `s = 0`) |
| `C393` | `c393_ct_sct_unpinned_log_forgery.py` | `ct_sidechannel` | `model` | `library` | C393: Certificate Transparency (CT) Missing Pinned Log-Key SCT Forgery |
| `C394` | `c394_wots_missing_checksum_forgery.py` | `pqc_lattice` | `model` | `self-built` | C394: WOTS+ Missing Checksum-Chain Verification — Forward-Hash Forgery |
| `C395` | `c395_elgamal_small_subgroup_confinement.py` | `protocols_mpc` | `model` | `self-built` | C395: ElGamal / DH Small-Subgroup Confinement & CRT Key Recovery |
| `C396` | `c396_aes_gcm_siv_polyval_key_reuse_forgery.py` | `symmetric_hash` | `model` | `self-built` | C396: AES-GCM-SIV / POLYVAL Auth-Key Reuse Forgery |
| `C397` | `c397_bls_rogue_key_pop_missing.py` | `general` | `model` | `self-built` | C397: BLS Aggregate / Multi-Signature Rogue-Key Attack |
| `C398` | `c398_shamir_unverified_share_cheating.py` | `symmetric_hash` | `model` | `self-built` | C398: Shamir Secret Sharing Tompa-Woll Cheater Attack & Feldman VSS Fix |
| `C399` | `c399_kyber_fo_implicit_rejection_oracle.py` | `pqc_lattice` | `model` | `self-built` | C399: ML-KEM / Kyber FO Explicit-Rejection Decapsulation Oracle |
| `C400` | `c400_quadricentennial_milestone_gate.py` | `general` | `model` | `vector` | C400: Quadricentennial Milestone Integrity & Coverage Gate (C1-C400) |
| `C401` | `c401_plonk_fiat_shamir_missing_public_inputs.py` | `zk_verifiable` | `model` | `self-built` | C401: PLONK / SNARK Fiat-Shamir Missing Public-Input Binding (Frozen Heart) |
| `C402` | `c402_hkdf_expand_info_ambiguity_confusion.py` | `symmetric_hash` | `model` | `self-built` | C402: HKDF-Expand `info` Concatenation Ambiguity & Cross-Context Key Confusion |
| `C403` | `c403_siphash_key_recovery_short_rounds.py` | `pqc_lattice` | `model` | `self-built` | C403: Reduced-Round SipHash (c=1, d=0) Differential Bias & HashDoS Fix |
| `C404` | `c404_format_preserving_ff1_small_domain_cycle.py` | `general` | `model` | `self-built` | C404: Format-Preserving Encryption (FF1/Feistel) Small-Domain Codebook Attack |
| `C405` | `c405_opaque_pake_unmasked_oprf_offline_dict.py` | `protocols_mpc` | `attack` | `self-built` | C405: OPAQUE / OPRF Unblinded Client Offline Dictionary & Linkability |
| `C406` | `c406_vrf_ecvrf_nonunique_cofactor_grinding.py` | `general` | `model` | `self-built` | C406: ECVRF Non-Unique Output Grinding via Low-Order Torsion Point |
| `C407` | `c407_noise_protocol_rekey_nonce_wraparound.py` | `general` | `model` | `self-built` | C407: Noise Protocol Nonce-Counter Wraparound Keystream Reuse |
| `C408` | `c408_argon2_zero_salt_lane_collision.py` | `general` | `attack` | `self-built` | C408: Memory-Hard KDF Static-Salt & Low-Cost TMTO Precomputation Attack |
| `C409` | `c409_mls_treekem_stale_leaf_key_reuse.py` | `protocols_mpc` | `model` | `self-built` | C409: MLS (RFC 9420) TreeKEM Stale-Path Removal & PCS Bypass |
| `C410` | `c410_threshold_ecdsa_gg18_missing_paillier_range_proof.py` | `ecc_dlog` | `model` | `self-built` | C410: Threshold ECDSA (GG18 / BitForge-Style) Missing Paillier MtA Range Proof |
| `C411` | `c411_ckks_fhe_li_micciancio_key_recovery.py` | `pqc_lattice` | `model` | `self-built` | C411: CKKS Approximate FHE Key Recovery (Li-Micciancio Attack) |
| `C412` | `c412_signal_x3dh_missing_opk_replay.py` | `ecc_dlog` | `model` | `self-built` | C412: Signal X3DH Missing One-Time Prekey (OPK) Handshake Replay |
| `C413` | `c413_bulletproofs_unconstrained_bit_decomposition.py` | `zk_verifiable` | `model` | `self-built` | C413: Bulletproofs Unconstrained Bit-Decomposition Infinite-Mint Bug |
| `C414` | `c414_frost_threshold_schnorr_drijvers_parallel.py` | `ecc_dlog` | `model` | `self-built` | C414: FROST / MuSig1 Parallel-Session Nonce-Linearity Forgery |
| `C415` | `c415_poseidon_sponge_capacity_overwrite_collision.py` | `general` | `model` | `self-built` | C415: ZK-Friendly Sponge (Poseidon-Style) Capacity-Lane Overwrite Collision |
| `C416` | `c416_blind_rsa_unblinded_factor_oracle_forgery.py` | `rsa_factoring` | `model` | `self-built` | C416: Blind RSA Homomorphic Multiplicative Forgery vs. RFC 9474 RSABSSA |
| `C417` | `c417_aes_ocb2_minimal_block_forgery.py` | `symmetric_hash` | `model` | `self-built` | C417: AES-OCB2 Minimal-Block Forgery (Inoue-Minematsu Attack) |
| `C418` | `c418_verifiable_delay_function_pietrzak_soundness_bug.py` | `protocols_mpc` | `model` | `self-built` | C418: Pietrzak VDF Halving Proof Missing Midpoint Binding |
| `C419` | `c419_chacha20_poly1305_invisible_salamanders.py` | `symmetric_hash` | `model` | `self-built` | C419: AEAD Key-Committing Failure ("Invisible Salamanders") |
| `C420` | `c420_falcon_ggh_parallelepiped_signature_leak.py` | `pqc_lattice` | `model` | `self-built` | C420: GGH / NTRUSign Parallelepiped Signature Transcript Leak (Nguyen-Regev) |
| `C421` | `c421_ring_signature_missing_key_image_double_spend.py` | `protocols_mpc` | `model` | `self-built` | C421: Linkable Ring Signature (Monero-Style) Torsion Key-Image Double-Spend |
| `C422` | `c422_psi_ecdh_malicious_client_set_probing.py` | `ecc_dlog` | `model` | `self-built` | C422: ECDH-PSI Static-Key Membership Probing Attack |
| `C423` | `c423_bike_qc_mdpc_decoding_failure_gjs_oracle.py` | `general` | `model` | `self-built` | C423: BIKE / QC-MDPC Decoding-Failure Oracle (GJS Distance-Spectrum Attack) |
| `C424` | `c424_hpke_export_empty_context_cross_protocol.py` | `protocols_mpc` | `model` | `self-built` | C424: HPKE (RFC 9180) Unbound Exporter Context Cross-Protocol Replay |
| `C425` | `c425_webauthn_fido2_missing_rp_id_hash_phishing.py` | `protocols_mpc` | `model` | `self-built` | C425: WebAuthn / FIDO2 Missing `rpIdHash` Verification Phishing |
| `C426` | `c426_ot_chou_orlandi_missing_sender_check.py` | `protocols_mpc` | `model` | `self-built` | C426: Chou-Orlandi Simplest OT Missing Receiver Point Validation |
| `C427` | `c427_kzg_missing_trusted_setup_tau_leak.py` | `general` | `model` | `self-built` | C427: KZG Polynomial Commitment Toxic-Waste Tau Trapdoor Forgery |
| `C428` | `c428_tpm_ek_ak_missing_aik_quote_nonce_replay.py` | `general` | `model` | `self-built` | C428: TPM 2.0 Remote Attestation Quote Missing Nonce Replay |
| `C429` | `c429_uov_multivariate_oil_subspace_linear_leak.py` | `pqc_lattice` | `model` | `self-built` | C429: Balanced Oil & Vinegar (OV) Kipnis-Shamir Oil-Subspace Leak |
| `C430` | `c430_sse_deterministic_trapdoor_frequency_inference.py` | `general` | `model` | `self-built` | C430: Searchable Symmetric Encryption (SSE) Frequency-Analysis Leakage |
| `C431` | `c431_ssh_terrapin_prefix_truncation_cve_2023_48795.py` | `protocols_mpc` | `model` | `self-built` | C431: SSH Terrapin (CVE-2023-48795) Sequence-Number Prefix Truncation |
| `C432` | `c432_paillier_threshold_missing_zero_share_check.py` | `symmetric_hash` | `model` | `self-built` | C432: Threshold Paillier Missing Partial-Decryption ZK Proof |
| `C433` | `c433_spake2_missing_identity_transcript_ukc.py` | `general` | `model` | `self-built` | C433: SPAKE2 PAKE Missing Identity Transcript Binding (UKS / Reflection) |
| `C434` | `c434_eddsa_batch_verify_small_weight_cancellation.py` | `general` | `model` | `self-built` | C434: EdDSA / Schnorr Batch Verification Missing Random Weights |
| `C435` | `c435_ct_barrett_kyber_mod_reduce.py` | `ct_sidechannel` | `model` | `library` | C435: Constant-Time C++20 Kyber/ML-KEM Barrett Reduction (q=3329) |
| `C436` | `c436_ct_secure_zeroize_dead_store.py` | `ct_sidechannel` | `model` | `library` | C436: Compiler-Safe C++20 Secure Zeroization Kernel (Anti-DSE) |
| `C437` | `c437_ct_select_u64_cmov_mask.py` | `ct_sidechannel` | `model` | `library` | C437: Branchless C++20 Constant-Time 64-bit Comparators & Clamping |
| `C438` | `c438_ct_poly_ntt_butterfly_kyber.py` | `ct_sidechannel` | `model` | `library` | C438: Constant-Time C++20 Kyber/ML-KEM NTT Butterfly Kernel |
| `C439` | `c439_verkle_tree_ipa_missing_domain_sep.py` | `general` | `model` | `self-built` | C439: Verkle Tree / IPA Inner-Product Argument Missing Domain Separation |
| `C440` | `c440_cose_cbor_duplicate_map_key_bypass.py` | `protocols_mpc` | `model` | `self-built` | C440: COSE / CBOR (RFC 9052) Duplicate Map-Key Header Smuggling |
| `C441` | `c441_wireguard_cookie_reply_mac1_dos_bypass.py` | `symmetric_hash` | `attack` | `self-built` | C441: WireGuard-Style DoS Cookie Reply Missing `mac1` / Stateless Cookie |
| `C442` | `c442_acorn_ascon_nonce_misuse_state_recovery.py` | `general` | `model` | `self-built` | C442: Ascon / Duplex-Sponge AEAD Nonce-Reuse Keystream Leak |
| `C443` | `c443_ct_dilithium_mod_reduce.py` | `ct_sidechannel` | `model` | `library` | C443: Constant-Time C++20 Dilithium/ML-DSA Modular Reduction (q=8380417) |
| `C444` | `c444_ct_gf256_aes_mul.py` | `ct_sidechannel` | `model` | `library` | C444: Constant-Time C++20 Table-Free AES GF(2^8) Multiplication |
| `C445` | `c445_ct_chacha20_quarter_round.py` | `ct_sidechannel` | `model` | `library` | C445: Constant-Time C++20 ChaCha20 ARX Quarter-Round (RFC 8439) |
| `C446` | `c446_ct_asm_expanded_symbol_gate.py` | `ct_sidechannel` | `model` | `self-built` | C446: Expanded C++20 Constant-Time Assembly Gate (21 Scalar Symbols, 0 jcc) |
| `C447` | `c447_shamir_zero_x_coordinate_secret_leak.py` | `symmetric_hash` | `model` | `self-built` | C447: Shamir / Feldman VSS Zero-Coordinate (`x = 0`) Secret Leak |
| `C448` | `c448_saml_xml_signature_wrapping_xsw.py` | `general` | `model` | `self-built` | C448: SAML / XML-DSig Signature Wrapping (XSW) Reference-ID Confusion |
| `C449` | `c449_double_ratchet_skipped_key_dos.py` | `protocols_mpc` | `model` | `self-built` | C449: Signal Double Ratchet Skipped-Message-Key DoS |
| `C450` | `c450_kerberos_asrep_roasting_preauth_disabled.py` | `protocols_mpc` | `model` | `self-built` | C450: Kerberos AS-REP Roasting (`DONT_REQUIRE_PREAUTH`) Offline Cracking |
| `C451` | `c451_ct_x25519_scalar_clamp.py` | `ct_sidechannel` | `model` | `library` | C451: Constant-Time C++20 X25519 Scalar Clamping (RFC 7748) |
| `C452` | `c452_ct_cmov_bytes_mask.py` | `ct_sidechannel` | `model` | `library` | C452: Constant-Time C++20 Conditional Byte-Array Copy (`c_ct_cmov_bytes`) |
| `C453` | `c453_ct_parity_u64_branchless.py` | `ct_sidechannel` | `model` | `library` | C453: Constant-Time C++20 64-bit Parity (`c_ct_parity_u64`) |
| `C454` | `c454_ct_abs_i64_branchless.py` | `ct_sidechannel` | `model` | `library` | C454: Constant-Time C++20 Signed 64-bit `abs` (`c_ct_abs_i64`) |
| `C455` | `c455_dnssec_nsec_zone_walking.py` | `general` | `model` | `self-built` | C455: DNSSEC `NSEC` Zone-Walking Enumeration vs. `NSEC3` Salted Hashing |
| `C456` | `c456_oauth2_pkce_downgrade_bypass.py` | `protocols_mpc` | `model` | `self-built` | C456: OAuth 2.0 PKCE `plain` Downgrade & Missing Verifier Bypass |
| `C457` | `c457_bip32_nonhardened_parent_key_recovery.py` | `general` | `model` | `self-built` | C457: BIP-32 HD Wallet Non-Hardened Child-to-Parent Key Recovery |
| `C458` | `c458_acme_http01_missing_key_auth_thumbprint.py` | `general` | `model` | `self-built` | C458: ACME (RFC 8555) HTTP-01 Missing JWK Thumbprint Binding |
| `C459` | `c459_ct_sha256_round_step.py` | `ct_sidechannel` | `model` | `library` | C459: Constant-Time C++20 FIPS 180-4 SHA-256 Round Step |
| `C460` | `c460_ct_keccak_chi_row.py` | `ct_sidechannel` | `model` | `library` | C460: Constant-Time C++20 Keccak-f[1600] Chi Nonlinear Row Step |
| `C461` | `c461_ct_bitrev_bswap64.py` | `ct_sidechannel` | `model` | `library` | C461: Constant-Time C++20 64-bit Bit-Reversal (`c_ct_bitrev64`) |
| `C462` | `c462_ct_cneg_mod64.py` | `ct_sidechannel` | `model` | `library` | C462: Constant-Time C++20 Conditional Modular Negation (`c_ct_cneg_mod64`) |
| `C463` | `c463_lagrange_duplicate_index_zero_div.py` | `general` | `model` | `self-built` | C463: Threshold Lagrange Duplicate-Index Collapse / DoS |
| `C464` | `c464_age_stanza_file_key_reuse_cross_file.py` | `general` | `model` | `self-built` | C464: Hybrid File-Encryption (`age`-Style) File-Key Reuse |
| `C465` | `c465_webauthn_signcount_rollback_clone.py` | `protocols_mpc` | `model` | `self-built` | C465: WebAuthn / Passkey Clone-Detector `signCount` Rollback |
| `C466` | `c466_ntlm_relay_missing_mic_channel_binding.py` | `general` | `model` | `self-built` | C466: NTLM Relay Without TLS Channel-Binding Token (CBT) / MIC |
| `C467` | `c467_smart_anomalous_curve_padic_dlog.py` | `ecc_dlog` | `model` | `self-built` | C467: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p) |
| `C468` | `c468_merkle_hellman_knapsack_lll_recovery.py` | `symmetric_hash` | `model` | `self-built` | C468: Merkle-Hellman Superincreasing Knapsack Trapdoor Break |
| `C469` | `c469_rsa_boneh_glenn_partial_key_exposure_lsb.py` | `rsa_factoring` | `model` | `self-built` | C469: RSA Partial Key Exposure (Known LSBs of `d` Recover `p, q`) |
| `C470` | `c470_ecdsa_polynonce_quadratic_relation_recovery.py` | `ecc_dlog` | `model` | `self-built` | C470: ECDSA Polynonce / Affine Nonce Recurrence Key Recovery |
| `C471` | `c471_aes_impossible_differential_4round_distinguisher.py` | `symmetric_hash` | `model` | `library` | C471: 4-Round AES Impossible Differential Distinguisher |
| `C472` | `c472_salsa20_differential_bias_3round_distinguisher.py` | `symmetric_hash` | `model` | `self-built` | C472: Reduced-Round Salsa20/2 Differential Bias Distinguisher |
| `C473` | `c473_rsa_wiener_large_e_continued_fractions.py` | `rsa_factoring` | `model` | `self-built` | C473: RSA 2048-bit Small-d Continued-Fraction Factoring (Wiener) |
| `C474` | `c474_pedersen_commitment_discrete_log_trapdoor_break.py` | `protocols_mpc` | `model` | `self-built` | C474: Pedersen Commitment Known-Trapdoor (log_g h) Binding Break |
| `C475` | `c475_pollard_kangaroo_bounded_dlog.py` | `rsa_factoring` | `model` | `self-built` | C475: Pollard's Kangaroo (Lambda) Bounded-Range Discrete Logarithm |
| `C476` | `c476_babystep_giantstep_ecdlp_small_subgroup.py` | `general` | `model` | `self-built` | C476: Shanks Baby-Step Giant-Step (BSGS) Exact ECDLP Solver |
| `C477` | `c477_williams_p_plus_1_lucas_factoring.py` | `rsa_factoring` | `model` | `self-built` | C477: Williams' p+1 Factoring via Lucas Sequences |
| `C478` | `c478_berlekamp_massey_lfsr_keystream_recovery.py` | `general` | `model` | `self-built` | C478: Berlekamp-Massey Exact LFSR Synthesis & Keystream Prediction |
| `C479` | `c479_rc4_fluhrer_mantin_shamir_key_bias.py` | `symmetric_hash` | `model` | `self-built` | C479: RC4 Mantin-Shamir Second-Byte Bias Distinguisher (P(Z_2=0) ~ 2/256) |
| `C480` | `c480_elgamal_malleable_ciphertext_homomorphism.py` | `protocols_mpc` | `model` | `self-built` | C480: ElGamal Multiplicative Ciphertext Malleability & CCA Decryption |
| `C481` | `c481_rsa_rabin_chosen_ciphertext_root_factoring.py` | `rsa_factoring` | `model` | `self-built` | C481: Rabin Cryptosystem Chosen-Ciphertext Square-Root Factoring |
| `C482` | `c482_ecdsa_lattice_biased_msb_hnp_2d.py` | `pqc_lattice` | `model` | `self-built` | C482: ECDSA Hidden Number Problem (HNP) 2D Gauss Lattice Reduction |
| `C483` | `c483_ecdsa_psychic_signature_zero_r_cve_2022_21449.py` | `ecc_dlog` | `model` | `self-built` | C483: Java "Psychic Signatures" (CVE-2022-21449) — Forging ANY ECDSA Signature with (0, 0) |
| `C484` | `c484_rsa_bleichenbacher_06_cube_root_forge.py` | `rsa_factoring` | `model` | `self-built` | C484: Bleichenbacher '06 — Forging RSA-2048 Signatures with Just a Cube Root |
| `C485` | `c485_crime_breach_compression_oracle_secret_recovery.py` | `general` | `model` | `self-built` | C485: CRIME / BREACH — Decrypting AES-256-GCM Traffic Using ONLY Ciphertext Length |
| `C486` | `c486_dsks_ecdsa_public_key_recovery_claim.py` | `ecc_dlog` | `model` | `self-built` | C486: Duplicate-Signature Key Selection (DSKS) — Stealing Ownership of an ECDSA Signature |
| `C487` | `c487_merkle_damgard_herding_nostradamus.py` | `symmetric_hash` | `model` | `self-built` | C487: Kelsey-Kohno "Nostradamus / Herding" Attack — Predicting the Future with a Hash |
| `C488` | `c488_polyglot_collision_dual_execution_branch.py` | `protocols_mpc` | `model` | `self-built` | C488: Polyglot Hash Collision — Two Opposite Payloads with the EXACT Same Digest |
| `C489` | `c489_shamir_blind_homomorphic_secret_mutation.py` | `symmetric_hash` | `model` | `self-built` | C489: Shamir Secret Sharing Blind Homomorphic Secret Mutation |
| `C490` | `c490_quantum_grover_amplitude_amplification_sqrt_search.py` | `pqc_lattice` | `model` | `self-built` | C490: Grover's Quantum Search — Finding a 10-bit Key in 25 Queries (>99.9% Success) |
| `C491` | `c491_aes_ecb_penguin_structural_leak.py` | `symmetric_hash` | `attack` | `self-built` | C491: The "ECB Penguin" — Seeing a Secret 2D Pattern Through Unbroken AES-256 |
| `C492` | `c492_rsa_parity_lsb_binary_search_decrypt.py` | `rsa_factoring` | `model` | `self-built` | C492: Decrypting RSA Using ONLY a 1-Bit "Is Plaintext Even or Odd?" Oracle |
| `C493` | `c493_joux_multicollision_2k_collisions_in_k_steps.py` | `general` | `model` | `self-built` | C493: Joux's Multicollision — 2^16 = 65,536 Colliding Messages for the Cost of 16 Collisions |
| `C494` | `c494_sha1_shambles_chosen_prefix_cert_collision.py` | `symmetric_hash` | `model` | `self-built` | C494: Chosen-Prefix Certificate Collision with Predictable CA Serial Numbers |
| `C495` | `c495_aes_gcm_short_tag_truncation_forgery.py` | `pqc_lattice` | `model` | `self-built` | C495: Truncated AES-GCM Tag Forgery (Ferguson's Attack Principle) |
| `C496` | `c496_ecdh_twist_security_invalid_curve_leak.py` | `ecc_dlog` | `model` | `self-built` | C496: Extracting an ECC Private Key Using Points NOT on the Curve (Quadratic Twist) |
| `C497` | `c497_bellcore_single_bit_fault_factors_rsa.py` | `rsa_factoring` | `model` | `self-built` | C497: Flipping ONE Single Bit in RAM Factors a Full RSA Key (Bellcore CRT Fault) |
| `C498` | `c498_zip_crc32_known_plaintext_key_recovery.py` | `general` | `model` | `self-built` | C498: Legacy PKZIP Known-Plaintext 96-bit Key-State Inversion |
| `C499` | `c499_rsa_coppersmith_franklin_reiter_affine_gcd.py` | `rsa_factoring` | `model` | `self-built` | C499: Franklin-Reiter Related-Message RSA Recovery via Polynomial GCD |
| `C500` | `c500_quincentennial_milestone_gate.py` | `general` | `model` | `vector` | C500: Quincentennial Milestone Integrity & Coverage Gate (C1-C500) |
| `C501` | `c501_fhe_bgv_noise_flooding_overflow_wrap.py` | `pqc_lattice` | `model` | `self-built` | C501: BGV/BFV FHE Noise-Budget Overflow Wraparound Decryption Corruption |
| `C502` | `c502_zk_snark_underconstrained_iszero_gadget.py` | `zk_verifiable` | `model` | `self-built` | C502: ZK-SNARK Underconstrained IsZero Gadget Witness Forgery |
| `C503` | `c503_zk_stark_fri_low_degree_grinding_weak_pow.py` | `zk_verifiable` | `model` | `self-built` | C503: STARK FRI Low-Degree Proof Grinding Without PoW Nonce |
| `C504` | `c504_pairing_bls12_381_subgroup_check_missing.py` | `general` | `model` | `self-built` | C504: Pairing-Based BLS12-381 Missing G2 Subgroup Check Forgery |
| `C505` | `c505_ecdsa_sighash_single_bug_bitcoin_zero_hash.py` | `ecc_dlog` | `model` | `self-built` | C505: Bitcoin SIGHASH_SINGLE Out-of-Range Index Hash=1 Bug |
| `C506` | `c506_rsa_roca_coppersmith_primorial_fingerprint.py` | `rsa_factoring` | `attack` | `library` | C506: ROCA (CVE-2017-15361) Infineon Primorial Prime Fingerprinting |
| `C507` | `c507_aes_cbc_lucky13_mac_then_encrypt_timing.py` | `ct_sidechannel` | `model` | `self-built` | C507: Lucky13 MAC-then-Encrypt Padding-Length Compression-Block Timing |
| `C508` | `c508_tls_drown_sslv2_bleichenbacher_cross_protocol.py` | `rsa_factoring` | `model` | `self-built` | C508: DROWN Cross-Protocol SSLv2 Bleichenbacher Key Reuse Attack |
| `C509` | `c509_tls_logjam_512bit_export_dh_downgrade.py` | `ecc_dlog` | `model` | `self-built` | C509: Logjam (CVE-2015-4000) Export DH Downgrade & Small-Prime DLOG Recovery |
| `C510` | `c510_tls_freak_export_rsa_512_factoring.py` | `rsa_factoring` | `model` | `self-built` | C510: FREAK (CVE-2015-0204) Export RSA Downgrade & Ephemeral Key Factoring |
| `C511` | `c511_jwt_kid_sql_injection_key_confusion.py` | `symmetric_hash` | `model` | `self-built` | C511: JWT `kid` Header Path-Traversal / SQLi Key Confusion |
| `C512` | `c512_jwt_jku_untrusted_jwks_ssrf_forgery.py` | `pqc_lattice` | `attack` | `library` | C512: JWT `jku` Untrusted JWKS SSRF & RS256 Key-Substitution Forgery |
| `C513` | `c513_pgp_efail_cfb_malleability_exfiltration.py` | `general` | `attack` | `library` | C513: EFAIL OpenPGP CFB Gadget Malleability Exfiltration |
| `C514` | `c514_ssh_cbc_plaintext_recovery_cpni_2008.py` | `symmetric_hash` | `model` | `self-built` | C514: SSH-CBC Plaintext Recovery via Encrypted Packet-Length Oracle (CPNI-2008) |
| `C515` | `c515_hmac_truncated_1byte_timing_oracle.py` | `ct_sidechannel` | `attack` | `self-built` | C515: 8-Bit Truncated MAC Online Forgery (1/256 Success) |
| `C516` | `c516_x509_null_byte_cn_spoofing_moxie.py` | `protocols_mpc` | `model` | `self-built` | C516: X.509 Null-Byte CommonName Spoofing (`bank.com .evil.com`) |
| `C517` | `c517_ecdsa_minerva_bitlength_timing_hnp.py` | `ct_sidechannel` | `attack` | `library` | C517: Minerva (CVE-2019-1547) ECDSA Nonce Bit-Length Timing HNP |
| `C518` | `c518_tpm_fail_ecdsa_timing_leak.py` | `ct_sidechannel` | `model` | `self-built` | C518: TPM-Fail (CVE-2019-16863) Leading-Zero Nonce Timing Side-Channel |
| `C519` | `c519_kyber_slash_division_timing_oracle.py` | `ct_sidechannel` | `attack` | `library` | C519: KyberSlash Division-Timing Oracle vs Constant-Time Barrett Reduction |
| `C520` | `c520_rsa_marvin_pkcs1_v15_timing_oracle.py` | `ct_sidechannel` | `model` | `library` | C520: Marvin Attack (CVE-2023-46218) Constant-Time PKCS#1 v1.5 Bleichenbacher Regression |
| `C521` | `c521_aes_xts_sector_tweak_reuse_malleability.py` | `symmetric_hash` | `model` | `self-built` | C521: Disk Encryption AES-XTS Snapshot-Diff Block-Splicing Malleability |
| `C522` | `c522_ecdsa_secp256k1_endomorphism_glv_check.py` | `ecc_dlog` | `model` | `self-built` | C522: secp256k1 GLV Endomorphism Cube-Root-of-Unity Verification |
| `C523` | `c523_ed25519_zip215_cofactor_ambiguity_split.py` | `ecc_dlog` | `model` | `self-built` | C523: Ed25519 ZIP-215 vs. Strict Consensus Chain-Split Edge Case |
| `C524` | `c524_schnorr_taproot_tweak_missing_even_y.py` | `ecc_dlog` | `model` | `library` | C524: BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch |
| `C525` | `c525_post_quantum_hybrid_combiner_downgrade.py` | `pqc_lattice` | `attack` | `self-built` | C525: Post-Quantum Hybrid Combiner Downgrade & Ciphertext-Binding Attack |
| `C526` | `c526_rsa_bleichenbacher_million_msg_interval_shrink.py` | `rsa_factoring` | `model` | `self-built` | C526: Bleichenbacher Million-Message Interval Shrinkage |
| `C527` | `c527_ecdsa_ladderleak_1bit_nonce_fourier.py` | `ecc_dlog` | `model` | `self-built` | C527: ECDSA LadderLeak Sub-1-Bit Nonce Bias Fourier Recovery |
| `C528` | `c528_chacha20_poly1305_r_clamp_verification.py` | `symmetric_hash` | `attack` | `library` | C528: RFC 8439 Poly1305 Unclamped Key-Forging vs Clamped Key Control |
| `C529` | `c529_x25519_all_zero_shared_secret_check.py` | `ecc_dlog` | `attack` | `library` | C529: RFC 7748 X25519 All-Zero Low-Order Shared Secret Contributory Attack |
| `C530` | `c530_ed448_goldilocks_cofactor_4_validation.py` | `ecc_dlog` | `model` | `self-built` | C530: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection |
| `C531` | `c531_secp256r1_invalid_point_infinity_bypass.py` | `ecc_dlog` | `model` | `self-built` | C531: NIST P-256 Point-at-Infinity Public Key Verification Bypass |
| `C532` | `c532_tls13_0rtt_replay_anti_replay_cache.py` | `protocols_mpc` | `attack` | `self-built` | C532: TLS 1.3 0-RTT Early-Data Replay Attack vs Strike-Register Control |
| `C533` | `c533_quic_initial_packet_amplification_3x_cap.py` | `protocols_mpc` | `attack` | `self-built` | C533: QUIC Initial Amplification Attack vs 3x Address-Validation Cap |
| `C534` | `c534_dtls_cookie_exchange_stateless_dos.py` | `protocols_mpc` | `model` | `self-built` | C534: DTLS 1.3 Stateless HelloRetryRequest Cookie DoS Protection |
| `C535` | `c535_http3_qpack_compression_breach_sidechannel.py` | `protocols_mpc` | `attack` | `self-built` | C535: HTTP/3 QPACK / DEFLATE Compression Length Oracle (CRIME/BREACH Class) |
| `C536` | `c536_grpc_mtls_missing_san_uri_verification.py` | `protocols_mpc` | `model` | `self-built` | C536: mTLS / SPIFFE Missing SAN URI Identity Verification |
| `C537` | `c537_ocsp_stapling_expired_response_replay.py` | `general` | `model` | `self-built` | C537: OCSP Stapling Expired nextUpdate Revoked-Cert Replay |
| `C538` | `c538_crl_missing_crl_number_rollback.py` | `general` | `model` | `self-built` | C538: X.509 CRL Rollback Attack via Ignored cRLNumber |
| `C539` | `c539_ct_gossip_split_view_sth_equivocation.py` | `ct_sidechannel` | `model` | `self-built` | C539: Certificate Transparency Split-View STH Equivocation Detection |
| `C540` | `c540_sigstore_fulcio_rekor_missing_inclusion.py` | `web3_supply_ai` | `attack` | `library` | C540: Sigstore Fulcio/Rekor Missing Transparency-Log Inclusion Proof |
| `C541` | `c541_tuf_freeze_attack_missing_timestamp_exp.py` | `web3_supply_ai` | `attack` | `library` | C541: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry |
| `C542` | `c542_tuf_mix_and_match_snapshot_mismatch.py` | `web3_supply_ai` | `attack` | `self-built` | C542: TUF Mix-and-Match Attack Without Snapshot Metadata Binding |
| `C543` | `c543_slsa_provenance_unpinned_builder_id.py` | `general` | `model` | `self-built` | C543: SLSA Build Provenance Unpinned builder.id Spoofing |
| `C544` | `c544_cosign_keyless_missing_oidc_issuer_pin.py` | `general` | `model` | `self-built` | C544: Keyless Cosign Missing OIDC Issuer & Subject Pinning |
| `C545` | `c545_hsm_pkcs11_cka_extractable_wrap_leak.py` | `hardware_faults` | `model` | `self-built` | C545: PKCS#11 HSM CKA_WRAP + CKA_DECRYPT Key-Extraction Conflict |
| `C546` | `c546_sgx_enclave_missing_mrenclave_check.py` | `hardware_faults` | `model` | `self-built` | C546: TEE / SGX Remote Attestation Missing MRENCLAVE Pinning |
| `C547` | `c547_amd_sev_snp_missing_tcb_version_check.py` | `hardware_faults` | `model` | `self-built` | C547: AMD SEV-SNP Attestation Missing Minimum TCB_VERSION Check |
| `C548` | `c548_smartcard_emv_pin_verify_mitm_bypass.py` | `hardware_faults` | `attack` | `self-built` | C548: EMV Chip-and-PIN No-CVM Downgrade / PIN-Verify MitM Spoofing |
| `C549` | `c549_bluetooth_ble_knob_entropy_downgrade.py` | `protocols_mpc` | `model` | `self-built` | C549: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade |
| `C550` | `c550_milestone_integrity_gate.py` | `general` | `model` | `vector` | C550: 550-Challenge Milestone Integrity & Coverage Gate (C1-C550) |
| `C551` | `c551_wpa3_dragonblood_timing_sidechannel.py` | `ct_sidechannel` | `attack` | `self-built` | C551: WPA3 Dragonblood Hunt-and-Peck Iteration Timing Side-Channel |
| `C552` | `c552_wpa2_krack_ptk_nonce_reinstall_zero.py` | `protocols_mpc` | `attack` | `self-built` | C552: WPA2 KRACK Key Reinstallation Attack (PTK Nonce Reset PN=0) |
| `C553` | `c553_macsec_pn_exhaustion_sak_rotation.py` | `symmetric_hash` | `model` | `self-built` | C553: MACsec (802.1AE) 32-Bit Packet-Number Exhaustion Without XPN/SAK Rotation |
| `C554` | `c554_ipsec_ikev2_null_auth_downgrade.py` | `general` | `model` | `self-built` | C554: IPsec IKEv2 Missing AUTH Payload Method Pinning |
| `C555` | `c555_bgpsec_rpki_roa_missing_maxlength.py` | `general` | `model` | `self-built` | C555: RPKI ROA maxLength Sub-Prefix Hijack Validation |
| `C556` | `c556_tor_onion_v3_key_blinding_unlinkability.py` | `ct_sidechannel` | `model` | `self-built` | C556: Tor v3 Onion Service Periodic Key Blinding Unlinkability |
| `C557` | `c557_zcash_sapling_diversified_base_check.py` | `general` | `model` | `self-built` | C557: Zcash Sapling Diversified Generator Non-Identity Check |
| `C558` | `c558_monero_bulletproof_plus_transcript_sep.py` | `zk_verifiable` | `attack` | `self-built` | C558: Monero Bulletproofs+ Multi-Output Transcript Domain Separation |
| `C559` | `c559_ethereum_ecrecover_zero_address_bypass.py` | `web3_supply_ai` | `model` | `self-built` | C559: Ethereum `ecrecover` Returning `0x0` Address Bypass |
| `C560` | `c560_eip712_missing_chainid_cross_chain_replay.py` | `web3_supply_ai` | `attack` | `library` | C560: EIP-712 Typed-Data Signature Missing `chainId` Cross-Chain Replay |
| `C561` | `c561_erc2612_permit_missing_nonce_replay.py` | `web3_supply_ai` | `model` | `self-built` | C561: ERC-2612 `permit()` Missing Nonce Increment Replay |
| `C562` | `c562_solana_ed25519_sysvar_missing_program_id.py` | `ecc_dlog` | `model` | `self-built` | C562: Solana Ed25519 Precompile Missing Instruction Program-ID Check |
| `C563` | `c563_cosmos_ibc_light_client_untrusted_header.py` | `pqc_lattice` | `model` | `self-built` | C563: IBC Light Client Missing Trust-Period Expiry Check |
| `C564` | `c564_starknet_cairo_pedersen_shift_point.py` | `zk_verifiable` | `model` | `self-built` | C564: Cairo / StarkNet Pedersen Hash Shift-Point Non-Zero Binding |
| `C565` | `c565_circom_eddsa_babyjubjub_cofactor_8.py` | `zk_verifiable` | `model` | `self-built` | C565: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA |
| `C566` | `c566_halo2_ipa_missing_blind_zero_knowledge.py` | `zk_verifiable` | `attack` | `self-built` | C566: Halo2 / IPA Polynomial Commitment Missing Blinding Factor |
| `C567` | `c567_nova_folding_missing_cross_term_commit.py` | `zk_verifiable` | `attack` | `self-built` | C567: Nova IVC Folding Scheme Missing Cross-Term `T` Commitment |
| `C568` | `c568_groth16_malleability_r_s_rescaling.py` | `zk_verifiable` | `model` | `self-built` | C568: Groth16 Proof Malleability via `(A*alpha, B/alpha)` Rescaling |
| `C569` | `c569_plonk_permutation_copy_constraint_missing.py` | `zk_verifiable` | `model` | `self-built` | C569: PLONK Missing Copy-Constraint Wiring Forgery |
| `C570` | `c570_lookup_plookup_missing_table_commitment.py` | `zk_verifiable` | `attack` | `self-built` | C570: Plookup / Caulk missing preprocessed table commitment attack. |
| `C571` | `c571_dilithium_mldsa_hint_weight_overflow.py` | `pqc_lattice` | `model` | `self-built` | C571: ML-DSA (FIPS 204) Signature Hint-Vector Weight Overflow Forgery |
| `C572` | `c572_falcon_ffsampling_floating_point_drift.py` | `pqc_lattice` | `model` | `self-built` | C572: Falcon NTRU Signature Cross-Platform IEEE-754 Rounding Drift |
| `C573` | `c573_sphincs_slh_dsa_fors_few_time_reuse.py` | `general` | `model` | `self-built` | C573: SLH-DSA (FIPS 205) FORS Few-Time Signature Index Reuse |
| `C574` | `c574_xmss_stateful_ots_index_rollback_vm.py` | `general` | `model` | `self-built` | C574: XMSS / LMS Stateful Hash-Based Signature VM-Snapshot Index Rollback |
| `C575` | `c575_classic_mceliece_goppa_support_leak.py` | `general` | `model` | `self-built` | C575: Classic McEliece Secret Goppa Support Permutation Leakage |
| `C576` | `c576_hqc_decryption_failure_amplification.py` | `general` | `model` | `self-built` | C576: HQC Code-Based KEM Multi-Ciphertext Decoding Failure Check |
| `C577` | `c577_sqisign_isogeny_backtracking_leak.py` | `pqc_lattice` | `attack` | `self-built` | C577: SQIsign Isogeny Signature Backtracking-Step Leakage |
| `C578` | `c578_fhe_tfhe_bootstrapping_lut_noise.py` | `pqc_lattice` | `attack` | `self-built` | C578: TFHE Programmable Bootstrapping Test-Polynomial Rounding Margin |
| `C579` | `c579_mpc_spdz_missing_mac_check_active_cheat.py` | `symmetric_hash` | `attack` | `self-built` | C579: SPDZ Dishonest-Majority MPC Missing Global MAC Check |
| `C580` | `c580_garbled_circuits_free_xor_delta_lsb.py` | `symmetric_hash` | `model` | `self-built` | C580: Yao Garbled Circuits Free-XOR Global `Delta` LSB=1 Requirement |
| `C581` | `c581_oblivious_ram_path_oram_stash_overflow.py` | `protocols_mpc` | `attack` | `self-built` | C581: Path ORAM Stash-Size Side-Channel Leakage vs Constant-Time Full Scan |
| `C582` | `c582_differential_privacy_laplace_float_snap.py` | `web3_supply_ai` | `attack` | `self-built` | C582: Differential Privacy Naive Floating-Point Laplace LSB Leakage (Mironov) |
| `C583` | `c583_federated_learning_gradient_inversion_dlg.py` | `web3_supply_ai` | `attack` | `self-built` | C583: Federated Learning Deep Leakage from Gradients (Single-Batch Inversion) |
| `C584` | `c584_blind_ecdsa_ros_concurrent_sessions.py` | `ecc_dlog` | `model` | `self-built` | C584: Blind Schnorr / Okamoto-Schnorr ROS Attack (Concurrent Sessions) |
| `C585` | `c585_vdf_wesolowski_small_order_element_forgery.py` | `general` | `attack` | `library` | C585: Wesolowski VDF Low-Order Element (`x = -1`) Instant Forgery |
| `C586` | `c586_accumulators_rsa_missing_coprime_poe.py` | `rsa_factoring` | `model` | `self-built` | C586: RSA Cryptographic Accumulator Missing Proof-of-Exponentiation Check |
| `C587` | `c587_verifiable_encryption_missing_dleq_binding.py` | `protocols_mpc` | `attack` | `self-built` | C587: Verifiable Encryption Missing Ciphertext-to-Commitment DLEQ Binding |
| `C588` | `c588_group_signature_revocation_list_bypass.py` | `general` | `model` | `self-built` | C588: Group Signature Missing Revocation-List Check |
| `C589` | `c589_attribute_based_encryption_collusion_test.py` | `general` | `model` | `self-built` | C589: ABE (CP-ABE) User Collusion Resistance Randomization Check |
| `C590` | `c590_proxy_reencryption_bidirectional_abuse.py` | `general` | `attack` | `self-built` | C590: Proxy Re-Encryption (PRE) Unintended Bidirectional Key Reversal |
| `C591` | `c591_timelock_puzzle_rsw_missing_phi_wipe.py` | `general` | `attack` | `library` | C591: RSW Time-Lock Puzzle Leaked `phi(N)` Trapdoor Bypass |
| `C592` | `c592_commit_reveal_front_running_missing_salt.py` | `web3_supply_ai` | `attack` | `self-built` | C592: Commit-Reveal Auction Front-Running Without High-Entropy Salt |
| `C593` | `c593_sealed_bid_auction_missing_deposit_abort.py` | `general` | `model` | `self-built` | C593: Sealed-Bid Commit-Reveal Free-Option Abort Attack |
| `C594` | `c594_randomness_beacon_last_revealer_bias.py` | `web3_supply_ai` | `attack` | `self-built` | C594: Commit-Reveal Randomness Beacon Last-Revealer 1-Bit Bias |
| `C595` | `c595_threshold_bls_dkg_missing_complaint_phase.py` | `protocols_mpc` | `model` | `self-built` | C595: Threshold BLS DKG Missing Complaint / Qualification Phase |
| `C596` | `c596_secret_sharing_proactive_refresh_zero_poly.py` | `symmetric_hash` | `model` | `self-built` | C596: Proactive Secret Sharing Non-Zero Constant-Term Refresh Bug |
| `C597` | `c597_hw_aes_cache_evict_reload_t_table.py` | `hardware_faults` | `attack` | `library` | C597: AES T-Table Cache-Timing Side-Channel vs Constant-Time SIMD Lookup |
| `C598` | `c598_spectre_v1_bounds_check_bypass_mask.py` | `hardware_faults` | `model` | `library` | C598: Spectre-v1 Speculative Bounds-Check Bypass vs. Constant-Time Index Masking |
| `C599` | `c599_quantum_shor_period_finding_modular_order.py` | `pqc_lattice` | `attack` | `library` | C599: Shor's Algorithm Exact Modular Order Finding (`a^r == 1 mod N`) & Factoring |
| `C600` | `c600_sexcentennial_milestone_gate.py` | `general` | `model` | `vector` | C600: Sexcentennial Milestone Integrity & Coverage Gate (C1-C600) |
| `C601` | `c601_zk_r1cs_underconstrained_num2bits_alias.py` | `zk_verifiable` | `model` | `self-built` | C601: R1CS Under-Constrained `Num2Bits` Field-Wrap Alias Bug |
| `C602` | `c602_zk_fri_low_degree_proximity_gap_forgery.py` | `zk_verifiable` | `attack` | `self-built` | C602: FRI Low-Degree Test Soundness Violation via Predictable Folding Challenge |
| `C603` | `c603_zk_stark_air_missing_boundary_constraint.py` | `zk_verifiable` | `model` | `self-built` | C603: STARK AIR Missing Boundary Constraint Forgery |
| `C604` | `c604_zk_logup_multiplicity_overflow_soundness.py` | `zk_verifiable` | `model` | `self-built` | C604: LogUp Lookup Argument Multiplicity-Overflow Soundness Bug |
| `C605` | `c605_zk_recursive_snark_frozen_heart_fiat_shamir.py` | `zk_verifiable` | `model` | `self-built` | C605: Recursive SNARK "Frozen Heart" Fiat-Shamir Missing Public-Input Absorption |
| `C606` | `c606_pqc_uov_kipnis_shamir_oil_subspace.py` | `pqc_lattice` | `model` | `self-built` | C606: Balanced Oil-and-Vinegar (UOV) Kipnis-Shamir Invariant Subspace Attack |
| `C607` | `c607_pqc_ntru_overstretched_subfield_norm_leak.py` | `pqc_lattice` | `model` | `self-built` | C607: Overstretched NTRU Subfield Norm-Projection & Gauss 2D Lattice Recovery |
| `C608` | `c608_pqc_rlwe_non_spherical_error_bias_distinguisher.py` | `pqc_lattice` | `model` | `self-built` | C608: Ring-LWE / Module-LWE Biased Error Distribution Distinguisher |
| `C609` | `c609_quantum_simon_even_mansour_period_recovery.py` | `pqc_lattice` | `model` | `self-built` | C609: Simon's Quantum Algorithm on 1-Round Even-Mansour (Exact Period Recovery) |
| `C610` | `c610_pqc_qrom_fiat_shamir_rewinding_trapdoor.py` | `pqc_lattice` | `model` | `self-built` | C610: QROM Fiat-Shamir Non-Collapsing Commitment Forgery |
| `C611` | `c611_asn1_ber_vs_der_signature_malleability.py` | `protocols_mpc` | `model` | `self-built` | C611: ASN.1 BER vs. DER Non-Canonical Signature Malleability |
| `C612` | `c612_x509_name_constraints_san_cn_bypass.py` | `protocols_mpc` | `model` | `self-built` | C612: X.509 Name Constraints Bypass via CN-Only / SAN Confusion |
| `C613` | `c613_openpgp_efail_cfb_malleability_gadget.py` | `protocols_mpc` | `model` | `self-built` | C613: OpenPGP EFAIL CFB Malleability Exfiltration Gadget |
| `C614` | `c614_dual_ec_drbg_backdoor_state_recovery.py` | `general` | `model` | `self-built` | C614: Dual_EC_DRBG Kleptographic Backdoor (`P = e * Q`) State Recovery |
| `C615` | `c615_pkcs11_hsm_wrap_key_attribute_oracle.py` | `hardware_faults` | `model` | `self-built` | C615: PKCS#11 HSM `C_WrapKey` Attribute-Conflict Key Extraction Oracle |
| `C616` | `c616_hw_aes_dfa_piret_quisquater_last_round_fault.py` | `hardware_faults` | `model` | `self-built` | C616: AES Differential Fault Analysis (Piret-Quisquater Last-Round Fault) |
| `C617` | `c617_hw_ed25519_deterministic_nonce_fault_recovery.py` | `hardware_faults` | `model` | `self-built` | C617: Ed25519 Deterministic-Nonce Fault Attack (Romailler-Pelissier) |
| `C618` | `c618_hw_hertzbleed_dvfs_frequency_throttling_leak.py` | `hardware_faults` | `model` | `self-built` | C618: Hertzbleed DVFS Frequency-Throttling Side Channel |
| `C619` | `c619_hw_masked_b2a_glitch_probing_leak.py` | `hardware_faults` | `model` | `self-built` | C619: Masked Hardware Gadget Glitch-Extended Probing Leak |
| `C620` | `c620_hw_second_order_cpa_masked_aes_sbox.py` | `hardware_faults` | `model` | `self-built` | C620: 2nd-Order Correlation Power Analysis (CPA) Against 1st-Order Masking |
| `C621` | `c621_mpc_threshold_ecdsa_bitforge_paillier_range_omission.py` | `ecc_dlog` | `model` | `self-built` | C621: Threshold ECDSA BitForge (CVE-2023-33241) Small-Factor Paillier Attack |
| `C622` | `c622_mpc_frost_musig2_rogue_key_aggregation.py` | `protocols_mpc` | `model` | `self-built` | C622: Naive Schnorr Multi-Sig Rogue-Key Attack vs. MuSig2/FROST KeyAgg |
| `C623` | `c623_fhe_ckks_ind_cpad_approximate_key_recovery.py` | `pqc_lattice` | `model` | `self-built` | C623: CKKS Approximate FHE IND-CPA^D Full RLWE Ring Key-Recovery (Li-Micciancio) |
| `C624` | `c624_mpc_ot_chou_orlandi_malleability_check.py` | `protocols_mpc` | `model` | `self-built` | C624: Simplest OT (Chou-Orlandi) Low-Order Point Validation Bypass |
| `C625` | `c625_mpc_psi_ca_malicious_receiver_size_probe.py` | `protocols_mpc` | `model` | `self-built` | C625: PSI-CA Malicious-Receiver Duplicate-Element Membership Probe |
| `C626` | `c626_e2ee_mls_treekem_blank_node_epoch_fork.py` | `protocols_mpc` | `model` | `self-built` | C626: MLS (RFC 9420) TreeKEM Epoch-Forking via Missing GroupContext Binding |
| `C627` | `c627_e2ee_pqxdh_hybrid_kem_combiner_cca2_flaw.py` | `ecc_dlog` | `model` | `self-built` | C627: PQXDH / Hybrid KEM Combiner Non-IND-CCA2 Ciphertext-Swap Flaw |
| `C628` | `c628_auth_webauthn_fido2_rpid_origin_confusion.py` | `protocols_mpc` | `model` | `self-built` | C628: WebAuthn / FIDO2 Missing `rpIdHash` & `origin` Verification Bypass |
| `C629` | `c629_auth_oauth2_pkce_downgrade_plain_bypass.py` | `protocols_mpc` | `model` | `self-built` | C629: OAuth 2.0 PKCE Downgrade (`plain` / Omitted `code_verifier`) Bypass |
| `C630` | `c630_auth_opaque_pake_error_oracle_enumeration.py` | `protocols_mpc` | `model` | `self-built` | C630: Augmented PAKE (OPAQUE) Account-Enumeration Error Oracle |
| `C631` | `c631_chain_enterprise_sso_identity_takeover.py` | `exploit_chains` | `model` | `self-built` | C631: Multi-Stage Chain — Enterprise SSO & Identity Takeover (C630->C629->C511->C628) |
| `C632` | `c632_chain_pki_tls_downgrade_replay.py` | `exploit_chains` | `model` | `self-built` | C632: Multi-Stage Chain — PKI/TLS Downgrade & Replay (C612->C526->C532) |
| `C633` | `c633_chain_silicon_to_hsm_key_extraction.py` | `exploit_chains` | `model` | `self-built` | C633: Multi-Stage Chain — Silicon-to-HSM Key Extraction (C618->C617->C615) |
| `C634` | `c634_chain_zk_rollup_l2_bridge_drain.py` | `exploit_chains` | `model` | `self-built` | C634: Multi-Stage Chain — ZK-Rollup / L2 Bridge Drain (C601->C605->C603->C560) |
| `C635` | `c635_chain_threshold_custody_wallet_drain.py` | `exploit_chains` | `model` | `self-built` | C635: Multi-Stage Chain — Threshold Custody Wallet Drain (C621->C622->C611) |
| `C636` | `c636_chain_e2ee_group_messaging_silent_wiretap.py` | `exploit_chains` | `model` | `self-built` | C636: Multi-Stage Chain — E2EE Group Messaging Silent Wiretap (C627->C626->C449) |
| `C637` | `c637_chain_kleptographic_rng_pqc_compromise.py` | `exploit_chains` | `model` | `self-built` | C637: Multi-Stage Chain — Kleptographic RNG to PQC Key Compromise (C614->C608->C606) |
| `C638` | `c638_chain_encrypted_mail_storage_exfiltration.py` | `exploit_chains` | `model` | `self-built` | C638: Multi-Stage Chain — Encrypted Mail & Storage Exfiltration (C613->C351->C515) |
| `C639` | `c639_chain_classic_rsa_key_recovery_forgery.py` | `exploit_chains` | `model` | `self-built` | C639: Classic Chain — Legacy RSA Key-Recovery & Forgery (C14->C9->C23->C18) |
| `C640` | `c640_chain_classic_ecdsa_nonce_to_wallet.py` | `exploit_chains` | `model` | `self-built` | C640: Classic Chain — ECDSA Nonce-Leak to Wallet Compromise (C21->C28->C6->C36) |
| `C641` | `c641_chain_classic_aead_mac_collapse.py` | `exploit_chains` | `model` | `self-built` | C641: Classic Chain — AEAD & MAC Collapse (C22->C17->C35->C43) |
| `C642` | `c642_chain_classic_dh_subgroup_ssh_hijack.py` | `exploit_chains` | `model` | `self-built` | C642: Classic Chain — DH/ECDH Subgroup-to-SSH Hijack (C15->C16->C38->C280) |
| `C643` | `c643_chain_classic_lattice_coppersmith_exposure.py` | `exploit_chains` | `model` | `self-built` | C643: Classic Chain — Lattice / Coppersmith Partial-Exposure (C4->C20->C30) |
| `C644` | `c644_chain_classic_sidechannel_to_ecdsa_key.py` | `exploit_chains` | `model` | `self-built` | C644: Classic Chain — Side-Channel to Full ECDSA Key Recovery (C27->C11->C284) |
| `C645` | `c645_chain_web_jwt_cose_kerberos_escalation.py` | `exploit_chains` | `model` | `self-built` | C645: C301-C600 Chain — COSE/Kerberos/Cookie/JWT Auth Escalation (C440->C450->C376->C511) |
| `C646` | `c646_chain_aead_stream_compression_oracle.py` | `exploit_chains` | `model` | `self-built` | C646: C301-C600 Chain — Transport Stream, POLYVAL & QPACK Oracle (C319->C396->C535->C533) |
| `C647` | `c647_chain_supply_chain_sigstore_tuf_takeover.py` | `exploit_chains` | `model` | `self-built` | C647: C301-C600 Chain — Software Supply-Chain Sigstore/TUF Takeover (C540->C541->C542) |
| `C648` | `c648_chain_wireless_ble_wpa_emv_downgrade.py` | `exploit_chains` | `model` | `self-built` | C648: C301-C600 Chain — Wireless & Payment Downgrade (C548->C549->C551->C552) |
| `C649` | `c649_chain_web3_ecrecover_permit_groth16_exploit.py` | `exploit_chains` | `model` | `self-built` | C649: C301-C600 Chain — Web3 ecrecover/Permit/Groth16 Exploit (C559->C561->C568->C570) |
| `C650` | `c650_chain_ai_dp_mpc_beacon_manipulation.py` | `exploit_chains` | `model` | `self-built` | C650: C301-C600 Chain — AI/DP/MPC/Beacon Manipulation (C579->C582->C583->C594) |
| `C651` | `c651_hw_tee_sgx_sev_attestation_quote_replay.py` | `hardware_faults` | `model` | `self-built` | C651: TEE (SGX/TDX/SEV-SNP) Attestation Quote Replay Without Fresh Nonce |
| `C652` | `c652_hw_tee_cipherleaks_deterministic_aes_xts_leak.py` | `hardware_faults` | `model` | `self-built` | C652: AMD SEV-SNP Cipherleaks Deterministic Ciphertext Equality Side-Channel |
| `C653` | `c653_pqc_mceliece_gjs_reaction_decoding_failure.py` | `pqc_lattice` | `model` | `self-built` | C653: Code-Based PQC (QC-MDPC / McEliece) GJS Reaction Decoding-Failure Attack |
| `C654` | `c654_pqc_sidh_castryck_decru_torsion_hint_leak.py` | `pqc_lattice` | `model` | `self-built` | C654: SIDH Auxiliary Torsion-Point Hint Leakage (Castryck-Decru Model) |
| `C655` | `c655_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py` | `zk_verifiable` | `model` | `self-built` | C655: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (`tau`) Forgery |
| `C656` | `c656_zk_hypernova_folding_missing_slack_error_term.py` | `zk_verifiable` | `model` | `self-built` | C656: HyperNova / Nova Folding Missing Cross-Term Commitment (`T`) Soundness Bug |
| `C657` | `c657_cloud_kms_envelope_confused_deputy_aad.py` | `general` | `model` | `self-built` | C657: Cloud KMS Envelope Encryption Confused-Deputy Without `EncryptionContext` |
| `C658` | `c658_auth_saml_xml_signature_wrapping_xsw.py` | `general` | `model` | `self-built` | C658: SAML 2.0 XML Signature Wrapping (XSW) Assertion-Identity Confusion |
| `C659` | `c659_provenance_c2pa_metadata_stripping_rebinding.py` | `general` | `model` | `self-built` | C659: C2PA Cryptographic Media Provenance Stripping & Asset-Hash Rebinding |
| `C660` | `c660_ct_compiler_cmov_to_jcc_value_barrier.py` | `ct_sidechannel` | `model` | `self-built` | C660: Compiler-Introduced Branching (`cmov` -> `jcc`) vs. Value-Barrier CT Gate |
| `C661` | `c661_wycheproof_ecdsa_p256_strict_der.py` | `ct_sidechannel` | `model` | `library` | C661: Project Wycheproof Real-Library Conformance — ECDSA P-256 Strict DER |
| `C662` | `c662_wycheproof_aes_gcm_edge_cases.py` | `symmetric_hash` | `model` | `library` | C662: Project Wycheproof Real-Library Conformance — AES-GCM Edge Cases |
| `C663` | `c663_wycheproof_x25519_low_order_points.py` | `ecc_dlog` | `model` | `library` | C663: Project Wycheproof Real-Library Conformance — X25519 Low-Order Points |
| `C664` | `c664_rfc5869_hkdf_sha256_test_vector.py` | `symmetric_hash` | `model` | `library` | C664: RFC 5869 Official Test Vector Conformance — HKDF-SHA256 |
| `C665` | `c665_wycheproof_chacha20_poly1305_rfc8439.py` | `symmetric_hash` | `model` | `library` | C665: Project Wycheproof Real-Library Conformance — ChaCha20-Poly1305 RFC 8439 |
| `C666` | `c666_wycheproof_ed25519_rfc8032_conformance.py` | `ecc_dlog` | `model` | `library` | C666: RFC 8032 / Wycheproof Ed25519 Real-Library Conformance |
| `C667` | `c667_wycheproof_rsa_pss_sha256_conformance.py` | `rsa_factoring` | `model` | `library` | C667: Wycheproof RSA-PSS SHA-256 Real-Library Conformance |
| `C668` | `c668_wycheproof_rsa_oaep_sha256_conformance.py` | `rsa_factoring` | `model` | `library` | C668: Wycheproof RSA-OAEP SHA-256 Real-Library Conformance |
| `C669` | `c669_rfc7914_scrypt_kdf_conformance.py` | `symmetric_hash` | `model` | `library` | C669: RFC 7914 Scrypt Password KDF Official Vector Conformance |
| `C670` | `c670_rfc6070_pbkdf2_hmac_sha1_conformance.py` | `symmetric_hash` | `model` | `self-built` | C670: RFC 6070 PBKDF2-HMAC-SHA1 Official Vector Conformance |
| `C671` | `c671_rfc7748_x448_conformance.py` | `general` | `model` | `library` | C671: RFC 7748 X448 Key Exchange Conformance & Low-Order Rejection |
| `C672` | `c672_rfc8032_ed448_conformance.py` | `ecc_dlog` | `model` | `library` | C672: RFC 8032 Ed448 Signature Conformance & Tamper Rejection |
| `C673` | `c673_wycheproof_aes_ccm_conformance.py` | `symmetric_hash` | `model` | `library` | C673: Wycheproof AES-128-CCM Conformance & Tag Rejection |
| `C674` | `c674_wycheproof_aes_ocb3_conformance.py` | `symmetric_hash` | `model` | `library` | C674: Wycheproof AES-128-OCB3 Conformance & Tag Rejection |
| `C675` | `c675_wycheproof_aes_gcmsiv_conformance.py` | `symmetric_hash` | `model` | `library` | C675: Wycheproof AES-256-GCM-SIV Conformance & Tag Rejection |
| `C676` | `c676_fips202_sha3_shake256_conformance.py` | `symmetric_hash` | `model` | `self-built` | C676: FIPS 202 SHA3-256 & SHAKE256 Official Empty-Input Vectors |
| `C677` | `c677_rfc7693_blake2b_blake2s_conformance.py` | `general` | `model` | `self-built` | C677: RFC 7693 BLAKE2b & BLAKE2s Official Vector Conformance |
| `C678` | `c678_rfc4231_hmac_sha256_conformance.py` | `symmetric_hash` | `model` | `self-built` | C678: RFC 4231 HMAC-SHA256 Official Test Case 1 Conformance |
| `C679` | `c679_rfc4493_aes_cmac_conformance.py` | `symmetric_hash` | `model` | `library` | C679: RFC 4493 AES-128-CMAC Official Test Vector Conformance |
| `C680` | `c680_rfc3394_aes_keywrap_conformance.py` | `symmetric_hash` | `model` | `library` | C680: RFC 3394 AES-128 Key Wrap Official Vector Conformance |
| `C681` | `c681_acme_http01_domain_validation_hijack.py` | `general` | `model` | `self-built` | C681: ACME HTTP-01 Single-Vantage BGP Hijack vs. Multi-Perspective Validation |
| `C682` | `c682_dnssec_nsec3_zone_walking_offline_crack.py` | `general` | `model` | `self-built` | C682: DNSSEC NSEC3 Offline Dictionary Zone Walking vs. NSEC5 |
| `C683` | `c683_ocsp_stapling_must_staple_soft_fail.py` | `general` | `model` | `self-built` | C683: OCSP Soft-Fail Revocation Bypass vs. TLS Must-Staple |
| `C684` | `c684_ct_log_missing_sct_split_view.py` | `ct_sidechannel` | `model` | `self-built` | C684: Certificate Transparency Missing SCT Split-View Defense |
| `C685` | `c685_bft_consensus_equivocation_slashing_proof.py` | `general` | `model` | `self-built` | C685: BFT Consensus Double-Sign Equivocation Slashing Proof |
| `C686` | `c686_vrf_ecvrf_uniqueness_determinism_check.py` | `general` | `model` | `self-built` | C686: RFC 9381 ECVRF Output Uniqueness & Grinding Prevention |
| `C687` | `c687_hpke_rfc9180_export_context_binding.py` | `protocols_mpc` | `model` | `self-built` | C687: RFC 9180 HPKE Key-Export Context Domain Separation |
| `C688` | `c688_noise_protocol_ik_kci_ephemeral_binding.py` | `general` | `model` | `self-built` | C688: Noise Protocol IK Key-Compromise Impersonation (KCI) Resistance |
| `C689` | `c689_wireguard_cookie_mac2_under_load_dos.py` | `symmetric_hash` | `model` | `self-built` | C689: WireGuard MAC2 Cookie Reply Under-Load DoS Defense |
| `C690` | `c690_ssh_ca_missing_principals_wildcard_bypass.py` | `protocols_mpc` | `model` | `self-built` | C690: SSH Certificate Authority Empty `valid_principals` Wildcard Trap |
| `C691` | `c691_tpm2_pcr_extend_order_sensitivity.py` | `general` | `model` | `self-built` | C691: TPM 2.0 PCR Extend Non-Commutativity & Boot-Order Binding |
| `C692` | `c692_fido2_signcount_cloned_authenticator_detect.py` | `general` | `model` | `self-built` | C692: FIDO2 / WebAuthn Monotonic `signCount` Clone Detection |
| `C693` | `c693_hsm_zeroize_tamper_mesh_key_destruction.py` | `hardware_faults` | `model` | `library` | C693: FIPS 140-3 HSM Physical Tamper Zeroization Invariant |
| `C694` | `c694_pqc_hybrid_tls_downgrade_binder.py` | `pqc_lattice` | `model` | `self-built` | C694: Hybrid TLS 1.3 `X25519MLKEM768` Transcript Downgrade Binder |
| `C695` | `c695_zk_lasso_jolt_table_decomposition_check.py` | `zk_verifiable` | `model` | `self-built` | C695: Lasso / Jolt Subtable Decomposition Soundness Check |
| `C696` | `c696_zk_plonk_permutation_grand_product_check.py` | `zk_verifiable` | `model` | `self-built` | C696: PLONK Copy-Constraint Permutation Grand-Product Soundness |
| `C697` | `c697_mpc_beaver_triple_reuse_leak.py` | `protocols_mpc` | `model` | `self-built` | C697: MPC Beaver Multiplication Triple Reuse Leakage |
| `C698` | `c698_fhe_bgv_modulus_switching_noise_scale.py` | `pqc_lattice` | `model` | `self-built` | C698: BGV / BFV Modulus Switching Noise-Scaling Invariant |
| `C699` | `c699_ct_aes_ni_vs_table_timing_invariant.py` | `ct_sidechannel` | `model` | `library` | C699: Constant-Time AES-NI / Bit-Sliced vs. Table-Lookup Invariant |
| `C700` | `c700_septingentennial_milestone_gate.py` | `general` | `model` | `vector` | C700: Septingentennial Milestone Integrity & Coverage Gate (C1-C700) |
| `C701` | `c701_mlkem_fo_implicit_rejection.py` | `pqc_lattice` | `attack` | `library` | C701: ML-KEM-768 Fujisaki-Okamoto (FO) Early-Abort Timing Attack vs Constant-Time Decaps. |
| `C702` | `c702_frost_nonce_reuse.py` | `general` | `attack` | `vector` | C702: 2-of-3 FROST (RFC 9591) Nonce-Reuse Key Recovery & Fresh-Nonce Control. |
| `C703` | `c703_plonk_lookup_boundary.py` | `zk_verifiable` | `model` | `self-built` | C703 [MODEL]: PlonK / Halo2 Lookup-Table Boundary & Selector Omission. |
| `C704` | `c704_tee_tcb_downgrade.py` | `general` | `model` | `self-built` | C704 [MODEL]: Confidential Computing (TDX/SEV-SNP) TCB Downgrade & Quote Binding. |
| `C705` | `c705_hybrid_pqc_tls_downgrade.py` | `pqc_lattice` | `model` | `self-built` | C705 [MODEL]: Hybrid PQC-TLS (X25519MLKEM768) Downgrade & Key-Share Stripping. |
| `C706` | `c706_fhe_noise_flooding.py` | `pqc_lattice` | `model` | `self-built` | C706 [MODEL]: FHE (CKKS) IND-CPA^D Noise-Flooding & Key-Recovery Oracle. |
| `C707` | `c707_webauthn_uv_rpid.py` | `protocols_mpc` | `model` | `library` | C707 [MODEL]: WebAuthn Level 2 Sec 6.1 Binary authenticatorData UV Flag & RP-ID Guard. |
| `C708` | `c708_mcp_agent_token_replay.py` | `general` | `model` | `self-built` | C708 [MODEL]: AI Agent / MCP Tool-Call Token & Attestation Replay. |
| `C709` | `c709_zk_fiat_shamir_transcript_omission.py` | `zk_verifiable` | `model` | `self-built` | C709 [MODEL]: ZK Fiat-Shamir Transcript Omission (Missing Public Input). |
| `C710` | `c710_dilithium_acvp_keygen_conformance.py` | `pqc_lattice` | `model` | `vector` | C710 [MODEL]: ML-DSA (FIPS 204) ACVP KeyGen & Sign/Verify Conformance via dilithium_py. |
| `C711` | `c711_oauth2_dpop_token_binding.py` | `protocols_mpc` | `model` | `library` | C711 [MODEL]: OAuth2 DPoP (RFC 9449) Sender-Constrained Proof Verification & Binding. |
| `C712` | `c712_cose_cbor_duplicate_key.py` | `protocols_mpc` | `model` | `self-built` | C712 [MODEL]: COSE/CBOR (RFC 9052 / RFC 8949) Binary Duplicate Map-Key Differential. |
| `C713` | `c713_aes_masked_glitch_cpa.py` | `hardware_faults` | `attack` | `library` | C713: Combined Masked AES Mask-Latch Glitch + 1st-Order CPA Key Recovery. |
| `C714` | `c714_kzg_trusted_setup_tau_leak.py` | `general` | `attack` | `self-built` | C714: KZG Trusted-Setup Leaked Toxic-Waste (tau) Opening Forgery vs MPC Ceremony Control. |
| `C715` | `c715_hpke_nonce_reuse_export.py` | `protocols_mpc` | `model` | `library` | C715 [MODEL]: HPKE (RFC 9180) Encryption Context, Vector Conformance & Seq Overflow Guard. |
| `C716` | `c716_c2pa_provenance_manifest_strip.py` | `general` | `model` | `self-built` | C716 [MODEL]: C2PA Content-Credentials Manifest Stripping & Hard-Binding Check. |
| `C717` | `c717_slh_dsa_wots_fault.py` | `pqc_lattice` | `attack` | `self-built` | C717: SLH-DSA / SPHINCS+ Faulted WOTS+ Chain Grafting Forgery vs Self-Verify Control. |
| `C718` | `c718_falcon_gaussian_sampler_timing.py` | `ct_sidechannel` | `model` | `self-built` | C718 [MODEL]: Falcon Half-Gaussian Sampler Timing & Constant-Time 72-Bit RCDT Scan. |
| `C719` | `c719_frodokem_decryption_failure_oracle.py` | `general` | `attack` | `self-built` | C719: FrodoKEM LWE Decryption-Failure Reaction Key Recovery vs FO Implicit Rejection. |
| `C720` | `c720_hqc_decryption_failure_oracle.py` | `general` | `model` | `self-built` | C720 [MODEL]: HQC Code-Based Decryption-Failure Oracle Guard. |
| `C721` | `c721_mlkem_eta_noise_reuse.py` | `pqc_lattice` | `model` | `self-built` | C721 [MODEL]: ML-KEM Noise-Seed Reuse Detection. |
| `C722` | `c722_xmss_stateful_index_reuse.py` | `general` | `attack` | `self-built` | C722: XMSS (RFC 8391) Stateful Leaf-Index Reuse Universal WOTS+ Signature Forgery. |
| `C723` | `c723_bike_qc_mdpc_decoding_failure.py` | `general` | `model` | `self-built` | C723 [MODEL]: BIKE QC-MDPC Decoding-Failure Timing/Oracle Guard. |
| `C724` | `c724_ntru_prime_round_trip_check.py` | `pqc_lattice` | `model` | `self-built` | C724 [MODEL]: NTRU Prime Re-Encryption Round-Trip Check. |
| `C725` | `c725_nova_ivc_folding_soundness.py` | `zk_verifiable` | `model` | `self-built` | C725 [MODEL]: Nova/HyperNova IVC Folding-Verifier Soundness (Cross-Term & Error Vector). |
| `C726` | `c726_plonk_permutation_boundary.py` | `zk_verifiable` | `model` | `self-built` | C726 [MODEL]: Halo2/PlonK Permutation-Argument Grand-Product Boundary. |
| `C727` | `c727_stark_fri_grinding.py` | `zk_verifiable` | `model` | `self-built` | C727 [MODEL]: STARK FRI Grinding & Soundness Parameterization Model. |
| `C728` | `c728_circom_div_zero_constraint.py` | `zk_verifiable` | `model` | `self-built` | C728 [MODEL]: Circom/Noir Under-Constrained Division-by-Zero Witness. |
| `C729` | `c729_zkvm_memory_alignment.py` | `general` | `model` | `self-built` | C729 [MODEL]: zkVM Guest-Memory Unaligned-Read Soundness. |
| `C730` | `c730_groth16_malleability.py` | `zk_verifiable` | `model` | `self-built` | C730 [MODEL]: Groth16 Malleability & Proof-Component Negation Check. |
| `C731` | `c731_recursive_snark_limb_overflow.py` | `symmetric_hash` | `model` | `self-built` | C731 [MODEL]: Recursive SNARK Verifier Public-Input Limb Overflow. |
| `C732` | `c732_zk_range_alias_wraparound.py` | `zk_verifiable` | `model` | `self-built` | C732 [MODEL]: ZK Range-Check Bit-Decomposition Field-Wraparound (AliasCheck). |
| `C733` | `c733_gg20_paillier_range_proof.py` | `protocols_mpc` | `attack` | `library` | C733: GG18/GG20 Threshold ECDSA Missing Paillier Range-Proof MtA Share Extraction (BitForge). |
| `C734` | `c734_threshold_eddsa_abort_bias.py` | `protocols_mpc` | `model` | `self-built` | C734 [MODEL]: Threshold EdDSA Abort-and-Bias Commitment Check. |
| `C735` | `c735_ckks_rescaling_precision_leak.py` | `pqc_lattice` | `model` | `self-built` | C735 [MODEL]: CKKS Rescaling-Precision & IND-CPA^D Guard. |
| `C736` | `c736_tfhe_pbs_lut_overflow.py` | `pqc_lattice` | `model` | `self-built` | C736 [MODEL]: TFHE Programmable-Bootstrapping LUT Overflow Guard. |
| `C737` | `c737_mpc_beaver_triple_reuse.py` | `protocols_mpc` | `attack` | `self-built` | C737: MPC Beaver Multiplication-Triple Reuse Private-Input Recovery Attack. |
| `C738` | `c738_dkg_pop_rogue_key.py` | `general` | `model` | `self-built` | C738 [MODEL]: DKG Proof-of-Possession (PoP) Rogue-Key Guard. |
| `C739` | `c739_spectre_v1_secret_branch.py` | `hardware_faults` | `model` | `self-built` | C739 [MODEL]: Spectre-v1 Bounds-Check Bypass & Index Masking Guard. |
| `C740` | `c740_portsmash_cache_bank_conflict.py` | `general` | `model` | `self-built` | C740 [MODEL]: Cache-Bank Conflict / PortSmash SMT Port-Contention Guard. |
| `C741` | `c741_ecc_em_template.py` | `ecc_dlog` | `model` | `library` | C741: ECC EM Multivariate Gaussian Template Attack & Coron Scalar Blinding Control. |
| `C742` | `c742_rsa_crt_laser_fault_verify.py` | `rsa_factoring` | `attack` | `vector` | C742: RSA-2048 CRT Bellcore Laser Fault Attack & Verify-After-Sign Countermeasure. |
| `C743` | `c743_rowhammer_bitflip_key_fault.py` | `general` | `model` | `self-built` | C743 [MODEL]: Rowhammer Bit-Flip Fault on Key Schedule (CRC/MAC Integrity). |
| `C744` | `c744_dpa_second_order_mask_leak.py` | `general` | `attack` | `library` | C744: 2nd-Order DPA (Centered-Product 2O-CPA) on 1st-Order Masked AES vs 3-Share Control. |
| `C745` | `c745_mls_epoch_fork_race.py` | `protocols_mpc` | `model` | `self-built` | C745 [MODEL]: MLS Commit-Race & Epoch-Forking Guard. |
| `C746` | `c746_oidc_at_hash_omission.py` | `general` | `model` | `self-built` | C746 [MODEL]: OpenID Connect Core 1.0 Sec 3.1.3.6 at_hash Access-Token Binding Guard. |
| `C747` | `c747_sigstore_rekor_timestamp_bypass.py` | `web3_supply_ai` | `model` | `self-built` | C747 [MODEL]: Sigstore/Rekor Inclusion-Proof IntegratedTime Window Check. |
| `C748` | `c748_tuf_freeze_mix_and_match.py` | `web3_supply_ai` | `model` | `self-built` | C748 [MODEL]: TUF Freeze & Mix-and-Match Metadata Version Guard. |
| `C749` | `c749_saml_xsw_comment_splitting.py` | `general` | `model` | `self-built` | C749 [MODEL]: SAML 2.0 XML Comment-Truncation (CVE-2017-11427) Canonicalization Guard. |
| `C750` | `c750_mcp_a2a_capability_escalation.py` | `general` | `model` | `self-built` | C750 [MODEL]: MCP/A2A Cross-Agent Capability Escalation Guard (750th Milestone). |
| `C751` | `c751_mayo_oil_subspace_guard.py` | `general` | `model` | `self-built` | C751 [MODEL]: MAYO Post-Quantum Signature Oil-Space Dimension & Whipped-Map Conformance. |
| `C752` | `c752_cross_syndrome_salt_guard.py` | `general` | `model` | `self-built` | C752 [MODEL]: CROSS Syndrome-Decoding Signature Salt & Seed-Tree Domain-Separation Guard. |
| `C753` | `c753_hawk_gram_norm_guard.py` | `general` | `model` | `self-built` | C753 [MODEL]: HAWK Lattice-Isomorphism Signature Symplectic Gram-Matrix & Norm Verifier. |
| `C754` | `c754_faest_vole_consistency_guard.py` | `pqc_lattice` | `model` | `library` | C754 [MODEL]: FAEST MPC-in-the-Head AES-VOLE Consistency Check Verifier. |
| `C755` | `c755_logup_pole_soundness_guard.py` | `zk_verifiable` | `model` | `self-built` | C755 [MODEL]: LogUp Rational-Sum Lookup Argument Zero-Denominator Pole Guard. |
| `C756` | `c756_binius_binary_tower_guard.py` | `general` | `model` | `self-built` | C756 [MODEL]: Binius Binary-Tower GF(2^128) Packed Subfield Consistency Guard. |
| `C757` | `c757_hypernova_folding_degree_guard.py` | `zk_verifiable` | `model` | `self-built` | C757 [MODEL]: HyperNova / Protostar Folding Cross-Term & Degree-Bound Guard. |
| `C758` | `c758_riscv_zkvm_ecall_witness_guard.py` | `general` | `model` | `self-built` | C758 [MODEL]: RISC-V zkVM Unconstrained Host-Hint ecall Witness Guard. |
| `C759` | `c759_pq3_ratchet_desync_guard.py` | `symmetric_hash` | `model` | `self-built` | C759 [MODEL]: PQ3 / PQXDH Post-Quantum Ratchet Epoch-Key Binding & Desync Guard. |
| `C760` | `c760_tls_ech_retry_configs_guard.py` | `protocols_mpc` | `model` | `self-built` | C760 [MODEL]: TLS ECH (RFC 9849) retry_configs Authenticated Downgrade Guard. |
| `C761` | `c761_privacypass_unlinkability_guard.py` | `general` | `model` | `self-built` | C761 [MODEL]: Privacy Pass (RFC 9578) Key-Rotation & Unlinkability Guard. |
| `C762` | `c762_ohttp_encap_replay_guard.py` | `general` | `model` | `self-built` | C762 [MODEL]: Oblivious HTTP (RFC 9458) Gateway HPKE Encapsulated-Key Replay Guard. |
| `C763` | `c763_gofetch_dmp_pointer_blinding_guard.py` | `ct_sidechannel` | `model` | `self-built` | C763 [MODEL]: GoFetch / DMP Data-Memory-Dependent Prefetcher Guard. |
| `C764` | `c764_kyberslash_ct_div_guard.py` | `ct_sidechannel` | `model` | `self-built` | C764 [MODEL]: KyberSlash Constant-Time Barrett Division-Free Compression Guard. |
| `C765` | `c765_mldsa_rejection_bound_ct_guard.py` | `ct_sidechannel` | `model` | `self-built` | C765 [MODEL]: ML-DSA (FIPS 204) Constant-Time \|\|z\|\|_inf Norm-Bound Check Guard. |
| `C766` | `c766_confidential_gpu_pcie_dma_guard.py` | `general` | `model` | `library` | C766 [MODEL]: Confidential GPU (CC-On PCIe) Bounce-Buffer DMA Anti-Replay Guard. |
| `C767` | `c767_zkml_quantization_wraparound_guard.py` | `general` | `model` | `self-built` | C767 [MODEL]: zkML Fixed-Point Quantization Wraparound & Range-Check Guard. |
| `C768` | `c768_cross_chain_bridge_finality_guard.py` | `general` | `model` | `self-built` | C768 [MODEL]: Cross-Chain Bridge Finality & Source-Chain-ID Domain Guard. |
| `C769` | `c769_passkey_attestation_ca_pinning_guard.py` | `general` | `model` | `self-built` | C769 [MODEL]: Passkey / FIDO2 MDS Attestation Root-CA & AAGUID Policy Guard. |
| `C770` | `c770_agentic_tool_delegation_attenuation_guard.py` | `general` | `model` | `self-built` | C770 [MODEL]: Agentic MCP/A2A Capability-Token Attenuation Guard. |
| `C771` | `c771_lms_hss_index_exhaustion_guard.py` | `general` | `model` | `self-built` | C771 [MODEL]: LMS/HSS (RFC 8554) Stateful Leaf-Index Monotonicity & Exhaustion Guard. |
| `C772` | `c772_classic_mceliece_syndrome_guard.py` | `general` | `model` | `self-built` | C772 [MODEL]: Classic McEliece Niederreiter Syndrome Weight & Ciphertext-Length Guard. |
| `C773` | `c773_jolt_lasso_subtable_guard.py` | `protocols_mpc` | `model` | `self-built` | C773 [MODEL]: Jolt / Lasso Sum-Check Lookup Singularity & Subtable Decomposition Guard. |
| `C774` | `c774_spartan_sumcheck_degree_guard.py` | `general` | `model` | `self-built` | C774 [MODEL]: Spartan Sum-Check Round-Polynomial Degree & Claim-Consistency Guard. |
| `C775` | `c775_ultrahonk_permutation_guard.py` | `general` | `model` | `self-built` | C775 [MODEL]: UltraHonk / Barretenberg Permutation Grand-Product Boundary Guard. |
| `C776` | `c776_sev_snp_tdx_attestation_nonce_guard.py` | `hardware_faults` | `model` | `self-built` | C776 [MODEL]: SEV-SNP / TDX Attestation Report-Data Nonce Freshness Guard. |
| `C777` | `c777_tpm2_quote_replay_nonce_guard.py` | `general` | `model` | `self-built` | C777 [MODEL]: TPM 2.0 Quote Replay & PCR Digest Binding Guard. |
| `C778` | `c778_tee_model_weight_integrity_guard.py` | `general` | `model` | `self-built` | C778 [MODEL]: Confidential AI TEE-Bound Model-Weight Integrity Guard. |
| `C779` | `c779_bike_qc_mdpc_ct_decoder_guard.py` | `ct_sidechannel` | `model` | `self-built` | C779 [MODEL]: BIKE QC-MDPC Constant-Time Fixed-Iteration Decoder Guard. |
| `C780` | `c780_hqc_fo_reencrypt_ct_guard.py` | `ct_sidechannel` | `model` | `self-built` | C780 [MODEL]: HQC Fujisaki-Okamoto Constant-Time Re-Encryption & Implicit Rejection Guard. |
| `C781` | `c781_xmss_mt_hypertree_state_guard.py` | `general` | `model` | `self-built` | C781 [MODEL]: XMSS^MT Multi-Tree Hypertree State-Sync & OTS-Index Guard. |
| `C782` | `c782_sqisign_quaternion_norm_guard.py` | `pqc_lattice` | `model` | `self-built` | C782 [MODEL]: SQIsign Quaternion Norm-Equation & Challenge-Degree Guard. |
| `C783` | `c783_fndsa_falcon_ntru_norm_guard.py` | `pqc_lattice` | `model` | `self-built` | C783 [MODEL]: FN-DSA (Falcon-512/1024) NTRU Signature L2 Norm-Bound Guard. |
| `C784` | `c784_protogalaxy_vanishing_poly_guard.py` | `general` | `model` | `self-built` | C784 [MODEL]: ProtoGalaxy Multi-Instance Folding Vanishing-Polynomial Degree Guard. |
| `C785` | `c785_plonky3_batch_fri_domain_guard.py` | `zk_verifiable` | `model` | `self-built` | C785 [MODEL]: Plonky3 / STARK Batch-FRI Domain-Separation & Grinding Guard. |
| `C786` | `c786_shplonk_multipoint_opening_guard.py` | `zk_verifiable` | `model` | `self-built` | C786 [MODEL]: SHPlonk Multi-Point KZG Opening Linear-Combination Guard. |
| `C787` | `c787_sd_jwt_vc_sd_hash_guard.py` | `symmetric_hash` | `model` | `self-built` | C787 [MODEL]: SD-JWT-VC (IETF) Selective-Disclosure Salt & `sd_hash` Binding Guard. |
| `C788` | `c788_openid4vp_nonce_aud_guard.py` | `general` | `model` | `self-built` | C788 [MODEL]: OpenID4VP Verifiable Presentation `nonce` & `aud` Replay Guard. |
| `C789` | `c789_signal_pqxdh_pqopk_guard.py` | `ecc_dlog` | `model` | `self-built` | C789 [MODEL]: Signal PQXDH One-Time Post-Quantum Prekey (`PQOPK`) Consumption Guard. |
| `C790` | `c790_arm_cca_realm_token_guard.py` | `general` | `model` | `self-built` | C790 [MODEL]: Arm CCA / Realm `COSE_Sign1` Attestation Challenge & RIM/REM Guard. |
| `C791` | `c791_cxl3_ide_iv_monotonic_guard.py` | `general` | `model` | `self-built` | C791 [MODEL]: CXL 3.0 IDE Link-Encryption Key-Refresh & IV-Monotonicity Guard. |
| `C792` | `c792_confidential_ai_kv_cache_isolation.py` | `general` | `model` | `library` | C792 [MODEL]: Confidential AI KV-Cache Multi-Tenant Enclave Isolation Guard. |
| `C793` | `c793_webauthn_prf_extension_domain_guard.py` | `protocols_mpc` | `model` | `self-built` | C793 [MODEL]: WebAuthn PRF Extension Key-Separation & RP-ID Domain Guard. |
| `C794` | `c794_oidc_backchannel_logout_jti_guard.py` | `general` | `model` | `self-built` | C794 [MODEL]: OIDC Back-Channel Logout Token `events` & `jti` Replay Guard. |
| `C795` | `c795_ssh_pq_hybrid_sntrup761_guard.py` | `pqc_lattice` | `model` | `self-built` | C795 [MODEL]: SSH Post-Quantum Hybrid (`sntrup761x25519-sha512`) Policy Guard. |
| `C796` | `c796_quic_0rtt_anti_replay_strike_guard.py` | `protocols_mpc` | `model` | `self-built` | C796 [MODEL]: QUIC 0-RTT Anti-Replay Strike-Register & Idempotency Guard. |
| `C797` | `c797_cosign_bundle_rekor_set_guard.py` | `general` | `model` | `self-built` | C797 [MODEL]: Sigstore Cosign Bundle Rekor SET & Inclusion-Proof Guard. |
| `C798` | `c798_kms_envelope_key_version_pin_guard.py` | `general` | `model` | `self-built` | C798 [MODEL]: Cloud KMS Envelope DEK Key-Version Pinning & Context Guard. |
| `C799` | `c799_mpc_ecdsa_presignature_single_use_guard.py` | `ecc_dlog` | `model` | `self-built` | C799 [MODEL]: Threshold ECDSA Presignature Single-Use Consumption Guard. |
| `C800` | `c800_octingentennial_milestone_gate.py` | `general` | `model` | `self-built` | C800 [MODEL]: Octingentennial Milestone Integrity & Coverage Gate (C1-C800) |
| `C801` | `c801_surface_code_syndrome_threshold_guard.py` | `protocols_mpc` | `model` | `self-built` | C801 [MODEL]: Surface-Code Syndrome-Decoding Physical Error Threshold Guard. |
| `C802` | `c802_intel_tdx_mrtd_rtmr_guard.py` | `general` | `model` | `self-built` | C802 [MODEL]: Intel TDX MRTD / RTMR Quote-Measurement Pinning Guard. |
| `C803` | `c803_riscv_pmp_enclave_isolation_guard.py` | `general` | `model` | `self-built` | C803 [MODEL]: RISC-V Keystone / PMP Enclave Physical-Memory Isolation Guard. |
| `C804` | `c804_pcie6_flit_ide_replay_guard.py` | `general` | `model` | `self-built` | C804 [MODEL]: PCIe 6.0 Flit-Mode IDE Link-Stream Anti-Replay Guard. |
| `C805` | `c805_zkml_onnx_op_completeness_guard.py` | `general` | `model` | `self-built` | C805 [MODEL]: zkML ONNX Operator-Constraint Completeness Guard. |
| `C806` | `c806_dpsgd_renyi_budget_accountant_guard.py` | `general` | `model` | `self-built` | C806 [MODEL]: DP-SGD Renyi Differential Privacy (RDP) Budget Accountant Guard. |
| `C807` | `c807_fl_secagg_dropout_mask_guard.py` | `general` | `model` | `self-built` | C807 [MODEL]: Federated Learning Secure-Aggregation Dropout-Mask Threshold Guard. |
| `C808` | `c808_erc4337_paymaster_malleability_guard.py` | `symmetric_hash` | `model` | `self-built` | C808 [MODEL]: ERC-4337 Account-Abstraction UserOp Paymaster Signature-Malleability Guard. |
| `C809` | `c809_eip4844_kzg_blob_versioned_hash_guard.py` | `general` | `model` | `self-built` | C809 [MODEL]: EIP-4844 KZG Blob Versioned-Hash Binding Guard. |
| `C810` | `c810_intent_fill_proof_replay_guard.py` | `general` | `model` | `self-built` | C810 [MODEL]: Cross-Chain Intent/Solver Fill-Proof Replay Guard. |
| `C811` | `c811_downfall_gds_avx_gather_guard.py` | `general` | `model` | `self-built` | C811 [MODEL]: Downfall / GDS AVX-Gather Stale-Register Microcode Mitigation Guard. |
| `C812` | `c812_spectre_v2_retbleed_ibpb_guard.py` | `hardware_faults` | `model` | `self-built` | C812 [MODEL]: Spectre-v2 / Retbleed IBPB & eIBRS Branch-Target Isolation Guard. |
| `C813` | `c813_zenbleed_inception_ret_guard.py` | `general` | `model` | `self-built` | C813 [MODEL]: Zenbleed / Inception Speculative Return-Stack Buffer (RSB) Guard. |
| `C814` | `c814_xwing_mlkem_x25519_combiner_guard.py` | `pqc_lattice` | `model` | `self-built` | C814 [MODEL]: X-Wing (ML-KEM-768 + X25519) Ciphertext-Binding Combiner Guard. |
| `C815` | `c815_slhdsa_fors_tree_collision_guard.py` | `general` | `model` | `self-built` | C815 [MODEL]: SLH-DSA (FIPS 205) FORS Tree-Index Domain-Separation Guard. |
| `C816` | `c816_ntru_ct_poly_mul_guard.py` | `ct_sidechannel` | `model` | `self-built` | C816 [MODEL]: NTRU Constant-Time Polynomial Multiplication Guard. |
| `C817` | `c817_spiffe_spire_svid_domain_guard.py` | `general` | `model` | `self-built` | C817 [MODEL]: SPIFFE / SPIRE SVID Workload-Identity Trust-Domain Pinning Guard. |
| `C818` | `c818_slsa_v1_provenance_builder_guard.py` | `general` | `model` | `self-built` | C818 [MODEL]: SLSA v1.0 Provenance Builder-ID & Artifact-Digest Verification Guard. |
| `C819` | `c819_aws_nitro_enclave_pcr_guard.py` | `general` | `model` | `self-built` | C819 [MODEL]: AWS Nitro Enclave PCR0 / PCR8 Attestation Pinning Guard. |
| `C820` | `c820_fido2_cross_origin_iframe_guard.py` | `general` | `model` | `self-built` | C820 [MODEL]: FIDO2 / WebAuthn Cross-Origin Iframe `crossOrigin` & Origin Guard. |
| `C821` | `c821_halo2_custom_gate_degree_guard.py` | `zk_verifiable` | `model` | `self-built` | C821 [MODEL]: Halo2 / PlonK Custom-Gate Degree-Bound & Selector Guard. |
| `C822` | `c822_zkvm_groth16_wrapper_input_guard.py` | `zk_verifiable` | `model` | `self-built` | C822 [MODEL]: zkVM Groth16 Wrapper-Verifier Public-Input Journal Hash Guard. |
| `C823` | `c823_fri_pcs_merkle_cap_guard.py` | `zk_verifiable` | `model` | `self-built` | C823 [MODEL]: FRI-PCS Merkle-Cap Opening & Path-Length Guard. |
| `C824` | `c824_mls_external_proposal_auth_guard.py` | `protocols_mpc` | `model` | `self-built` | C824 [MODEL]: MLS (RFC 9420) External-Proposal Sender-Auth & Policy Guard. |
| `C825` | `c825_megolm_ratchet_forward_secrecy_guard.py` | `general` | `model` | `self-built` | C825 [MODEL]: Matrix Megolm Session-Ratchet Forward-Secrecy Index Guard. |
| `C826` | `c826_sealed_sender_cert_expiry_guard.py` | `general` | `model` | `self-built` | C826 [MODEL]: Signal Sealed-Sender Certificate Expiry & Trust-Root Guard. |
| `C827` | `c827_confidential_space_oidc_hwmodel_guard.py` | `general` | `model` | `self-built` | C827 [MODEL]: Confidential Space OIDC `hwmodel` & `swname` Attestation Guard. |
| `C828` | `c828_tpm2_nv_monotonic_counter_guard.py` | `general` | `model` | `self-built` | C828 [MODEL]: TPM 2.0 `NV_WriteLock` Monotonic Rollback-Counter Guard. |
| `C829` | `c829_agentic_mcp_tool_schema_pin_guard.py` | `general` | `model` | `self-built` | C829 [MODEL]: Agentic MCP Tool-Schema Integrity & Rug-Pull Pinning Guard. |
| `C830` | `c830_pqc_hybrid_tls_keyshare_order_guard.py` | `pqc_lattice` | `model` | `self-built` | C830 [MODEL]: TLS 1.3 Hybrid PQ KeyShare Ordering & HelloRetryRequest Guard. |
| `C831` | `c831_mlkem_ek_modulus_check_guard.py` | `pqc_lattice` | `model` | `self-built` | C831 [MODEL]: ML-KEM (FIPS 203 Sec 7.2) Encapsulation-Key Modulus & Type Check Guard. |
| `C832` | `c832_mldsa_hedged_randomness_guard.py` | `pqc_lattice` | `model` | `self-built` | C832 [MODEL]: ML-DSA (FIPS 204) Hedged-Randomness Domain-Separation Guard. |
| `C833` | `c833_slhdsa_ht_root_binding_guard.py` | `protocols_mpc` | `model` | `self-built` | C833 [MODEL]: SLH-DSA (FIPS 205) Hypertree Root-Binding Verification Guard. |
| `C834` | `c834_erc4337_valid_until_after_guard.py` | `symmetric_hash` | `model` | `self-built` | C834 [MODEL]: ERC-4337 EntryPoint `validAfter` / `validUntil` Time-Range Guard. |
| `C835` | `c835_bls12381_sync_committee_subgroup_guard.py` | `general` | `model` | `self-built` | C835 [MODEL]: BLS12-381 Sync-Committee Aggregate Pubkey Subgroup & Infinity Guard. |
| `C836` | `c836_l1_to_l2_message_nonce_guard.py` | `general` | `model` | `self-built` | C836 [MODEL]: Cross-Rollup L1-to-L2 Message-Nonce Monotonicity Guard. |
| `C837` | `c837_fulcio_oidc_issuer_subject_guard.py` | `ct_sidechannel` | `model` | `self-built` | C837 [MODEL]: Sigstore Fulcio OIDC `issuer` & `subject` SAN Pinning Guard. |
| `C838` | `c838_spiffe_jwt_svid_aud_exp_guard.py` | `symmetric_hash` | `model` | `self-built` | C838 [MODEL]: SPIFFE JWT-SVID `aud` & `exp` Validation Guard. |
| `C839` | `c839_ssh_krl_revoked_serial_guard.py` | `protocols_mpc` | `model` | `self-built` | C839 [MODEL]: SSH `RevokedKeys` KRL Serial-Number & Key-Hash Guard. |
| `C840` | `c840_cosign_keyless_rekor_bundle_guard.py` | `general` | `model` | `self-built` | C840 [MODEL]: Cosign Keyless Bundle Verification (OIDC + Rekor + Artifact Digest). |
| `C841` | `c841_sev_snp_policy_debug_vmpl_guard.py` | `hardware_faults` | `model` | `self-built` | C841 [MODEL]: AMD SEV-SNP `SNP_REPORT` `POLICY.DEBUG == 0` & `VMPL == 0` Guard. |
| `C842` | `c842_sgx_mrsigner_isvsvn_guard.py` | `hardware_faults` | `model` | `self-built` | C842 [MODEL]: Intel SGX `MRSIGNER` & `ISVSVN` Minimum-Version Guard. |
| `C843` | `c843_puf_helper_data_mac_guard.py` | `symmetric_hash` | `model` | `self-built` | C843 [MODEL]: Hardware PUF Helper-Data Fuzzy-Extractor MAC Integrity Guard. |
| `C844` | `c844_http_msg_sig_rfc9421_guard.py` | `general` | `model` | `self-built` | C844 [MODEL]: HTTP Message Signatures (RFC 9421) Covered-Component Guard. |
| `C845` | `c845_oauth21_par_request_uri_guard.py` | `protocols_mpc` | `model` | `self-built` | C845 [MODEL]: OAuth 2.1 PAR (RFC 9126) `request_uri` Single-Use & Client-Binding Guard. |
| `C846` | `c846_acme_key_authorization_guard.py` | `general` | `model` | `self-built` | C846 [MODEL]: ACME (RFC 8555) `keyAuthorization` Token-Binding Guard. |
| `C847` | `c847_frodokem_matrix_a_domain_guard.py` | `general` | `model` | `self-built` | C847 [MODEL]: FrodoKEM Matrix-A Seed-Domain Separation Guard. |
| `C848` | `c848_plonk_public_inputs_order_guard.py` | `zk_verifiable` | `model` | `self-built` | C848 [MODEL]: PlonK / Halo2 `public_inputs` Transcript-Order Binding Guard. |
| `C849` | `c849_verkle_ipa_update_binding_guard.py` | `general` | `model` | `self-built` | C849 [MODEL]: Verkle-Tree IPA Commitment-Update Binding Guard. |
| `C850` | `c850_ct_constant_time_memzero_guard.py` | `ct_sidechannel` | `model` | `self-built` | C850 [MODEL]: Constant-Time Secret-Buffer Zeroization (`explicit_bzero` / `memzero`) Guard. |
| `C851` | `c851_sigstore_sbom_digest_pin_guard.py` | `web3_supply_ai` | `model` | `self-built` | C851 [MODEL]: Sigstore SBOM Attestation Digest-Pinning Guard. |
| `C852` | `c852_tuf_delegation_path_glob_guard.py` | `web3_supply_ai` | `model` | `self-built` | C852 [MODEL]: TUF Delegation Path-Pattern & Threshold-Role Guard. |
| `C853` | `c853_eip712_verifying_contract_guard.py` | `ct_sidechannel` | `model` | `self-built` | C853 [MODEL]: EIP-712 `verifyingContract` Domain-Separator Binding Guard. |
| `C854` | `c854_differential_privacy_clip_norm_guard.py` | `web3_supply_ai` | `model` | `self-built` | C854 [MODEL]: Differential Privacy Per-Sample Gradient L2-Norm Clipping Guard. |
| `C855` | `c855_federated_learning_krum_byzantine_guard.py` | `web3_supply_ai` | `model` | `self-built` | C855 [MODEL]: Federated Learning Byzantine-Robust Median Aggregation Guard. |
| `C856` | `c856_hw_clock_glitch_dual_rail_guard.py` | `hardware_faults` | `model` | `self-built` | C856 [MODEL]: Hardware Clock-Glitch Dual-Rail Counter Redundancy Guard. |
| `C857` | `c857_hw_laser_fi_redundant_verify_guard.py` | `hardware_faults` | `model` | `self-built` | C857 [MODEL]: Hardware Laser Fault-Injection Redundant-Execution Guard. |
| `C858` | `c858_sgx_epid_dcap_tcb_status_guard.py` | `hardware_faults` | `model` | `self-built` | C858 [MODEL]: Intel SGX DCAP Quote `TCB_STATUS` Up-to-Date Policy Guard. |
| `C859` | `c859_sev_snp_guest_vmsa_digest_guard.py` | `hardware_faults` | `model` | `self-built` | C859 [MODEL]: AMD SEV-SNP Guest `MEASUREMENT` & `VMSA` Launch-Digest Guard. |
| `C860` | `c860_pkcs11_cka_extractable_policy_guard.py` | `hardware_faults` | `model` | `self-built` | C860 [MODEL]: PKCS#11 HSM `CKA_EXTRACTABLE=False` & `CKA_SENSITIVE=True` Policy Guard. |
| `C861` | `c861_plonk_copy_constraint_wiring_guard.py` | `zk_verifiable` | `model` | `self-built` | C861: PlonK copy-constraint grand-product permutation argument over GF(p). |
| `C862` | `c862_groth16_ic_length_match_guard.py` | `zk_verifiable` | `model` | `self-built` | C862: Groth16 IC linear combination and input-length verification. |
| `C863` | `c863_halo2_lookup_table_range_guard.py` | `zk_verifiable` | `model` | `self-built` | C863: Halo2 lookup argument multiset grand-product verification. |
| `C864` | `c864_nova_ivc_step_counter_guard.py` | `zk_verifiable` | `model` | `self-built` | C864: Nova IVC relaxed R1CS folding step verification. |
| `C865` | `c865_stark_air_transition_degree_guard.py` | `zk_verifiable` | `model` | `self-built` | C865: STARK AIR transition degree and FRI folding consistency check. |
| `C866` | `c866_ethereum_ecrecover_nonzero_guard.py` | `web3_supply_ai` | `model` | `library` | C866: Ethereum ecrecover secp256k1 ECDSA verification and zero-address guard. |
| `C867` | `c867_erc2612_permit_deadline_nonce_guard.py` | `web3_supply_ai` | `model` | `library` | C867: ERC-2612 EIP-712 Permit digest, ECDSA verification, nonce, and deadline. |
| `C868` | `c868_eip712_salt_domain_collision_guard.py` | `web3_supply_ai` | `model` | `library` | C868: EIP-712 domain separator with salt and cross-chain ECDSA verification. |
| `C869` | `c869_sigstore_tlog_checkpoint_cosig_guard.py` | `web3_supply_ai` | `model` | `library` | C869: Sigstore transparency log checkpoint Ed25519 cosignature verification. |
| `C870` | `c870_tuf_root_rotation_threshold_guard.py` | `web3_supply_ai` | `model` | `library` | C870: TUF root rotation threshold Ed25519 signature verification. |
| `C871` | `c871_oauth_pkce_downgrade_replay_guard.py` | `general` | `model` | `self-built` | C871: OAuth 2.0 PKCE S256 code_challenge verification and replay guard. |
| `C872` | `c872_jwt_kid_traversal_key_confusion_guard.py` | `rsa_factoring` | `model` | `library` | C872: JWT kid allowlist and asymmetric EdDSA verification (no HS256 confusion). |
| `C873` | `c873_tls_0rtt_session_ticket_replay_guard.py` | `protocols_mpc` | `model` | `library` | C873: TLS 1.3 0-RTT session ticket AEAD decryption and single-use replay guard. |
| `C874` | `c874_rowhammer_rsa_crt_fault_guard.py` | `rsa_factoring` | `model` | `library` | C874: RSA-CRT signing with Bellcore fault-attack verification. |
| `C875` | `c875_intel_tdx_tdreport_mrtd_rtmr_guard.py` | `general` | `model` | `library` | C875: Intel TDX TDREPORT MRTD/RTMR measurement and Ed25519 quote verification. |
| `C876` | `c876_riscv_pmp_lock_tor_bypass_guard.py` | `general` | `model` | `self-built` | C876: RISC-V PMP lock-bit and TOR/NAPOT range-matching enforcement. |
| `C877` | `c877_erc4337_paymaster_domain_guard.py` | `symmetric_hash` | `model` | `library` | C877: ERC-4337 Paymaster domain-separated UserOperation ECDSA verification. |
| `C878` | `c878_optimistic_bridge_challenge_window_guard.py` | `general` | `model` | `self-built` | C878: Optimistic bridge Merkle inclusion proof and challenge-window guard. |
| `C879` | `c879_ai_agent_capability_token_guard.py` | `general` | `model` | `self-built` | C879: AI agent capability token with HMAC-SHA256 caveat attenuation. |
| `C880` | `c880_frost_commitment_reuse_binding_guard.py` | `general` | `model` | `self-built` | C880: FROST threshold Schnorr commitment binding and nonce-reuse guard. |
| `C881` | `c881_threshold_ecdsa_mta_abort_guard.py` | `ecc_dlog` | `model` | `self-built` | C881: Threshold ECDSA MtA share conversion and abort-on-fault guard. |
| `C882` | `c882_webauthn_backup_signcount_guard.py` | `protocols_mpc` | `model` | `library` | C882: WebAuthn P-256 assertion verification and signCount monotonicity guard. |
| `C883` | `c883_kzg_degree_bound_forge_attack.py` | `general` | `attack` | `library` | C883: KZG polynomial commitment degree-bound forge attack over BLS12-381. |
| `C884` | `c884_hypernova_crossterm_omission_attack.py` | `zk_verifiable` | `attack` | `self-built` | C884: HyperNova / Nova cross-term omission attack. |
| `C885` | `c885_zkvm_memory_timestamp_forge_attack.py` | `general` | `attack` | `self-built` | C885: zkVM memory-checking timestamp forge attack. |
| `C886` | `c886_spectre_v1_bounds_bypass_attack.py` | `hardware_faults` | `attack` | `self-built` | C886: Spectre-v1 bounds-bypass speculative cache side-channel attack. |
| `C887` | `c887_branchy_montgomery_ladder_leak_attack.py` | `general` | `attack` | `self-built` | C887: Branchy square-and-multiply exponentiation timing/power leak attack. |
| `C888` | `c888_aes_t_table_cache_leak_attack.py` | `symmetric_hash` | `attack` | `self-built` | C888: AES T-table cache-line timing leak attack. |
| `C889` | `c889_hybrid_kem_combiner_confusion_attack.py` | `general` | `attack` | `self-built` | C889: Hybrid KEM combiner confusion attack (missing ciphertext binding). |
| `C890` | `c890_falcon_rejection_timing_leak_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C890: Falcon Gaussian rejection-sampling timing leak attack. |
| `C891` | `c891_lms_xmss_state_reuse_attack.py` | `general` | `attack` | `self-built` | C891: LMS/XMSS WOTS+ one-time signature state reuse attack. |
| `C892` | `c892_ed25519_small_order_malleability_attack.py` | `ecc_dlog` | `attack` | `library` | C892: Ed25519 signature malleability (S >= L) attack. |
| `C893` | `c893_bls12_381_dst_collision_attack.py` | `general` | `attack` | `library` | C893: BLS12-381 domain separation tag (DST) collision attack. |
| `C894` | `c894_x25519_all_zero_shared_secret_attack.py` | `ecc_dlog` | `attack` | `library` | C894: X25519 all-zero shared secret (low-order point) attack. |
| `C895` | `c895_rsa_oaep_mgf1_truncation_attack.py` | `rsa_factoring` | `attack` | `library` | C895: RSA-OAEP MGF1 label/truncation mismatch attack. |
| `C896` | `c896_rsa_pkcs1_padding_oracle.py` | `rsa_factoring` | `model` | `self-built` | C896: RSA PKCS#1 v1.5 Bleichenbacher padding oracle attack. |
| `C897` | `c897_aes_gcm_non96_iv_collision_attack.py` | `symmetric_hash` | `attack` | `library` | C897: AES-GCM non-96-bit IV length policy and GHASH J0 guard. |
| `C898` | `c898_hash_domain_suffix_extension_attack.py` | `general` | `attack` | `self-built` | C898: Hash domain concatenation ambiguity (suffix-extension) attack. |
| `C899` | `c899_kdf_memory_cost_downgrade_attack.py` | `symmetric_hash` | `attack` | `library` | C899: KDF memory/iteration cost downgrade attack. |
| `C900` | `c900_csprng_fork_pid_prediction_attack.py` | `general` | `attack` | `self-built` | C900: CSPRNG fork/PID-seeded state prediction attack. |
| `C901` | `c901_delegatecall_storage_collision_attack.py` | `general` | `attack` | `self-built` | C901: EVM delegatecall proxy storage-slot collision attack. |
| `C902` | `c902_slsa_materials_substitution_attack.py` | `general` | `attack` | `library` | C902: SLSA provenance materials digest substitution attack. |
| `C903` | `c903_saml_xsw_wrapping_attack.py` | `general` | `attack` | `library` | C903: SAML XML Signature Wrapping (XSW) assertion-binding attack. |
| `C904` | `c904_oauth_redirect_open_redirect_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C904: OAuth redirect_uri prefix-match open-redirect attack. |
| `C905` | `c905_voltage_glitch_gcm_tag_attack.py` | `hardware_faults` | `attack` | `library` | C905: Voltage-glitch AES-GCM tag comparison bypass attack. |
| `C906` | `c906_pcie_ide_replay_rollback_attack.py` | `general` | `attack` | `library` | C906: PCIe IDE TLP replay/rollback attack with AES-GCM counter guard. |
| `C907` | `c907_ml_dsa_context_stripping_attack.py` | `general` | `attack` | `library` | C907: ML-DSA (FIPS 204) context-string stripping attack. |
| `C908` | `c908_mls_treekem_unmerged_leaf_desync_attack.py` | `symmetric_hash` | `attack` | `self-built` | C908: MLS TreeKEM unmerged-leaf epoch transcript desync attack. |
| `C909` | `c909_noise_prologue_bypass_mitm_attack.py` | `general` | `attack` | `self-built` | C909: Noise Protocol prologue bypass MITM attack. |
| `C910` | `c910_fiat_shamir_transcript_grinding_attack.py` | `symmetric_hash` | `attack` | `self-built` | C910: Fiat-Shamir weak transcript grinding attack. |
| `C911` | `c911_evm_precompile_oog_silent_fail_attack.py` | `general` | `attack` | `self-built` | C911: EVM precompile out-of-gas (OOG) silent failure attack. |
| `C912` | `c912_eip4844_blob_kzg_versioned_hash_attack.py` | `general` | `attack` | `self-built` | C912: EIP-4844 blob KZG versioned hash binding attack. |
| `C913` | `c913_sev_tdx_host_rollback_attack.py` | `general` | `attack` | `library` | C913: SEV-SNP / TDX host rollback attack with AES-GCM and monotonic counter. |
| `C914` | `c914_arm_cca_realm_token_substitution_attack.py` | `general` | `attack` | `library` | C914: ARM CCA Realm attestation token substitution attack. |
| `C915` | `c915_rsa_sliding_window_flush_reload.py` | `rsa_factoring` | `model` | `self-built` | C915: RSA sliding-window Flush+Reload side-channel attack. |
| `C916` | `c916_mcp_tool_poisoning_rug_pull_attack.py` | `general` | `attack` | `self-built` | C916: MCP tool-poisoning rug-pull manifest hash mismatch attack. |
| `C917` | `c917_rag_indirect_prompt_injection_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C917: RAG indirect prompt injection trust-boundary HMAC guard. |
| `C918` | `c918_model_weight_pickle_rce_attack.py` | `general` | `attack` | `self-built` | C918: Model weight pickle RCE vs HMAC-verified SafeTensors header. |
| `C919` | `c919_compiler_o2_ct_branch_elimination.py` | `ct_sidechannel` | `model` | `self-built` | C919: Compiler -O2 constant-time branch elimination vs bitwise mask select. |
| `C920` | `c920_spectre_rsb_underflow_attack.py` | `hardware_faults` | `attack` | `self-built` | C920: Spectre-RSB underflow speculative return-target hijacking attack. |
| `C921` | `c921_oidc_id_token_nonce_omission_attack.py` | `general` | `attack` | `library` | C921: OIDC id_token nonce omission replay attack. |
| `C922` | `c922_webauthn_rpid_hash_subdomain_attack.py` | `protocols_mpc` | `attack` | `self-built` | C922: WebAuthn rpIdHash subdomain mismatch attack. |
| `C923` | `c923_cors_null_origin_credentials_leak_attack.py` | `general` | `attack` | `self-built` | C923: CORS Origin: null with Allow-Credentials leak attack. |
| `C924` | `c924_gha_pull_request_target_artifact_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C924: GitHub Actions pull_request_target untrusted checkout attack. |
| `C925` | `c925_imdsv1_ssrf_token_exfil_attack.py` | `general` | `attack` | `self-built` | C925: AWS IMDSv1 SSRF credential exfiltration vs IMDSv2 session-token guard. |
| `C926` | `c926_k8s_sa_jwt_audience_confusion_attack.py` | `symmetric_hash` | `attack` | `library` | C926: Kubernetes ServiceAccount JWT audience confusion attack. |
| `C927` | `c927_ckks_approx_decryption_key_recovery_attack.py` | `pqc_lattice` | `attack` | `self-built` | C927: CKKS approximate decryption key-recovery (Li-Micciancio) attack. |
| `C928` | `c928_bfv_noise_budget_overflow_attack.py` | `general` | `attack` | `self-built` | C928: BFV homomorphic noise-budget overflow attack. |
| `C929` | `c929_dkg_rogue_key_biasing_attack.py` | `general` | `attack` | `self-built` | C929: DKG rogue-key biasing attack (missing proof-of-possession). |
| `C930` | `c930_feldman_vss_share_substitution_attack.py` | `symmetric_hash` | `attack` | `self-built` | C930: Feldman VSS share substitution attack. |
| `C931` | `c931_x509_name_constraints_sct_bypass_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C931: X.509 NameConstraints SAN bypass attack. |
| `C932` | `c932_dnssec_ds_chain_stripping_attack.py` | `general` | `attack` | `library` | C932: DNSSEC DS delegation-chain stripping attack. |
| `C933` | `c933_deterministic_db_frequency_leak_attack.py` | `general` | `attack` | `library` | C933: Deterministic DB encryption frequency leakage vs randomized AES-GCM. |
| `C934` | `c934_crime_breach_compression_oracle_attack.py` | `general` | `attack` | `library` | C934: CRIME/BREACH HTTP compression-length oracle attack. |
| `C935` | `c935_pqxdh_opk_exhaustion_downgrade.py` | `ecc_dlog` | `model` | `self-built` | C935: PQXDH one-time prekey (OPK) exhaustion downgrade attack. |
| `C936` | `c936_double_ratchet_max_skip_dos.py` | `protocols_mpc` | `model` | `self-built` | C936: Double Ratchet MAX_SKIP DoS attack. |
| `C937` | `c937_ble_knob_entropy_downgrade_attack.py` | `protocols_mpc` | `attack` | `self-built` | C937: BLE KNOB (Key Negotiation of Bluetooth) entropy downgrade attack. |
| `C938` | `c938_wpa3_dragonblood_timing_leak_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C938: WPA3 Dragonblood SAE hunting-and-pecking timing leak attack. |
| `C939` | `c939_rpki_roa_maxlength_hijack_attack.py` | `general` | `attack` | `self-built` | C939: RPKI ROA maxLength BGP sub-prefix hijack attack. |
| `C940` | `c940_quic_address_amplification_attack.py` | `protocols_mpc` | `attack` | `self-built` | C940: QUIC unvalidated-address amplification attack and 3x-cap guard. |
| `C941` | `c941_dependency_confusion_registry_attack.py` | `general` | `attack` | `self-built` | C941: Dependency confusion public-registry hijack attack. |
| `C942` | `c942_mutable_git_tag_hijack_attack.py` | `protocols_mpc` | `attack` | `self-built` | C942: Mutable Git tag hijack vs immutable commit OID pinning. |
| `C943` | `c943_mxss_parser_differential_attack.py` | `general` | `attack` | `self-built` | C943: mXSS parser differential vs canonical DOM + CSP hash guard. |
| `C944` | `c944_postmessage_origin_wildcard_attack.py` | `general` | `attack` | `self-built` | C944: postMessage wildcard targetOrigin leak vs exact origin pinning. |
| `C945` | `c945_seccomp_toctou_pointer_race_attack.py` | `ecc_dlog` | `attack` | `self-built` | C945: Seccomp TOCTOU user-pointer race vs kernel-copied buffer guard. |
| `C946` | `c946_container_cgroup_release_agent_escape.py` | `general` | `model` | `self-built` | C946: Container cgroup release_agent escape vs CAP_SYS_ADMIN drop guard. |
| `C947` | `c947_5g_suci_null_scheme_downgrade_attack.py` | `general` | `attack` | `library` | C947: 5G SUCI null-scheme downgrade attack vs ECIES Profile A guard. |
| `C948` | `c948_emv_unpredictable_number_replay_attack.py` | `hardware_faults` | `attack` | `self-built` | C948: EMV Unpredictable Number (UN) replay vs CSPRNG UN guard. |
| `C949` | `c949_c2pa_hard_binding_hash_mismatch_attack.py` | `general` | `attack` | `library` | C949: C2PA hard-binding asset hash mismatch attack. |
| `C950` | `c950_hls_ext_x_key_ssrf_attack.py` | `general` | `attack` | `self-built` | C950: HLS #EXT-X-KEY URI SSRF attack and scheme/host guard. |
| `C951` | `c951_polyglot_png_zip_confusion.py` | `protocols_mpc` | `model` | `self-built` | C951: Polyglot PNG+ZIP parser confusion attack. |
| `C952` | `c952_trojan_source_bidi_override_attack.py` | `general` | `attack` | `self-built` | C952: Trojan Source Unicode BiDi override (U+202E) attack. |
| `C953` | `c953_curve25519_cofactor8_torsion_leak_attack.py` | `general` | `attack` | `library` | C953: Curve25519 cofactor-8 torsion leak vs RFC 7748 clamped X25519 guard. |
| `C954` | `c954_ieee754_subnormal_timing_leak.py` | `ct_sidechannel` | `model` | `self-built` | C954: IEEE-754 subnormal floating-point timing leak vs fixed-point guard. |
| `C955` | `c955_starttls_buffer_injection.py` | `protocols_mpc` | `model` | `self-built` | C955: STARTTLS plaintext buffer injection attack. |
| `C956` | `c956_http2_continuation_flood.py` | `general` | `model` | `self-built` | C956: HTTP/2 CONTINUATION flood DoS attack and frame-limit guard. |
| `C957` | `c957_ntp_clock_stepback_replay_attack.py` | `general` | `attack` | `library` | C957: NTP clock step-back replay attack vs NTS AEAD + monotonicity guard. |
| `C958` | `c958_pte_bitflip_smep_smap_attack.py` | `general` | `attack` | `self-built` | C958: Page-table entry (PTE) U/S & NX bitflip SMEP/SMAP bypass attack. |
| `C959` | `c959_utf8_overlong_encoding_traversal.py` | `rsa_factoring` | `model` | `self-built` | C959: UTF-8 overlong encoding path-traversal attack. |
| `C960` | `c960_zip_slip_symlink_escape.py` | `general` | `model` | `self-built` | C960: Zip-Slip path traversal and symlink escape attack. |
| `C961` | `c961_roca_weak_prime_fingerprint_attack.py` | `general` | `attack` | `self-built` | C961: ROCA (CVE-2017-15361) weak-prime fingerprint detection. |
| `C962` | `c962_aead_invisible_salamanders_key_commit_attack.py` | `symmetric_hash` | `attack` | `library` | C962: AEAD Invisible Salamanders key-commitment failure attack. |
| `C963` | `c963_dns_rebinding_ttl0_ssrf_attack.py` | `general` | `attack` | `self-built` | C963: DNS rebinding TTL=0 SSRF attack and IP-pinning guard. |
| `C964` | `c964_tcp_offpath_blind_rst_injection_attack.py` | `general` | `attack` | `self-built` | C964: TCP off-path blind RST injection vs RFC 5961 exact-SEQ + PRF ISN guard. |
| `C965` | `c965_cold_boot_dram_remanence_attack.py` | `protocols_mpc` | `attack` | `library` | C965: Cold-boot DRAM remanence vs AES-GCM memory encryption + zeroization. |
| `C966` | `c966_thunderbolt_preboot_dma_evil_maid.py` | `protocols_mpc` | `model` | `self-built` | C966: Thunderbolt pre-boot DMA evil-maid attack vs IOMMU/DMAR guard. |
| `C967` | `c967_rsa_crt_qinv_sign_leak_attack.py` | `rsa_factoring` | `attack` | `library` | C967: RSA-CRT qinv fault leak (gcd(sig^e - m, n) -> p) vs post-sign verify. |
| `C968` | `c968_boneh_durfee_lattice_bound_attack.py` | `pqc_lattice` | `attack` | `self-built` | C968: Boneh-Durfee small private exponent (d < N^0.292) attack. |
| `C969` | `c969_rsa_partial_key_exposure.py` | `rsa_factoring` | `model` | `self-built` | C969: RSA partial key exposure (d LSBs) attack. |
| `C970` | `c970_pkcs1_digestinfo_null_injection_attack.py` | `general` | `attack` | `self-built` | C970: PKCS#1 v1.5 DigestInfo ASN.1 NULL-parameter injection attack. |
| `C971` | `c971_rsa_multiprime_unbalanced_factor_attack.py` | `rsa_factoring` | `attack` | `self-built` | C971: RSA multi-prime unbalanced factor attack. |
| `C972` | `c972_ecdsa_minerva_k_bitlength_bias_attack.py` | `ecc_dlog` | `attack` | `self-built` | C972: ECDSA Minerva nonce k bitlength timing bias attack. |
| `C973` | `c973_sm2_ecdsa_cross_curve_key_reuse_attack.py` | `ecc_dlog` | `attack` | `library` | C973: SM2 / ECDSA cross-curve key reuse guard. |
| `C974` | `c974_weierstrass_quadratic_twist_dlog.py` | `ecc_dlog` | `model` | `self-built` | C974: Weierstrass quadratic-twist invalid-curve point validation attack. |
| `C975` | `c975_bls12_381_naive_rogue_key_attack.py` | `general` | `attack` | `self-built` | C975: BLS12-381 naive rogue-key aggregation vs hash-coefficient weighting. |
| `C976` | `c976_ed25519ph_pure_domain_confusion_attack.py` | `ecc_dlog` | `attack` | `library` | C976: Ed25519ph vs pure Ed25519 domain separation attack. |
| `C977` | `c977_aes_gcm_siv_nonce_misuse_ghash_attack.py` | `symmetric_hash` | `attack` | `library` | C977: AES-GCM nonce-reuse XOR leak vs AES-GCM-SIV synthetic nonce guard. |
| `C978` | `c978_rsa_pss_zero_salt_deterministic_attack.py` | `rsa_factoring` | `attack` | `library` | C978: RSA-PSS zero-salt deterministic signature vs random-salt PSS guard. |
| `C979` | `c979_manger_oaep_b_oracle.py` | `rsa_factoring` | `model` | `self-built` | C979: Manger's RSA-OAEP B-oracle attack vs constant-time uniform error. |
| `C980` | `c980_iot_batch_gcd_shared_prime_attack.py` | `rsa_factoring` | `attack` | `self-built` | C980: IoT batch-GCD shared-prime RSA factoring attack. |
| `C981` | `c981_rsa_small_crt_dp_exponent.py` | `rsa_factoring` | `model` | `self-built` | C981: RSA small CRT exponent dp factoring attack. |
| `C982` | `c982_franklin_reiter_linear_pad.py` | `rsa_factoring` | `model` | `self-built` | C982: Franklin-Reiter related-message attack (e=3, m2 = m1 + 1). |
| `C983` | `c983_ecdsa_zero_r_s_check_omission_attack.py` | `ecc_dlog` | `attack` | `library` | C983: ECDSA r=0 / s=0 range-check omission attack. |
| `C984` | `c984_ecdsa_ladderleak_fourier_bias.py` | `ecc_dlog` | `model` | `self-built` | C984: ECDSA LadderLeak sub-bit Fourier bias attack. |
| `C985` | `c985_secp256k1_glv_endomorphism_fault_attack.py` | `ecc_dlog` | `attack` | `self-built` | C985: secp256k1 GLV endomorphism parameter verification. |
| `C986` | `c986_brainpool_a_minus3_jacobian_mismatch_attack.py` | `general` | `attack` | `self-built` | C986: Brainpool a != -3 Jacobian doubling formula mismatch attack. |
| `C987` | `c987_ed448_cofactor4_torsion_injection_attack.py` | `ecc_dlog` | `attack` | `library` | C987: Ed448 cofactor-4 torsion injection and signature verification. |
| `C988` | `c988_aes_xts_sector_tweak_reuse_attack.py` | `symmetric_hash` | `attack` | `library` | C988: AES-XTS sector tweak reuse attack. |
| `C989` | `c989_poly1305_s_carry_wrap_attack.py` | `symmetric_hash` | `attack` | `library` | C989: Poly1305 final (a + s) mod 2^128 carry-wrap bug + RFC 8439 vector. |
| `C990` | `c990_hmac_long_key_prehash_skip_attack.py` | `symmetric_hash` | `attack` | `self-built` | C990: HMAC long-key (> block_size) prehash-skip attack + RFC 4231 Case 6. |
| `C991` | `c991_cbc_mac_variable_length_extension_attack.py` | `symmetric_hash` | `attack` | `library` | C991: CBC-MAC variable-length extension attack vs HMAC-SHA256. |
| `C992` | `c992_mlkem_fo_reencryption_skip_attack.py` | `pqc_lattice` | `attack` | `library` | C992: ML-KEM Fujisaki-Okamoto (FO) re-encryption check skip attack. |
| `C993` | `c993_mldsa_z_norm_bound_omission_attack.py` | `pqc_lattice` | `attack` | `library` | C993: ML-DSA (Dilithium) \|\|z\|\|_inf < gamma1 - beta norm-bound omission. |
| `C994` | `c994_slhdsa_wots_checksum_omission_attack.py` | `pqc_lattice` | `attack` | `self-built` | C994: SLH-DSA (SPHINCS+) WOTS+ checksum omission forgery attack. |
| `C995` | `c995_r1cs_booleanity_omission.py` | `zk_verifiable` | `model` | `self-built` | C995: R1CS booleanity constraint (x * (1 - x) == 0) omission attack. |
| `C996` | `c996_groth16_alpha_beta_rerandomize_attack.py` | `zk_verifiable` | `attack` | `self-built` | C996: Groth16 proof rerandomization malleability attack. |
| `C997` | `c997_circom_unassigned_output_signal.py` | `zk_verifiable` | `model` | `self-built` | C997: Circom unassigned output signal (<-- without ===) attack. |
| `C998` | `c998_div_early_exit_timing_leak.py` | `ct_sidechannel` | `model` | `self-built` | C998: Hardware div early-exit timing leak vs Barrett constant-time reduction. |
| `C999` | `c999_stlf_4k_aliasing_stall.py` | `general` | `model` | `self-built` | C999: Store-to-load forwarding (STLF) 4K-aliasing timing stall attack. |
| `C1000` | `c1000_zero_value_mul_fastpath.py` | `general` | `model` | `self-built` | C1000: Zero-value multiplication fast-path timing leak attack. |
| `C1001` | `c1001_ssh_terrapin_prefix_truncation.py` | `protocols_mpc` | `model` | `self-built` | C1001: SSH Terrapin (CVE-2023-48795) prefix-truncation attack. |
| `C1002` | `c1002_oauth2_dpop_ath_omission_attack.py` | `protocols_mpc` | `attack` | `library` | C1002: OAuth 2.0 DPoP (RFC 9449) ath access-token hash omission + vector. |
| `C1003` | `c1003_spdm_vca_transcript_downgrade_attack.py` | `general` | `attack` | `library` | C1003: SPDM VCA transcript downgrade attack vs Ed25519 transcript binding. |
| `C1004` | `c1004_emfi_aes_rcon_round9_key_recovery_attack.py` | `symmetric_hash` | `attack` | `library` | C1004: EMFI AES Round-9 Differential Fault Analysis (DFA) attack. |
| `C1005` | `c1005_riscv_mstatus_mprv_privilege_escalation.py` | `general` | `model` | `self-built` | C1005: RISC-V mstatus.MPRV privilege-escalation guard. |
| `C1006` | `c1006_pcie_acs_p2p_iommu_bypass.py` | `general` | `model` | `self-built` | C1006: PCIe ACS P2P IOMMU bypass attack and ACS enforcement guard. |
| `C1007` | `c1007_http_cl_te_request_smuggling.py` | `general` | `model` | `self-built` | C1007: HTTP CL.TE request smuggling attack and RFC 9112 rejection guard. |
| `C1008` | `c1008_ssrf_ipv6_mapped_loopback_bypass.py` | `general` | `model` | `self-built` | C1008: SSRF IPv6-mapped IPv4 loopback (::ffff:127.0.0.1) bypass attack. |
| `C1009` | `c1009_jwt_jku_ssrf_jwk_injection_attack.py` | `symmetric_hash` | `attack` | `library` | C1009: JWT jku SSRF and embedded jwk header injection attack. |
| `C1010` | `c1010_evm_create2_metamorphic_swap_attack.py` | `general` | `attack` | `self-built` | C1010: EVM CREATE2 metamorphic contract swap attack. |
| `C1011` | `c1011_erc4626_first_depositor_inflation.py` | `symmetric_hash` | `model` | `self-built` | C1011: ERC-4626 first-depositor vault share inflation attack. |
| `C1012` | `c1012_mcp_sampling_elicitation_exfil.py` | `general` | `model` | `self-built` | C1012: MCP sampling/elicitation prompt exfiltration guard. |
| `C1013` | `c1013_blake2s_tree_node_depth_confusion_attack.py` | `general` | `attack` | `self-built` | C1013: BLAKE2s tree-hashing node_depth/node_offset confusion + RFC 7693 KAT. |
| `C1014` | `c1014_ascon_sponge_nonce_misuse_state_attack.py` | `general` | `attack` | `self-built` | C1014: Ascon sponge nonce-misuse keystream XOR leak attack. |
| `C1015` | `c1015_hkdf_extract_salt_omission_attack.py` | `ct_sidechannel` | `attack` | `library` | C1015: HKDF-Extract salt omission vs RFC 5869 Test Case 1. |
| `C1016` | `c1016_kyber_ek_coeff_overflow_ntt.py` | `pqc_lattice` | `model` | `library` | C1016: ML-KEM (Kyber) 12-bit NTT coefficient overflow (>= 3329) model. |
| `C1017` | `c1017_dilithium_sampleinball_bias.py` | `pqc_lattice` | `model` | `self-built` | C1017: Dilithium SampleInBall Fisher-Yates modulo-bias attack. |
| `C1018` | `c1018_mceliece_berlekamp_massey_timing.py` | `ct_sidechannel` | `model` | `self-built` | C1018: Classic McEliece Berlekamp-Massey syndrome-decoding timing leak. |
| `C1019` | `c1019_halo2_advice_unconstrained_cell.py` | `zk_verifiable` | `model` | `self-built` | C1019: Halo2 advice-column unconstrained cell attack. |
| `C1020` | `c1020_stark_deep_ali_z_in_domain_attack.py` | `zk_verifiable` | `attack` | `self-built` | C1020: STARK DEEP-ALI out-of-domain z-in-domain attack. |
| `C1021` | `c1021_recursive_snark_pasta_field_wrap_attack.py` | `symmetric_hash` | `attack` | `self-built` | C1021: Recursive SNARK Pasta (Pallas/Vesta) cross-field wraparound attack. |
| `C1022` | `c1022_int_min_abs_signedness_overflow.py` | `general` | `model` | `self-built` | C1022: INT_MIN abs(-2^31) signedness overflow attack. |
| `C1023` | `c1023_yaml_python_object_deser_rce_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C1023: YAML !!python/object/apply deserialization RCE attack. |
| `C1024` | `c1024_unicode_nfkc_kelvin_auth_bypass_attack.py` | `general` | `attack` | `self-built` | C1024: Unicode NFKC Kelvin sign (U+212A) auth/allowlist bypass attack. |
| `C1025` | `c1025_avx512_frequency_throttling_leak.py` | `general` | `model` | `self-built` | C1025: AVX-512 frequency-throttling power/timing leak attack. |
| `C1026` | `c1026_portsmash_btb_smt_contention.py` | `general` | `model` | `self-built` | C1026: PortSmash SMT execution-port contention side-channel attack. |
| `C1027` | `c1027_stride_prefetcher_secret_leak.py` | `general` | `model` | `self-built` | C1027: Stride prefetcher secret-dependent memory-access leak attack. |
| `C1028` | `c1028_jtag_swd_fuse_glitch_unlock.py` | `hardware_faults` | `model` | `self-built` | C1028: JTAG/SWD debug-fuse glitch unlock vs redundant-read voting guard. |
| `C1029` | `c1029_spi_flash_xip_toctou_swap_attack.py` | `general` | `attack` | `library` | C1029: SPI flash XIP TOCTOU swap attack vs SRAM copy-then-verify guard. |
| `C1030` | `c1030_tpm2_s3_sleep_pcr_reset_attack.py` | `general` | `attack` | `self-built` | C1030: TPM 2.0 S3 sleep PCR reset/replay attack vs PCR-sealed policy. |
| `C1031` | `c1031_tls13_psk_binder_truncation_attack.py` | `protocols_mpc` | `attack` | `self-built` | C1031: TLS 1.3 PSK binder truncation/mismatch attack + RFC 8448 key schedule. |
| `C1032` | `c1032_quic_version_negotiation_downgrade.py` | `protocols_mpc` | `model` | `self-built` | C1032: QUIC version negotiation downgrade attack vs RFC 9369 guard. |
| `C1033` | `c1033_noise_ik_kci_static_compromise_attack.py` | `general` | `attack` | `library` | C1033: Noise IK Key Compromise Impersonation (KCI) vs X25519 ss-binding. |
| `C1034` | `c1034_http2_h2c_cleartext_smuggling.py` | `general` | `model` | `self-built` | C1034: HTTP/2 h2c cleartext upgrade smuggling attack. |
| `C1035` | `c1035_websocket_cswsh_origin_bypass_attack.py` | `general` | `attack` | `self-built` | C1035: WebSocket Cross-Site WebSocket Hijacking (CSWSH) origin guard. |
| `C1036` | `c1036_tomcat_semicolon_path_norm_bypass_attack.py` | `general` | `attack` | `self-built` | C1036: Tomcat semicolon (;) path-normalization bypass attack. |
| `C1037` | `c1037_evm_tx_origin_phishing_attack.py` | `general` | `attack` | `self-built` | C1037: EVM tx.origin phishing attack vs msg.sender authorization guard. |
| `C1038` | `c1038_npm_postinstall_build_hook_rce_attack.py` | `general` | `attack` | `self-built` | C1038: npm postinstall build-hook RCE vs --ignore-scripts + SHA-256 guard. |
| `C1039` | `c1039_lora_adapter_sleeper_backdoor_attack.py` | `general` | `attack` | `library` | C1039: LoRA adapter sleeper backdoor vs Ed25519 weight-hash + norm guard. |
| `C1040` | `c1040_redos_catastrophic_backtracking_attack.py` | `general` | `attack` | `self-built` | C1040: ReDoS catastrophic backtracking vs linear-time regex guard. |
| `C1041` | `c1041_hashdos_bucket_collision_attack.py` | `general` | `attack` | `self-built` | C1041: HashDoS bucket collision attack vs keyed HMAC-SHA256 hashing. |
| `C1042` | `c1042_tmp_symlink_o_creat_race.py` | `general` | `model` | `self-built` | C1042: /tmp symlink O_CREAT race vs O_CREAT \| O_EXCL \| O_NOFOLLOW guard. |
| `C1043` | `c1043_rsa_blinding_omission_timing_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C1043: RSA blinding omission timing attack vs r^e blinding guard. |
| `C1044` | `c1044_rsa_shared_prime_weak_rng_attack.py` | `rsa_factoring` | `attack` | `self-built` | C1044: RSA shared-prime weak RNG factoring attack. |
| `C1045` | `c1045_rsa_e3_cube_root_unpadded_attack.py` | `rsa_factoring` | `attack` | `library` | C1045: RSA e=3 unpadded cube-root attack vs RSA-OAEP padding. |
| `C1046` | `c1046_ecdh_point_at_infinity_zero_attack.py` | `ecc_dlog` | `attack` | `library` | C1046: ECDH point-at-infinity / all-zero public key rejection + RFC 7748 vector. |
| `C1047` | `c1047_ecdsa_lcg_nonce_prediction.py` | `ecc_dlog` | `model` | `self-built` | C1047: ECDSA LCG nonce prediction key-recovery attack vs RFC 6979. |
| `C1048` | `c1048_schnorr_rogue_key_musig_attack.py` | `ecc_dlog` | `attack` | `self-built` | C1048: Schnorr MuSig rogue-key attack vs MuSig2 key-aggregation coefficients. |
| `C1049` | `c1049_aes_cbc_bit_flipping_iv_attack.py` | `symmetric_hash` | `attack` | `library` | C1049: AES-CBC IV bit-flipping attack vs authenticated AES-GCM. |
| `C1050` | `c1050_sha256_merkle_second_preimage_attack.py` | `symmetric_hash` | `attack` | `self-built` | C1050: SHA-256 Merkle tree second-preimage attack + RFC 6962 MTH. |
| `C1051` | `c1051_chacha20_nonce_reuse_xor_stream_attack.py` | `symmetric_hash` | `attack` | `library` | C1051: ChaCha20-Poly1305 nonce-reuse XOR keystream leak attack. |
| `C1052` | `c1052_frodokem_seeda_reuse_precomp_attack.py` | `general` | `attack` | `self-built` | C1052: FrodoKEM seedA reuse precomputation attack vs fresh CSPRNG seedA. |
| `C1053` | `c1053_ntru_ternary_dec_failure_oracle_attack.py` | `pqc_lattice` | `attack` | `self-built` | C1053: NTRU ternary decryption-failure oracle vs FO implicit rejection. |
| `C1054` | `c1054_bike_mdpc_decoder_iter_timing.py` | `ct_sidechannel` | `model` | `self-built` | C1054: BIKE QC-MDPC Bit-Flipping decoder iteration-count timing leak. |
| `C1055` | `c1055_plonk_custom_gate_selector_overlap.py` | `zk_verifiable` | `model` | `self-built` | C1055: PlonK custom-gate selector overlap attack. |
| `C1056` | `c1056_fri_low_degree_query_floor.py` | `zk_verifiable` | `model` | `self-built` | C1056: FRI low-degree query-count soundness floor attack. |
| `C1057` | `c1057_plookup_duplicate_table_entry_attack.py` | `zk_verifiable` | `attack` | `self-built` | C1057: Plookup duplicate table entry soundness attack. |
| `C1058` | `c1058_spectre_bti_btb_history.py` | `hardware_faults` | `model` | `self-built` | C1058: Spectre-BTI (v2) Branch Target Buffer (BTB) poisoning attack. |
| `C1059` | `c1059_nan_boxing_type_confusion_timing_attack.py` | `ct_sidechannel` | `attack` | `self-built` | C1059: NaN-boxing type-confusion attack vs strict 16-bit tag check. |
| `C1060` | `c1060_cache_bank_4k_conflict_timing.py` | `ct_sidechannel` | `model` | `self-built` | C1060: L1D cache-bank conflict timing leak vs bank-uniform access. |
<!-- END GENERATED REGISTRY INDEX -->
