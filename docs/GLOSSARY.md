# Cryptographic & Security Engineering Glossary (`crymeariver`)

> Concise definitions of core terms, standards, and attack acronyms referenced across `C1`–`C700`.

- **AEAD (Authenticated Encryption with Associated Data):** Encryption providing both confidentiality and integrity over ciphertext and unencrypted AAD (e.g., AES-GCM, ChaCha20-Poly1305, AES-GCM-SIV).
- **AIR (Algebraic Intermediate Representation):** Polynomial transition and boundary constraints defining a STARK computation trace (`C597`).
- **ASCAD:** ANSSI SCA Database of masked AES-128 hardware power/EM traces (`C811`).
- **BKZ / LLL:** Block Korkine–Zolotarev and Lenstra–Lenstra–Lovász lattice basis reduction algorithms (`C329`, `C331`, `C332`, `C320`).
- **CBD (Centered Binomial Distribution):** Zero-mean noise distribution used in ML-KEM (FIPS 203) (`C516`).
- **DFA (Differential Fault Analysis):** Recovering secret keys by comparing fault-free and faulted ciphertexts (`C816`, `C823`, `C824`).
- **DOM (Domain-Oriented Masking):** Hardware masking countermeasure using pipeline registers to prevent combinational glitch recombination (`C825`).
- **dudect / TVLA:** Non-parametric Welch's *t*-test statistical leakage assessment (`|t| < 4.5` per ISO/IEC 17825) (`C806`, `tests/test_differential.py`).
- **FRI (Fast Reed–Solomon IOP of Proximity):** Hash-based low-degree polynomial commitment test (`C610`).
- **HNP (Hidden Number Problem):** Recovering an ECDSA private key from biased/partially leaked nonces via lattice reduction (`C329`, `C772`, `C774`).
- **IND-CCA2 / IND-CPA$^D$:** Indistinguishability under adaptive chosen-ciphertext attack (`C398`) / approximate decryption-oracle attack on CKKS FHE (`C517`).
- **LogUp:** Logarithmic-derivative lookup argument for ZK circuits (`C598`).
- **MPIC (Multi-Perspective Issuance Corroboration):** Validating ACME domain control from multiple independent network vantage points to defeat BGP hijacks (`C874`).
- **QROM (Quantum Random Oracle Model):** Security model where a quantum adversary can query hash functions in superposition (`C463`).
- **XSW (XML Signature Wrapping):** SAML attack prepending an unsigned assertion while preserving a valid signature on a referenced node (`C1015`).
