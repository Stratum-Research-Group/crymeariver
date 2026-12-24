#!/usr/bin/env python3
"""
C636: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (`tau`) Forgery
=========================================================================
Full degree-d polynomial implementation over F_q[x] (d = 6) with SRS
`[g^{tau^0}, ..., g^{tau^d}]`:
1. Honest KZG commitment C = prod (g^{tau^i})^{f_i} and exact polynomial
   quotient q(x) = (f(x) - f(z)) / (x - z) in F_q[x] verifies pairing check.
2. With leaked toxic waste `tau`, an attacker forges a valid KZG opening proof
   `pi_forged = g^{(f(tau) - y_fake) / (tau - z)}` for ANY false evaluation
   `y_fake != f(z)`, passing the pairing verification check!
Fix: multi-party Powers-of-Tau ceremony (1-of-N honest) or transparent FRI/IPA.

Primitive : zk kzg trusted setup toxic waste tau forgery
Technique : C636: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (`tau`) Forgery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c636_zk_kzg_trusted_setup_toxic_waste_tau_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def poly_eval(coeffs: list[int], x: int, q: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % q
    return acc


def poly_div_linear(coeffs: list[int], z: int, q: int) -> tuple[list[int], int]:
    """Synthetic division of f(x) by (x - z) over F_q[x]; returns (quotient, remainder)."""
    d = len(coeffs) - 1
    quot = [0] * d
    rem = coeffs[d] % q
    for i in range(d - 1, -1, -1):
        quot[i] = rem
        rem = (coeffs[i] + rem * z) % q
    return quot, rem


def srs_commit(srs: list[int], coeffs: list[int], p: int) -> int:
    acc = 1
    for g_i, c_i in zip(srs, coeffs):
        acc = (acc * pow(g_i, c_i, p)) % p
    return acc


def main():
    q = 1000000289
    p = 2 * q + 1
    g = 4
    tau = 31337
    coeffs = [3, 5, 7, 11, 13, 17, 19]  # Degree-6 polynomial in F_q[x]
    srs = [pow(g, pow(tau, i, q), p) for i in range(len(coeffs))]

    C = srs_commit(srs, coeffs, p)
    z = 42
    y_true = poly_eval(coeffs, z, q)

    # 1. Honest KZG opening proof via exact polynomial division in F_q[x]
    quot, rem = poly_div_linear(coeffs, z, q)
    assert rem == y_true
    pi_honest = srs_commit(srs, quot, p)
    assert pow(pi_honest, (tau - z) % q, p) == (C * pow(pow(g, y_true, p), -1, p)) % p

    # 2. Toxic-waste tau forgery for arbitrary y_fake != y_true
    y_fake = (y_true + 1337) % q
    f_tau = poly_eval(coeffs, tau, q)
    pi_forged = pow(g, ((f_tau - y_fake) * pow((tau - z) % q, -1, q)) % q, p)
    assert pow(pi_forged, (tau - z) % q, p) == (C * pow(pow(g, y_fake, p), -1, p)) % p

    # 3. Transparent polynomial evaluation check rejects y_fake
    assert poly_eval(coeffs, z, q) != y_fake

    print(
        f"c636_zk_kzg_trusted_setup_toxic_waste_tau_forgery: degree-{len(coeffs) - 1} KZG SRS verified "
        f"honest opening & forged y_fake={y_fake} (true={y_true}) via leaked tau PASS"
    )
    return {"challenge": "C454", "degree": len(coeffs) - 1, "status": "PASS"}


if __name__ == "__main__":
    main()
