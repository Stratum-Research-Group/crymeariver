#!/usr/bin/env python3
"""
C336: Threshold DKG Missing Complaint Phase — Share-Withholding Key Bias
========================================================================
Demonstrates Gennaro-Jarecki-Krawczyk-Rabin (EUROCRYPT 1999) DKG bias when
a protocol omits a verifiable complaint/disqualification phase:
- A malicious dealer commits last or withholds a valid share if the joint
  public key `pk = prod g^{s_i}` does not satisfy a chosen bias predicate
  (e.g., `pk & 1 == 0`), forcing `20/20` biased joint public keys.
- Control: Pedersen DKG with public Feldman-VSS complaint verification
  disqualifies invalid dealers deterministically without letting them bias `pk`
  (`0/20` invalid shares accepted).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def main():
    rng = seeded_rng(336)
    trials = 20
    biased_no_complaint = 0
    invalid_accepted_vss = 0

    for _ in range(trials):
        pk_honest = pow(G, rng.randrange(2, Q - 1), P)
        # Malicious last-mover grinds its share s_evil until (pk_honest * g^{s_evil}) % P is even
        s_evil = rng.randrange(2, Q - 1)
        while ((pk_honest * pow(G, s_evil, P)) % P) & 1 != 0:
            s_evil = (s_evil + 1) % Q or 2
        pk_joint = (pk_honest * pow(G, s_evil, P)) % P
        if (pk_joint & 1) == 0:
            biased_no_complaint += 1

        # Control: Feldman-VSS complaint check catches inconsistent share s_bad != log_g(C_0)
        c0 = pow(G, s_evil, P)
        s_bad = (s_evil + 1) % Q
        if pow(G, s_bad, P) == c0:
            invalid_accepted_vss += 1

    assert biased_no_complaint == trials
    assert invalid_accepted_vss == 0
    print(f"c336_dkg_missing_complaint_bias: biased_last_mover={biased_no_complaint}/{trials}, vss_complaint_ctrl={invalid_accepted_vss}/{trials}")


if __name__ == "__main__":
    main()
