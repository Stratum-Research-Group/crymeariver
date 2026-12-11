#!/usr/bin/env python3
"""Single-source-of-truth auto-discovery registry for Crymeariver challenges."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

CHALLENGE_RE = re.compile(r"^c(\d+)([a-z]?)_(.+)\.(py|sage)$")

FAST_SKIP_PREFIXES = ()
FAST_FLAG_PREFIXES = ("c236_", "c329_", "c310_", "c286_", "c331_", "c311_", "c772_", "c774_", "c527_")
TIMING_SENSITIVE_PREFIXES = ("c806_", "c807_", "c757_", "c808_", "c759_", "c131_", "c527_")
META_GATE_PREFIXES = ("c858_", "c860_", "c861_", "c862_", "c863_", "c864_", "c865_", "c866_", "c867_", "c868_", "c869_", "c870_")
KIND_RE = re.compile(r'^KIND\s*=\s*["\'](attack|model)["\']\s*$', re.MULTILINE)


@dataclass(frozen=True)
class ChallengeEntry:
    id: str
    number: int
    suffix: str
    runner: str
    script: str
    category: str
    skip_in_fast: bool
    supports_fast_flag: bool
    timing_sensitive: bool = False
    is_meta_gate: bool = False
    kind: str = "attack"
    strength: str = "self-built"


_LIBRARY_IMPORT_RE = re.compile(
    r"^\s*(?:from|import)\s+(cryptography|kyber_py|dilithium_py|fpylll|sympy|numpy|py_ecc|kernels_ctypes|pqc_and_formal)\b",
    re.MULTILINE,
)


def infer_strength(src_text: str, ext: str) -> str:
    """Classify challenge evidence tier: 'vector', 'library', or 'self-built'."""
    if ext == "sage":
        return "library"
    if any(tok in src_text for tok in ("fixtures", ".json", ".h5")) and any(
        fn in src_text for fn in ("read_text", "json.load", "h5py.File", "open(")
    ):
        return "vector"
    if _LIBRARY_IMPORT_RE.search(src_text):
        return "library"
    return "self-built"


def infer_category(name: str) -> str:
    """Infer cryptographic category from challenge filename."""
    n = name.lower()
    if re.match(r"c\d+_chain_", n) and 838 <= int(re.match(r"c(\d+)_chain_", n).group(1)) <= 857:
        return "exploit_chains"
    if any(k in n for k in ("_zk_", "zk_", "groth16", "plonk", "plookup", "halo2", "nova_", "stark", "fri_", "logup", "r1cs", "circom", "bulletproof")):
        return "zk_verifiable"
    if any(k in n for k in ("_hw_", "spectre", "hertzbleed", "dfa_", "glitch", "second_order_cpa", "smartcard", "emv_", "sgx", "sev_snp", "pkcs11", "hsm_")):
        return "hardware_faults"
    if any(k in n for k in ("_ct_", "ct_", "kocher", "timing", "blinding", "ascad", "pca")):
        return "ct_sidechannel"
    if any(k in n for k in ("lwe", "pqc", "mlkem", "mldsa", "babai", "bkz", "wots", "dilithium", "kyber", "ntru", "lattice", "sis", "falcon", "sqisign", "uov_", "fhe_", "ckks", "tfhe", "quantum", "shor", "simon_")):
        return "pqc_lattice"
    if any(k in n for k in ("rsa", "wiener", "coppersmith", "hastad", "fermat", "franklin", "bleichenbacher", "boneh", "manger", "pollard", "williams", "ecm", "factoring", "batch_gcd", "crt_fault", "common_modulus", "e3_sig", "leaked_dp")):
        return "rsa_factoring"
    if any(k in n for k in ("ecdsa", "ecc", "ecdh", "ed25519", "ed448", "x25519", "secp256", "schnorr", "dh_", "pohlig", "dlog", "invalid_curve", "hnp")):
        return "ecc_dlog"
    if any(k in n for k in ("ethereum", "eip712", "erc2612", "sigstore", "tuf_", "differential_privacy", "federated_learning", "beacon", "commit_reveal", "monero", "tor_onion")):
        return "web3_supply_ai"
    if any(k in n for k in ("aes", "gcm", "cbc", "ctr", "ecb", "chacha", "poly1305", "siv", "rc4", "xor", "hmac", "sha", "md5", "hkdf", "pbkdf2", "kdf", "aead", "merkle", "jwt", "mac", "vigenere", "caesar", "playfair", "rail", "affine", "polybius", "scytale", "bacon", "hill", "autokey", "beaufort", "atbash", "enigma", "des", "feistel", "speck", "tea", "xtea", "blowfish", "salsa")):
        return "symmetric_hash"
    if any(k in n for k in ("shamir", "feldman", "threshold", "mpc", "pedersen", "paillier", "elgamal", "hpke", "tls", "ssh", "quic", "dtls", "http3", "ot_", "oblivious", "mls_", "pqxdh", "webauthn", "oauth2", "opaque", "kerberos", "cose_", "wpa", "ble_", "openpgp", "x509", "asn1")):
        return "protocols_mpc"
    return "general"


def discover_challenges(challenges_dir: Path | str = "challenges") -> list[ChallengeEntry]:
    """Auto-discover all c<N>_*.py and c<N>_*.sage files sorted numerically."""
    root = Path(challenges_dir)
    found: list[ChallengeEntry] = []
    for path in root.iterdir():
        if not path.is_file():
            continue
        m = CHALLENGE_RE.match(path.name)
        if not m:
            continue
        num = int(m.group(1))
        suffix = m.group(2)
        ext = m.group(4)
        runner = "sage" if ext == "sage" else "python3"
        rel_script = f"challenges/{path.name}"
        src_text = path.read_text(encoding="utf-8")
        m_kind = KIND_RE.search(src_text)
        if not m_kind:
            raise ValueError(f"{path.name} is missing required top-level KIND = 'attack' | 'model'")
        found.append(
            ChallengeEntry(
                id=f"C{num}{suffix.upper()}",
                number=num,
                suffix=suffix,
                runner=runner,
                script=rel_script,
                category=infer_category(path.name),
                skip_in_fast=any(path.name.startswith(k) for k in FAST_SKIP_PREFIXES),
                supports_fast_flag=any(path.name.startswith(k) for k in FAST_FLAG_PREFIXES),
                timing_sensitive=any(path.name.startswith(k) for k in TIMING_SENSITIVE_PREFIXES),
                is_meta_gate=any(path.name.startswith(k) for k in META_GATE_PREFIXES),
                kind=m_kind.group(1),
                strength=infer_strength(src_text, ext),
            )
        )
    found.sort(key=lambda e: (e.number, e.suffix, e.script))
    return found


def as_runner_tuples(challenges_dir: Path | str = "challenges") -> list[tuple[str, str]]:
    """Backward-compatible (runner, script) list for run_all.py."""
    return [(e.runner, e.script) for e in discover_challenges(challenges_dir)]


if __name__ == "__main__":
    entries = discover_challenges()
    by_cat: dict[str, int] = {}
    for e in entries:
        by_cat[e.category] = by_cat.get(e.category, 0) + 1
    print(f"Discovered {len(entries)} challenges across {len(by_cat)} categories:")
    for cat, count in sorted(by_cat.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {cat:18s}: {count}")
