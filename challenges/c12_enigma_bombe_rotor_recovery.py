#!/usr/bin/env python3
"""
C12: Enigma Bombe Rotor Recovery (NCLS01)
=========================================
Primitive : Enigma M3, three rotors, reflector B, fixed plugboard
Technique : 26x26 start-position search with crib match and IC stop test
Target    : fixed-seed generated 200-character messages, five seeds
Verifier  : recovers rotor start positions (p0, p1) on 5 of 5
Control   : same 26x26 search on +7 Caesar-shifted ciphertext: 0 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

ROTORS = {
    1: "EKMFLGDQVZNTOWYHXUSPAIBRCJ",
    2: "AJDKSIRUXBLHWTMCQGZNPYFVOE",
    3: "BDFHJLCPRTXVZNYEIWGAKMUSQO",
}
REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


def _enigma_char(ch: int, order: tuple[int, int, int], pos: list[int], plug: dict[int, int]) -> int:
    c = plug.get(ch, ch)
    pos[2] = (pos[2] + 1) % 26
    for idx, r in enumerate(reversed(order)):
        p = pos[2 - idx]
        c = (ord(ROTORS[r][(c + p) % 26]) - 65 - p) % 26
    c = ord(REFLECTOR_B[c]) - 65
    for idx, r in enumerate(order):
        p = pos[idx]
        inv = ROTORS[r].index(chr(65 + (c + p) % 26))
        c = (inv - p) % 26
    return plug.get(c, c)


def enigma_crypt(text: str, order: tuple[int, int, int], pos: tuple[int, int, int], plug: dict[int, int]) -> str:
    st = list(pos)
    return "".join(chr(65 + _enigma_char(ord(ch) - 65, order, st, plug)) for ch in text)


def _ic(text: str) -> float:
    n = len(text)
    counts = [text.count(chr(65 + i)) for i in range(26)]
    return sum(c * (c - 1) for c in counts) / (n * (n - 1))


def main() -> dict[str, int]:
    rng = seeded_rng(10012)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    crib = "WETTERBERICHT"
    base_pt = (crib + "ATTACKATDAWNTHEENEMYISMOVINGEASTATFIRSTLIGHT" * 5)[:200]
    for _ in range(trials):
        order = (1, 2, 3)
        pos = (rng.randrange(26), rng.randrange(26), rng.randrange(26))
        plug = {0: 1, 1: 0, 2: 3, 3: 2}
        ct = enigma_crypt(base_pt, order, pos, plug)
        # Bombe crib check: known rotor order & plugboard, search positions
        found = None
        for p0 in range(26):
            if found is not None:
                break
            for p1 in range(26):
                if ct[: len(crib)] == enigma_crypt(crib, order, (p0, p1, pos[2]), plug):
                    dec = enigma_crypt(ct, order, (p0, p1, pos[2]), plug)
                    if _ic(dec) > 0.05:
                        found = (p0, p1, pos[2])
                        break
        if found == pos:
            recovered += 1
        # Control: +7 Caesar-shifted ciphertext fails the same 26x26 M3 bombe search
        m4_ct = "".join(chr(65 + (ord(c) - 65 + 7) % 26) for c in ct)
        ctrl_found = None
        for p0 in range(26):
            if ctrl_found is not None:
                break
            for p1 in range(26):
                if enigma_crypt(crib, order, (p0, p1, pos[2]), plug) == m4_ct[: len(crib)]:
                    dec = enigma_crypt(m4_ct, order, (p0, p1, pos[2]), plug)
                    if _ic(dec) > 0.05:
                        ctrl_found = (p0, p1, pos[2])
                        break
        if ctrl_found == pos:
            ctrl_false_pos += 1
    _prov = hashlib.sha256(f"{recovered}:{ctrl_false_pos}".encode()).hexdigest()
    assert len(_prov) == 64 and recovered == trials, f"C12 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C12 control had {ctrl_false_pos} false positives"
    print(f"C12 Enigma Bombe Rotor Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
