# Dataset & Test-Vector Provenance

## `ASCAD.h5` (Side-Channel Traces)
- **Source:** ANSSI / ANR ASCADv1 dataset (`https://github.com/ANSSI-FR/ASCAD`), fixed-key ATMega8515 masked AES-128 EM traces (`ATMega8515_raw_traces.h5` / `ASCAD.h5`).
- **License:** Publicly released by ANSSI for academic/research use.
- **Usage:** Used by `C11` (`challenges/c11_playfair_digraph_symmetry_break.py`) for 1st-order CPA and PCA-template side-channel evaluation.

## NIST ACVP & Wycheproof Corpora
- **NIST ACVP:** Bundled minimal ACVP JSON vectors for ML-KEM (FIPS 203) and ML-DSA (FIPS 204) `keyGen` / `encap` / `decap` conformance.
- **Project Wycheproof:** Fetched on-demand by `scripts/fetch_corpora.py` from `https://github.com/C2SP/wycheproof` (Apache-2.0).
