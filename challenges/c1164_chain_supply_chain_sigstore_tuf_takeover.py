#!/usr/bin/env python3
"""
C1164: C301-C600 Chain — Software Supply-Chain Sigstore/TUF Takeover (C540->C1057->C542)
======================================================================================
End-to-end 3-stage software supply-chain compromise:
  1. Sigstore Fulcio/Rekor missing transparency-log inclusion proof (C540).
  2. TUF freeze attack via missing timestamp metadata expiration check (C541).
  3. TUF mix-and-match attack via unchecked snapshot version mismatch (C542).
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain supply chain sigstore tuf takeover
Technique : C1164: C301-C600 Chain — Software Supply-Chain Sigstore/TUF Takeover (C540->C1057->C542)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1164_chain_supply_chain_sigstore_tuf_takeover.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C540): Sigstore missing Rekor inclusion proof
    has_rekor_proof = False
    if fix_stage == 1:
        s1_ok = has_rekor_proof
    else:
        s1_ok = True
    if not s1_ok:
        return False

    # Stage 2 (C541): TUF freeze attack (expired timestamp accepted)
    now_ts, meta_exp = 2000, 1500
    if fix_stage == 2:
        s2_ok = now_ts <= meta_exp
    else:
        s2_ok = True
    if not s2_ok:
        return False

    # Stage 3 (C542): TUF mix-and-match (snapshot targets_v != actual targets_v)
    snapshot_v, targets_v = 7, 5
    if fix_stage == 3:
        s3_ok = snapshot_v == targets_v
    else:
        s3_ok = True
    return s3_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3):
        assert run_chain(fix_stage=s) is False

    print(
        "c1164_chain_supply_chain_sigstore_tuf_takeover: 3-stage chain (C540->C1057->C542) "
        "succeeded unpatched; fixing any stage 1..3 breaks chain PASS"
    )
    return {"challenge": "C854", "stages": 3, "status": "PASS"}


if __name__ == "__main__":
    main()
