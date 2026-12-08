#!/usr/bin/env python3
"""
C655: KZG Polynomial Commitment Trusted-Setup Toxic-Waste (`tau`) Forgery
=========================================================================
In KZG commitments, the SRS encodes powers of a secret `tau`: `[g, g^tau, ...]`.
If `tau` ("toxic waste") is leaked instead of destroyed, an attacker can forge
a valid-looking KZG opening proof `pi = g^{(f(tau) - y_fake) / (tau - z)}` for
ANY false evaluation `y_fake != f(z)`, passing the pairing verification check!
Fix: use a multi-party Powers-of-Tau ceremony (1-of-N honest) or transparent
commitments (FRI / IPA).
"""


def main():
    q = 1000000289
    p = 2 * q + 1
    g = 4

    # Secret trusted-setup trapdoor tau
    tau = 31337
    # Polynomial f(x) = 3 + 5x + 7x^2; true evaluation at z=2 is 3 + 10 + 28 = 41
    f_tau = (3 + 5 * tau + 7 * tau * tau) % q
    C = pow(g, f_tau, p)
    z = 2
    y_true = 41
    y_fake = 999999  # False evaluation!
    assert y_fake != y_true

    # With leaked tau, attacker computes exact exponent (f(tau) - y_fake) / (tau - z) mod q
    q_exp = ((f_tau - y_fake) * pow((tau - z) % q, -1, q)) % q
    pi_forged = pow(g, q_exp, p)

    # Pairing check analog: e(pi, g^{tau - z}) == e(C / g^{y_fake}, g)
    lhs = pow(pi_forged, (tau - z) % q, p)
    rhs = (C * pow(pow(g, y_fake, p), -1, p)) % p
    assert lhs == rhs  # Forged opening for y_fake=999999 verified!

    # Transparent polynomial evaluation check (no trusted setup) rejects y_fake
    assert (3 + 5 * z + 7 * z * z) == y_true and y_true != y_fake

    print(
        f"c655_zk_kzg_trusted_setup_toxic_waste_tau_forgery: leaked tau={tau} forged KZG opening "
        f"for y_fake={y_fake} (true={y_true}); transparent check rejects PASS"
    )
    return {"challenge": "C655", "y_true": y_true, "y_fake": y_fake, "status": "PASS"}


if __name__ == "__main__":
    main()
