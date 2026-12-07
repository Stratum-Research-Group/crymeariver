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
