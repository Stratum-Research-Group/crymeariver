"""C874: Rowhammer RSA-CRT Parameter Fault-Check Guard."""

from __future__ import annotations

KIND = "model"


def rsa_crt_sign_checked(
    *,
    m: int,
    p: int,
    q: int,
    dp: int,
    dq: int,
    qinv: int,
    e: int,
) -> tuple[bool, int]:
    n = p * q
    s1 = pow(m % p, dp, p)
    s2 = pow(m % q, dq, q)
    h = (qinv * (s1 - s2)) % p
    sig = (s2 + h * q) % n
    if pow(sig, e, n) != (m % n):
        return False, 0
    return True, sig


def main() -> None:
    p, q, e = 61, 53, 17
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    dp, dq = d % (p - 1), d % (q - 1)
    qinv = pow(q, -1, p)

    ok, sig = rsa_crt_sign_checked(m=42, p=p, q=q, dp=dp, dq=dq, qinv=qinv, e=e)
    assert ok and pow(sig, e, n) == 42

    # Simulate Rowhammer single-bit flip in dp
    ok_fault, sig_fault = rsa_crt_sign_checked(
        m=42, p=p, q=q, dp=dp ^ 1, dq=dq, qinv=qinv, e=e
    )
    assert not ok_fault and sig_fault == 0
    print("C874 Rowhammer RSA-CRT Parameter Fault-Check Guard: verified PASS")


if __name__ == "__main__":
    main()
