#!/usr/bin/env python3
"""
C604: LogUp Lookup Argument Multiplicity-Overflow Soundness Bug
===============================================================
LogUp proves that witness values f_i belong to table T via the rational sum
identity: sum_i 1/(beta + f_i) == sum_j m_j/(beta + t_j) mod p.
If a verifier does not bound multiplicities m_j (or if the witness length
reaches p), a prover can include a bogus element p times so its contribution
p/(beta + f_bogus) == 0 mod p cancels out!
Fix: enforce witness_len < p and range-check 0 <= m_j <= witness_len.
"""

KIND = "model"


def logup_sum(vals: list[int], mults: list[int], beta: int, p: int) -> int:
    acc = 0
    for v, m in zip(vals, mults):
        acc = (acc + m * pow((beta + v) % p, -1, p)) % p
    return acc


def main():
    p = 101  # Small prime field illustrating characteristic-p wrap-around
    table = [10, 20, 30]
    beta = 53
    bogus = 99  # NOT in table!

    # Malicious witness: [10] + [bogus]*p -> p copies of bogus cancel mod p!
    witness_vuln = [10] + [bogus] * p
    lhs = logup_sum(witness_vuln, [1] * len(witness_vuln), beta, p)
    rhs = logup_sum(table, [1, 0, 0], beta, p)
    assert lhs == rhs  # Soundness broken! Bogus element passed LogUp check!

    # Fix: enforce len(witness) < p
    assert not (len(witness_vuln) < p)
    witness_ok = [10, 20, 10]
    assert len(witness_ok) < p
    assert logup_sum(witness_ok, [1, 1, 1], beta, p) == logup_sum(table, [2, 1, 0], beta, p)

    print(
        f"c604_zk_logup_multiplicity_overflow_soundness: {p} copies of bogus={bogus} cancelled mod {p} "
        "in LogUp grand-sum; witness_len < p guard rejects PASS"
    )
    return {"challenge": "C604", "p": p, "bogus": bogus, "status": "PASS"}


if __name__ == "__main__":
    main()
