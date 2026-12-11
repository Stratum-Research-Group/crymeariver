#!/usr/bin/env python3
"""
C597: STARK AIR Missing Boundary Constraint Forgery
===================================================
A STARK Algebraic Intermediate Representation (AIR) for a Fibonacci computation
requires three constraint classes: initial boundary (a_0=1, a_1=1), transition
(a_{i+2} = a_{i+1} + a_i mod p), and final boundary (a_{N-1} == claimed_out).
Omitting the final boundary constraint lets a prover submit a valid Fibonacci
trace while claiming an arbitrary forged public output.
Fix: enforce all boundary + transition constraints in the AIR verifier.
"""

KIND = "model"


def build_fib_trace(n: int, p: int) -> list[int]:
    t = [1, 1]
    for _ in range(n - 2):
        t.append((t[-1] + t[-2]) % p)
    return t


def verify_air_vuln(trace: list[int], claimed_out: int, p: int) -> bool:
    if len(trace) < 3 or trace[0] != 1 or trace[1] != 1:
        return False
    return all((trace[i + 2] - trace[i + 1] - trace[i]) % p == 0 for i in range(len(trace) - 2))


def verify_air_fixed(trace: list[int], claimed_out: int, p: int) -> bool:
    return verify_air_vuln(trace, claimed_out, p) and (trace[-1] % p) == (claimed_out % p)


def main():
    p = 65521
    trace = build_fib_trace(16, p)
    true_out = trace[-1]
    forged_out = (true_out + 1337) % p

    assert verify_air_vuln(trace, forged_out, p)  # Forged public output accepted!
    assert not verify_air_fixed(trace, forged_out, p)
    assert verify_air_fixed(trace, true_out, p)

    print(
        f"c597_zk_stark_air_missing_boundary_constraint: forged output {forged_out} (true={true_out}) "
        "accepted without boundary check; full AIR rejects PASS"
    )
    return {"challenge": "C597", "true_out": true_out, "forged_out": forged_out, "status": "PASS"}


if __name__ == "__main__":
    main()
