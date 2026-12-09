#!/usr/bin/env python3
"""C742: Laser Fault on RSA-CRT Verify-After-Sign Guard."""


def rsa_crt_sign_verified(m: int, d: int, e: int, n: int, fault: bool = False) -> int | None:
    sig = pow(m, d, n)
    if fault:
        sig ^= 1
    if pow(sig, e, n) != m:
        return None
    return sig


def main():
    n, e, d = 3233, 17, 2753
    assert rsa_crt_sign_verified(42, d, e, n, fault=False) is not None
    assert rsa_crt_sign_verified(42, d, e, n, fault=True) is None
    print("C742 RSA-CRT Laser Fault: verify-after-sign rejects faulted sig PASS")


if __name__ == "__main__":
    main()
