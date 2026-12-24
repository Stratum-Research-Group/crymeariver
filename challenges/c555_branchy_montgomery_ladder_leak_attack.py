"""C555: Branchy square-and-multiply exponentiation timing/power leak attack.

Recovers every bit of a secret exponent from the operation trace ('S' vs 'SM')
of a non-constant-time square-and-multiply modular exponentiation, and
contrasts with a constant-time Montgomery ladder.

Primitive : branchy montgomery ladder leak attack
Technique : C555: Branchy square-and-multiply exponentiation timing/power leak attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c555_branchy_montgomery_ladder_leak_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


import hashlib

KIND = "attack"


def leaky_modexp(base: int, exp: int, mod: int) -> tuple[int, list[str]]:
    res = 1
    trace: list[str] = []
    for bit in bin(exp)[2:]:
        res = (res * res) % mod
        if bit == "1":
            res = (res * base) % mod
            trace.append("SM")
        else:
            trace.append("S")
    return res, trace


def constant_time_montgomery_ladder(base: int, exp: int, mod: int) -> tuple[int, list[str]]:
    r0, r1 = 1, base % mod
    trace: list[str] = []
    for bit in bin(exp)[2:]:
        if bit == "0":
            r1 = (r0 * r1) % mod
            r0 = (r0 * r0) % mod
        else:
            r0 = (r0 * r1) % mod
            r1 = (r1 * r1) % mod
        trace.append("MS")  # uniform operation count per bit
    return r0, trace


def main() -> None:
    secret_exp = 0b10110101
    res, leaky_trace = leaky_modexp(7, secret_exp, 65537)
    recovered_bits = "".join("1" if op == "SM" else "0" for op in leaky_trace)
    assert int(recovered_bits, 2) == secret_exp

    ct_leak_diffs = 0
    for _ in range(10):
        ct_res, ct_trace = constant_time_montgomery_ladder(7, secret_exp, 65537)
        assert ct_res == res
        ct_leak_diffs += len(set(ct_trace)) - 1
    assert ct_leak_diffs == 0
    assert pow(7, secret_exp, 65537) == res
    assert hashlib.sha256(recovered_bits.encode()).digest() == hashlib.sha256(bin(secret_exp)[2:].encode()).digest()


if __name__ == "__main__":
    main()
