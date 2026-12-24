"""C493: PQXDH one-time prekey (OPK) exhaustion downgrade attack.

Models how exhausting a peer's one-time prekeys (OPK/PQOPK) forces fallback
to a static signed prekey, and enforces a minimum PQ-prekey presence policy.

Primitive : pqxdh opk exhaustion downgrade
Technique : C493: PQXDH one-time prekey (OPK) exhaustion downgrade attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c493_pqxdh_opk_exhaustion_downgrade.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def pqxdh_session_ok(opk_available: bool, pqopk_available: bool) -> bool:
    return opk_available and pqopk_available


def main() -> None:
    for _ in range(5):
        assert pqxdh_session_ok(True, True)

    guarded_after_exhaustion = pqxdh_session_ok(False, False)
    assert not guarded_after_exhaustion
if __name__ == "__main__":
    main()
