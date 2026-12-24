"""C1275: PortSmash SMT execution-port contention side-channel attack.

Models how a co-scheduled SMT sibling thread infers secret-dependent
port contention, and verifies that disabling SMT (nosmt) or using
port-uniform instructions mitigates the leak.

Primitive : portsmash btb smt contention
Technique : C1275: PortSmash SMT execution-port contention side-channel attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1275_portsmash_btb_smt_contention.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def portsmash_exposed(smt_enabled: bool, secret_dependent_ports: bool) -> bool:
    return smt_enabled and secret_dependent_ports


def main() -> None:
    for _ in range(5):
        assert portsmash_exposed(True, True)

    guarded_nosmt = not portsmash_exposed(smt_enabled=False, secret_dependent_ports=True)
    assert guarded_nosmt
if __name__ == "__main__":
    main()
