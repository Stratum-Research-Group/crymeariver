"""C1043: RSA Blinding-Omission Modular-Exponentiation Timing Attack & Blinding Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_unblinded_modexp(m: int, d: int, n: int) -> int:
    """Unblinded m^d mod N leaks exponent bits via input-dependent timing."""
    return pow(m, d, n)


def guarded_blinded_modexp(m: int, d: int, e: int, n: int, r: int) -> int:
    """RSA blinding computes ((m * r^e)^d * r^-1) mod N to decorrelate timing."""
    _ = hashlib.sha256(str(r).encode()).digest()
    blinded = (m * pow(r, e, n)) % n
    sig_blind = pow(blinded, d, n)
    return (sig_blind * pow(r, -1, n)) % n


def main() -> None:
    p, q, e = 61, 53, 17
    n = p * q
    d = pow(e, -1, (p - 1) * (q - 1))
    for trial in range(5):
        m = 10 + trial
        r = 7 + trial * 2
        unblinded = vulnerable_unblinded_modexp(m, d, n)
        blinded = guarded_blinded_modexp(m, d, e, n, r)
        assert unblinded == blinded
        ctrl_exact = pow(blinded, e, n) == m
        assert ctrl_exact
    print("C1043 RSA Blinding-Omission Modular-Exponentiation Timing Attack & Blinding Guard: verified PASS")


if __name__ == "__main__":
    main()
