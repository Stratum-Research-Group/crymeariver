# Primary-Source Academic, RFC, NIST & CVE References (`C1`–`C665`)

> **Purpose:** Authoritative primary-source bibliography linking Crymeariver's challenges to the original peer-reviewed papers, NIST FIPS/SP standards, IETF RFCs, and CVE advisories.

---

## 1. RSA, Integer Factorization & Lattices
| Challenges | Primary Source / Standard |
| :--- | :--- |
| `C234`, `C2A` | RSA-896 (2026 GPU CADO-NFS); Boudot et al., *Factorization of RSA-250*, CRYPTO 2020 |
| `C236` | Heninger, Durumeric, Wustrow, Halderman, *Mining Your Ps and Qs*, USENIX Security 2012 |
| `C237`, `C332` | Wiener, *Cryptanalysis of Short RSA Secret Exponents*, IEEE Trans. IT 1990; Boneh & Durfee, *Cryptanalysis of RSA with Private Key $d < N^{0.292}$*, EUROCRYPT 1999 |
| `C330`, `C328` | Coppersmith, *Small Solutions to Polynomial Equations, and Low Exponent RSA Vulnerabilities*, J. Cryptology 1997 |
| `C327`, `C319`, `C322` | Håstad, *Solving Simultaneous Modular Equations of Low Degree*, SIAM J. Comput. 1988; Franklin & Reiter, *A Linear Protocol Failure for RSA with Exponent Three*, CRYPTO 1995 |
| `C816` | Boneh, DeMillo, Lipton, *On the Importance of Checking Cryptographic Protocols for Faults* (Bellcore Attack), EUROCRYPT 1997 |
| `C310`, `C274`, `C224` | Bleichenbacher, *Chosen Ciphertext Attacks Against Protocols Based on the RSA Encryption Standard PKCS #1*, CRYPTO 1998; Aviram et al., *DROWN*, USENIX Security 2016 (CVE-2016-0800) |
| `C270` | Williams, *A $p+1$ Method of Factoring*, Mathematics of Computation 1982 |

---

## 2. ECC, Discrete Logs & Nonce-Leakage HNP
| Challenges | Primary Source / Standard |
| :--- | :--- |
| `C329`, `C772`, `C774` | Howgrave-Graham & Smart, *Lattice Attacks on Digital Signature Schemes*, DCC 2001; Aranha et al., *LadderLeak*, CCS 2020; Jancar et al., *Minerva*, CHES 2020 (CVE-2019-1547) |
| `C415`, `C346` | RFC 6979 (*Deterministic Usage of DSA and ECDSA*); BIP-62 / BIP-66 / BIP-146 (Low-$s$ & strict DER) |
| `C416`, `C419` | Pohlig & Hellman, *An Improved Algorithm for Computing Logarithms over $GF(p)$*, IEEE Trans. IT 1978; Lim & Lee, *A Key Recovery Attack on Discrete Log-Based Schemes Using a Prime Order Subgroup*, CRYPTO 1997 |
| `C417`, `C391` | Biehl, Meyer, Müller, *Differential Fault Attacks on Elliptic Curve Cryptosystems* (Invalid-Curve), CRYPTO 2000; Fouque et al., *Twist-Security* |
| `C385` | Smart, *The Discrete Logarithm Problem on Elliptic Curves of Trace One*, J. Cryptology 1999 |
| `C394`, `C336` | RFC 7748 (*Elliptic Curves for Security: X25519 / X448*); RFC 8032 (*EdDSA: Ed25519 / Ed448*) |

---

## 3. Post-Quantum Cryptography & Quantum Cryptanalysis
| Challenges | Primary Source / Standard |
| :--- | :--- |
| `C486`, `C513` | Shor, *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*, FOCS 1994; Gidney & Ekerå, *How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits*, Quantum 2021 |
| `C314` | NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), August 2024 |
| `C331`, `C320`, `C321` | Regev, *On Lattices, Learning with Errors, Random Linear Codes, and Cryptography*, STOC 2005; Babai, *On Lovász' Lattice Reduction and the Nearest Lattice Point Problem*, Combinatorica 1986 |
| `C514` | Kipnis & Shamir, *Cryptanalysis of the Oil and Vinegar Signature Scheme*, CRYPTO 1998 |
| `C515` | Albrecht, Bai, Ducas, *A Subfield Lattice Attack on Overstretched NTRU Assumptions*, CRYPTO 2016 |
| `C32` | Simon, *On the Power of Quantum Computation*, FOCS 1994; Kuwakado & Morii, *Security on the Quantum-Type Even-Mansour Cipher*, ISITA 2012 |
| `C463` | Unruh, *Computationally Binding Quantum Commitments* (Collapsing), EUROCRYPT 2016 |
| `C464` | Guo, Johansson, Stankovski, *A Key Recovery Attack on MDPC with CCA Security Using Decoding Errors* (GJS), ASIACRYPT 2016 |
| `C441` | Castryck & Decru, *An Efficient Key Recovery Attack on SIDH*, EUROCRYPT 2023 |

---

## 4. Zero-Knowledge Proofs, MPC, Threshold & FHE
| Challenges | Primary Source / Standard |
| :--- | :--- |
| `C596`, `C202` | Chaliasos et al., *SoK: What Don't We Know? Understanding Security Vulnerabilities in SNARKs*, USENIX Security 2024; Trail of Bits, *Frozen Heart* (2022) |
| `C610` | Ben-Sasson et al., *Fast Reed-Solomon Interactive Oracle Proofs of Proximity (FRI)*, ICALP 2018 |
| `C598` | Haböck, *Multivariate Lookups Based on Logarithmic Derivatives (LogUp)*, ePrint 2022/1530 |
| `C397` | Fireblocks, *BitForge: Threshold ECDSA Zero-Day Vulnerabilities* (CVE-2023-33241), 2023 |
| `C652` | Nick, Ruffing, Seurin, *MuSig2: Simple Two-Round Schnorr Multi-Signatures*, CRYPTO 2021; Komlo & Goldberg, *FROST*, SAC 2020 |
| `C517` | Li & Micciancio, *On the Security of Homomorphic Encryption on Approximate Numbers* (CKKS IND-CPA$^D$), EUROCRYPT 2021 |
| `C653` | Chou & Orlandi, *The Simplest Protocol for Oblivious Transfer*, LATINCRYPT 2015 |
| `C454` | Kate, Zaverucha, Goldberg, *Constant-Size Commitments to Polynomials and Their Applications* (KZG), ASIACRYPT 2010 |
| `C599` | Kothapalli, Setty, Tzialla, *Nova: Recursive Zero-Knowledge Arguments from Folding Schemes*, CRYPTO 2022; *HyperNova*, ePrint 2023/573 |

---

## 5. Hardware, Side-Channels, Protocols, Identity & Cloud
| Challenges | Primary Source / Standard |
| :--- | :--- |
| `C811`, `C806`, `C757` | Kocher, *Timing Attacks on Implementations of Diffie-Hellman, RSA, DSS*, CRYPTO 1996; Benadjila et al., *ASCAD*, CHES 2020; Reparaz et al., *Dude, is my code constant time? (dudect)*, DATE 2017 |
| `C215`, `C36` | Joux, *Authentication Failures in NIST version of GCM*, 2006; Vaudenay, *Security Flaws Induced by CBC Padding*, EUROCRYPT 2002 |
| `C682`, `C702` | Bäumer, Brinkmann, Schwenk, *Terrapin Attack* (CVE-2023-48795), USENIX Security 2024; RFC 8446 (TLS 1.3) |
| `C663`, `C797`, `C1006` | Antonioli et al., *KNOB* (CVE-2019-9506), USENIX Security 2019; Vanhoef & Ronen, *Dragonblood*, IEEE S&P 2020; Vanhoef & Piessens, *KRACK*, CCS 2017 |
| `C31`, `C1009` | Mironov, *On Significance of the Least Significant Bits for Differential Privacy*, CCS 2012; Zhu, Liu, Han, *Deep Leakage from Gradients*, NeurIPS 2019 |
| `C612`–`C614` | RFC 5280 (X.509); Poddebniak et al., *EFAIL*, USENIX Security 2018; Shumow & Ferguson, *On the Possibility of a Back Door in the NIST SP800-90 Dual Ec Prng*, 2007 |
| `C616`–`C620` | Piret & Quisquater, *A Differential Fault Attack Technique against SPN Structures*, CHES 2003; Romailler & Pelissier, *Practical Fault Attack against Ed25519*, FDTC 2017; Wang et al., *Hertzbleed*, USENIX Security 2022 |
| `C626`–`C630` | RFC 9420 (MLS); Barbosa et al., *X-Wing*, ePrint 2024/039; W3C WebAuthn Level 2; RFC 7636 (PKCE); RFC 9807 (OPAQUE) |
| `C1013`, `C813`, `C1015`, `C1016` | Li et al., *Cipherleaks*, USENIX Security 2021; Somorovsky et al., *On Breaking SAML: Be Whoever You Want to Be*, USENIX Security 2012; C2PA Technical Specification v2.1 |
| `C661`–`C665` | Google Project Wycheproof; RFC 5869 (HKDF) |
