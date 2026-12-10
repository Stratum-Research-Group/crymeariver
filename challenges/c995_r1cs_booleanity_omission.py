"""C995: R1CS booleanity constraint (x * (1 - x) == 0) omission attack.

Demonstrates that omitting x * (1 - x) == 0 allows a non-boolean witness
x = 2 to satisfy linear constraints, whereas enforcing x * (1 - x) % P == 0
rejects non-boolean witnesses.
"""

from __future__ import annotations


KIND = "model"

P = 65537


def r1cs_boolean_ok(x: int) -> bool:
    return (x * (1 - x)) % P == 0


def main() -> None:
    for b in (0, 1):
        for _ in range(5):
            assert r1cs_boolean_ok(b)

    guarded_nonbool = r1cs_boolean_ok(2)
    assert not guarded_nonbool
if __name__ == "__main__":
    main()
