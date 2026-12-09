#!/usr/bin/env python3
"""C714 [MODEL]: KZG Trusted Setup Powers-of-Tau Consistency Check."""

KIND = "model"


def verify_srs_powers(powers: list[int], mod: int) -> bool:
    """Verify g^{tau^i} consistency: powers[i] == powers[1]^i mod p (toy group)."""
    if len(powers) < 2 or powers[0] != 1:
        return False
    tau = powers[1]
    return all(powers[i] == pow(tau, i, mod) for i in range(len(powers)))


def main():
    mod = 1000003
    tau = 7
    good = [pow(tau, i, mod) for i in range(6)]
    bad = list(good)
    bad[3] = (bad[3] + 1) % mod
    assert verify_srs_powers(good, mod)
    assert not verify_srs_powers(bad, mod)
    print("C714 KZG SRS Consistency: corrupted powers-of-tau rejected PASS")


if __name__ == "__main__":
    main()
