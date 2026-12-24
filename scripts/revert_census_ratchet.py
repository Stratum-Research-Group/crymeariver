#!/usr/bin/env python3
"""Ratchet gate over the 17-family revert census JSON files."""

from __future__ import annotations

import json
import pathlib
import sys

FAMILIES = [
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

MIN_VERIFIED = 226
MAX_VACUOUS = 0
MAX_TWIN_CALL = 0
EXPECTED_TOTAL = 270


def main() -> int:
    docs = pathlib.Path("docs")
    total = verified = demo = kat = vacuous = line_removed = twin_call = 0
    errors: list[str] = []

    print(f"{'family':<28} {'n':>3} {'ver':>3} {'demo':>4} {'kat':>3} {'vac':>3} {'demo%':>6}")
    print("-" * 56)

    for fam in FAMILIES:
        path = docs / f"revert_{fam}.json"
        if not path.is_file():
            errors.append(f"missing {path}")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        items = data.get("items", data) if isinstance(data, dict) else data
        if not isinstance(items, list):
            errors.append(f"unexpected JSON structure in {path}")
            continue

        f_n = len(items)
        f_ver = f_demo = f_kat = f_vac = 0
        for item in items:
            status = item.get("class") or item.get("status") or item.get("classification") or item.get("outcome")
            if status == "two_arm_verified":
                f_ver += 1
                rk = item.get("revert_kind")
                if rk == "line_removed":
                    line_removed += 1
                elif rk == "twin_call":
                    twin_call += 1
            elif status == "demo_no_mitigation":
                f_demo += 1
            elif status == "not_applicable_kat":
                f_kat += 1
            elif status == "vacuous":
                f_vac += 1
            else:
                errors.append(f"{path}: unknown status {status!r} for {item.get('id', '?')}")

        total += f_n
        verified += f_ver
        demo += f_demo
        kat += f_kat
        vacuous += f_vac
        pct = (100.0 * f_demo / f_n) if f_n else 0.0
        print(f"{fam:<28} {f_n:>3} {f_ver:>3} {f_demo:>4} {f_kat:>3} {f_vac:>3} {pct:>5.1f}%")

    print("-" * 56)
    total_pct = (100.0 * demo / total) if total else 0.0
    print(f"{'TOTAL':<28} {total:>3} {verified:>3} {demo:>4} {kat:>3} {vacuous:>3} {total_pct:>5.1f}%")
    print(f"revert_kind (verified): line_removed={line_removed}, twin_call={twin_call}")

    if total != EXPECTED_TOTAL:
        errors.append(f"total {total} != expected {EXPECTED_TOTAL}")
    if verified < MIN_VERIFIED:
        errors.append(f"verified {verified} < floor {MIN_VERIFIED}")
    if vacuous > MAX_VACUOUS:
        errors.append(f"vacuous {vacuous} > ceiling {MAX_VACUOUS}")
    if twin_call > MAX_TWIN_CALL:
        errors.append(f"twin_call {twin_call} > ceiling {MAX_TWIN_CALL}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(
        f"PASS: revert census ratchet ({verified}/{total} verified, "
        f"{demo} demo, {kat} KAT, {vacuous} vacuous, {twin_call} twin_call)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
