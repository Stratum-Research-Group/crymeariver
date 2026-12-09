#!/usr/bin/env python3
"""
C625: PSI-CA Malicious-Receiver Duplicate-Element Membership Probe
==================================================================
In Private Set Intersection Cardinality (PSI-CA), the receiver should learn
ONLY the size |X intersect Y|. If the protocol does not enforce deduplication
of the receiver's input multiset X, a malicious receiver can submit
X = [target] * 50 to amplify the returned cardinality by 50x if `target in Y`
(or 0 if not), turning PSI-CA into a full membership oracle!
Fix: strictly deduplicate receiver inputs (or use OPRF + set-uniqueness proof).
"""

KIND = "model"


def psi_ca_vuln(receiver_list: list[str], server_set: set[str]) -> int:
    return sum(1 for x in receiver_list if x in server_set)


def psi_ca_fixed(receiver_list: list[str], server_set: set[str]) -> int:
    return len(set(receiver_list) & server_set)


def main():
    server_set = {"alice@corp", "bob@corp", "carol@corp"}
    probe_in = ["alice@corp"] * 50
    probe_out = ["mallory@evil"] * 50

    # Vulnerable multiset PSI-CA leaks single-element membership with 50x signal!
    assert psi_ca_vuln(probe_in, server_set) == 50
    assert psi_ca_vuln(probe_out, server_set) == 0

    # Fixed deduplicated PSI-CA caps duplicate contribution to 1
    assert psi_ca_fixed(probe_in, server_set) == 1
    assert psi_ca_fixed(probe_out, server_set) == 0

    print(
        "c625_mpc_psi_ca_malicious_receiver_size_probe: 50x duplicate probe amplified PSI-CA count "
        "to 50; deduplicated set-intersection caps at 1 PASS"
    )
    return {"challenge": "C625", "status": "PASS"}


if __name__ == "__main__":
    main()
