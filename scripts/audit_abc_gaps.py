#!/usr/bin/env python3
"""Measure baseline gaps for sections A (targets), B (verifiers), and C (controls)."""

from __future__ import annotations

import ast
import glob
import json
import pathlib
import re

REAL_LIBS = ("cryptography", "py_ecc", "nacl", "pqcrypto", "oqs", "ecdsa", "Crypto", "Cryptodome", "sympy")
CTRL_RE = re.compile(r"\b(ctrl|control|patched|mitigat\w*|defend\w*|guarded)\b", re.IGNORECASE)
TOY_Q_RE = re.compile(r"\bQ\s*=\s*1000000289\b")

FAMS = [
    "one_off_tail",
    "symmetric_hash_aead",
    "public_key_classic",
    "nonce_rng_entropy",
    "zk_proofs",
    "pqc",
    "constant_time_sidechannel",
    "web_cloud_supply_chain",
    "mpc_threshold",
    "hardware_sidechannel_misc",
    "protocol_handshake",
    "auth_identity",
    "hash_kdf_merkle",
    "classical_ciphers",
    "stream_prng_crc",
    "replay_ticket_burn",
    "hardware_tee_fault",
]


def main() -> int:
    files = sorted(glob.glob("challenges/c*.py"))
    n = len(files)

    toy_q = 0
    uses_real_lib = 0
    has_scale_tag = 0
    has_verify_fn = 0
    has_ctrl_mention = 0
    returns_dict = 0

    for path in files:
        src = pathlib.Path(path).read_text(encoding="utf-8")
        if TOY_Q_RE.search(src):
            toy_q += 1
        if re.search(r"^\s*SCALE\s*=", src, re.MULTILINE):
            has_scale_tag += 1
        if CTRL_RE.search(src):
            has_ctrl_mention += 1

        try:
            tree = ast.parse(src, filename=path)
        except SyntaxError:
            continue

        imported = set()
        fn_names = set()
        has_dict_ret = False
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
            elif isinstance(node, ast.FunctionDef):
                fn_names.add(node.name)
                if node.name == "main":
                    for sub in ast.walk(node):
                        if isinstance(sub, ast.Return) and isinstance(sub.value, ast.Dict):
                            has_dict_ret = True
        if imported & set(REAL_LIBS):
            uses_real_lib += 1
        if any(name.startswith("verify") for name in fn_names):
            has_verify_fn += 1
        if has_dict_ret:
            returns_dict += 1

    # Section C from the 17-family revert census
    census_total = census_ver = census_demo = census_kat = 0
    for fam in FAMS:
        data = json.loads((pathlib.Path("docs") / f"revert_{fam}.json").read_text(encoding="utf-8"))
        for item in data["items"]:
            census_total += 1
            cls = item["class"]
            if cls == "two_arm_verified":
                census_ver += 1
            elif cls == "demo_no_mitigation":
                census_demo += 1
            elif cls == "not_applicable_kat":
                census_kat += 1

    print(f"Suite files scanned: {n}")
    print("\n[A] Targets vs toy math")
    print(f"  Uses synthetic Q=1000000289: {toy_q}/{n} ({100.0 * toy_q / n:.1f}%)")
    print(f"  Imports real crypto library: {uses_real_lib}/{n} ({100.0 * uses_real_lib / n:.1f}%)")
    print(f"  Has explicit SCALE= tag:     {has_scale_tag}/{n} ({100.0 * has_scale_tag / n:.1f}%)")
    print("\n[B] Verifier independence")
    print(f"  Defines verify*() function:  {has_verify_fn}/{n} ({100.0 * has_verify_fn / n:.1f}%)")
    print(f"  main() returns dict witness: {returns_dict}/{n} ({100.0 * returns_dict / n:.1f}%)")
    print("\n[C] Negative controls & anti-challenges")
    print(f"  Mentions ctrl/control/patch: {has_ctrl_mention}/{n} ({100.0 * has_ctrl_mention / n:.1f}%)")
    print(f"  17-family revert census:     {census_ver}/{census_total} verified, {census_demo} demo, {census_kat} KAT")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
