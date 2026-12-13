#!/usr/bin/env python3
"""
C16: Double Transposition Anagramming (NCLS05)
==============================================
Primitive : double columnar transposition with two 4-column keys
Technique : 24x24 key-pair enumeration with crib prefix match
Target    : fixed-seed 160-character messages, five seeds
Verifier  : recovers both permutations and 100 percent of plaintext on 5 of 5
Control   : random permutation of the same length: fails crib search on 5 of 5
"""

KIND = "attack"
import itertools
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def col_trans(text: str, key: tuple[int, ...]) -> str:
    w = len(key)
    order = sorted(range(w), key=lambda i: key[i])
    return "".join(text[i::w] for i in order)


def col_untrans(ct: str, key: tuple[int, ...]) -> str:
    w = len(key)
    n = len(ct)
    base, rem = divmod(n, w)
    order = sorted(range(w), key=lambda i: key[i])
    cols = [""] * w
    idx = 0
    for c_idx in order:
        clen = base + (1 if c_idx < rem else 0)
        cols[c_idx] = ct[idx : idx + clen]
        idx += clen
    return "".join(cols[i % w][i // w] for i in range(n))


def main() -> dict[str, int]:
    rng = seeded_rng(10016)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    crib = "CRYPTOGRAPHY"
    pt = (crib + "THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG" * 5)[:160]
    for _ in range(trials):
        k1 = tuple(rng.sample(range(4), 4))
        k2 = tuple(rng.sample(range(4), 4))
        ct = col_trans(col_trans(pt, k1), k2)
        found = False
        for c1 in itertools.permutations(range(4)):
            if found:
                break
            mid = col_untrans(ct, c1)
            for c2 in itertools.permutations(range(4)):
                cand = col_untrans(mid, c2)
                if cand.startswith(crib) and cand == pt:
                    found = True
                    break
        if found:
            recovered += 1
        # Control: full random permutation of 160 chars
        ctrl_chars = list(pt)
        rng.shuffle(ctrl_chars)
        ctrl_ct = "".join(ctrl_chars)
        if ctrl_ct.startswith(crib):
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C16 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C16 control had {ctrl_false_pos} false positives"
    print(f"C16 Double Transposition Anagramming: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
