#!/usr/bin/env python3
"""
C997: Augmented PAKE (OPAQUE) Account-Enumeration Error Oracle
==============================================================
In OPAQUE (RFC 9807), if a server responds with a distinct error ("user not
found") vs. a real OPRF evaluation + encrypted envelope for existing users, an
attacker can enumerate valid accounts prior to targeted credential stuffing.
Fix: for unknown usernames, deterministically derive a fake OPRF key + dummy
envelope from a server-only `fake_key_seed` so both paths return identically
structured responses.

Primitive : auth opaque pake error oracle enumeration
Technique : C997: Augmented PAKE (OPAQUE) Account-Enumeration Error Oracle
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c997_auth_opaque_pake_error_oracle_enumeration.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac


def opaque_step1_vuln(username: str, users_db: dict[str, bytes]) -> dict:
    if username not in users_db:
        return {"error": "USER_NOT_FOUND"}
    return {"envelope": users_db[username]}


def opaque_step1_fixed(username: str, users_db: dict[str, bytes], fake_seed: bytes) -> dict:
    if username in users_db:
        return {"envelope": users_db[username]}
    dummy_env = hmac.new(fake_seed, username.encode(), hashlib.sha256).digest()
    return {"envelope": dummy_env}


def main():
    users_db = {"alice": hashlib.sha256(b"alice-envelope").digest()}
    fake_seed = b"server-only-fake-envelope-seed-32b"

    # Vulnerable server distinguishes existing vs non-existing user
    r_alice_v = opaque_step1_vuln("alice", users_db)
    r_ghost_v = opaque_step1_vuln("ghost", users_db)
    assert "envelope" in r_alice_v and r_ghost_v.get("error") == "USER_NOT_FOUND"

    # Fixed OPAQUE server returns indistinguishable 32-byte envelope for both
    r_alice_f = opaque_step1_fixed("alice", users_db, fake_seed)
    r_ghost_f = opaque_step1_fixed("ghost", users_db, fake_seed)
    assert set(r_alice_f.keys()) == set(r_ghost_f.keys()) == {"envelope"}
    assert len(r_alice_f["envelope"]) == len(r_ghost_f["envelope"]) == 32

    print(
        "c997_auth_opaque_pake_error_oracle_enumeration: USER_NOT_FOUND leaked valid accounts; "
        "deterministic fake-envelope response eliminates enumeration PASS"
    )
    return {"challenge": "C712", "status": "PASS"}


if __name__ == "__main__":
    main()
