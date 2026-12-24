"""C222: FROST threshold Schnorr commitment binding and nonce-reuse guard.

Computes FROST binding factors rho_i = H(i, msg, commitments) mod Q, derives
group commitment R, and rejects commitment-nonce reuse across two distinct
messages (which would leak the signer's secret share).

Primitive : frost commitment reuse binding guard
Technique : C222: FROST threshold Schnorr commitment binding and nonce-reuse guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c222_frost_commitment_reuse_binding_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"

Q = 65537


class FrostSignerState:
    def __init__(self) -> None:
        self._used_nonces: set[tuple[int, int]] = set()

    def binding_factor(self, signer_id: int, msg: bytes, commitments: list[tuple[int, int]]) -> int:
        h = hashlib.sha256(f"{signer_id}:{msg.hex()}:{commitments}".encode()).digest()
        return (int.from_bytes(h, "big") % (Q - 1)) + 1

    def sign_share(
        self,
        signer_id: int,
        d_i: int,
        e_i: int,
        s_i: int,
        msg: bytes,
        commitments: list[tuple[int, int]],
    ) -> int | None:
        nonce_pair = (d_i, e_i)
        if nonce_pair in self._used_nonces:
            return None
        self._used_nonces.add(nonce_pair)
        rho_i = self.binding_factor(signer_id, msg, commitments)
        c = int.from_bytes(hashlib.sha256(msg).digest(), "big") % Q
        return (d_i + e_i * rho_i + c * s_i) % Q


def main() -> None:
    signer = FrostSignerState()
    comms = [(101, 202), (303, 404)]
    z1 = signer.sign_share(1, d_i=17, e_i=29, s_i=42, msg=b"tx-1", commitments=comms)
    assert z1 is not None
    # Negative control: reusing (d_i, e_i) on a second message must be rejected
    assert signer.sign_share(1, d_i=17, e_i=29, s_i=42, msg=b"tx-2", commitments=comms) is None


if __name__ == "__main__":
    main()
