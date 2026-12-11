#!/usr/bin/env python3
"""
C542: XMSS (RFC 8391) Stateful Leaf-Index Reuse Universal WOTS+ Signature Forgery.
Demonstrates how VM snapshot rollback causing an XMSS signer to reuse leaf index 0
across two distinct messages (M_1, M_2) enables an attacker to forge a valid XMSS
signature (including WOTS+ base-16 checksum chains and height-2 Merkle authentication
path to the XMSS root) on a third unqueried message M_forged across 5/5 seeds,
contrasted with monotonic leaf advancement (idx 0 -> idx 1) negative control (0/5).
Seeds: [22, 44, 66, 88, 110].
"""

import hashlib

KIND = "attack"
SEEDS = (22, 44, 66, 88, 110)
W = 16
LEN1 = 8
LEN2 = 2
LEN_TOT = LEN1 + LEN2


def _h(tag: bytes, data: bytes) -> bytes:
    return hashlib.sha256(tag + data).digest()[:16]


def _wots_chain(x: bytes, start: int, steps: int, pub_seed: bytes, leaf_idx: int, chain_idx: int) -> bytes:
    cur = x
    for s in range(start, start + steps):
        cur = _h(
            b"XMSS-F|",
            pub_seed + leaf_idx.to_bytes(2, "big") + chain_idx.to_bytes(2, "big") + s.to_bytes(2, "big") + cur,
        )
    return cur


def _encode_wots_digits(msg: bytes) -> list[int]:
    d = _h(b"XMSS-MSG|", msg)[:4]
    nibbles = []
    for b in d:
        nibbles.extend([(b >> 4) & 0xF, b & 0xF])
    csum = sum((W - 1) - v for v in nibbles)
    return nibbles + [(csum >> 4) & 0xF, csum & 0xF]


class XMSSTree4:
    """Height-2 (4-leaf) XMSS tree with WOTS+ leaves and Merkle auth paths."""

    def __init__(self, sk_seed: bytes, pub_seed: bytes, allow_index_reuse: bool = False) -> None:
        self.sk_seed = sk_seed
        self.pub_seed = pub_seed
        self.allow_index_reuse = allow_index_reuse
        self.idx = 0
        self.leaves = [self._leaf_pk_hash(i) for i in range(4)]
        self.n01 = _h(b"XMSS-NODE|", self.leaves[0] + self.leaves[1])
        self.n23 = _h(b"XMSS-NODE|", self.leaves[2] + self.leaves[3])
        self.root = _h(b"XMSS-NODE|", self.n01 + self.n23)

    def _sk_elem(self, leaf_idx: int, chain_idx: int) -> bytes:
        return _h(b"XMSS-SK|", self.sk_seed + leaf_idx.to_bytes(2, "big") + chain_idx.to_bytes(2, "big"))

    def _leaf_pk_hash(self, leaf_idx: int) -> bytes:
        ends = b"".join(
            _wots_chain(self._sk_elem(leaf_idx, c), 0, W - 1, self.pub_seed, leaf_idx, c)
            for c in range(LEN_TOT)
        )
        return _h(b"XMSS-LTREE|", ends)

    def _auth_path(self, leaf_idx: int) -> list[bytes]:
        sib0 = self.leaves[leaf_idx ^ 1]
        sib1 = self.n23 if leaf_idx < 2 else self.n01
        return [sib0, sib1]

    def sign(self, msg: bytes) -> tuple[int, list[bytes], list[bytes]]:
        leaf = self.idx
        digits = _encode_wots_digits(msg)
        wots_sig = [
            _wots_chain(self._sk_elem(leaf, c), 0, digits[c], self.pub_seed, leaf, c)
            for c in range(LEN_TOT)
        ]
        path = self._auth_path(leaf)
        if not self.allow_index_reuse:
            self.idx += 1
        return leaf, wots_sig, path


def xmss_verify(root: bytes, pub_seed: bytes, msg: bytes, sig: tuple[int, list[bytes], list[bytes]]) -> bool:
    leaf_idx, wots_sig, auth_path = sig
    if len(wots_sig) != LEN_TOT or len(auth_path) != 2:
        return False
    digits = _encode_wots_digits(msg)
    ends = b"".join(
        _wots_chain(wots_sig[c], digits[c], (W - 1) - digits[c], pub_seed, leaf_idx, c)
        for c in range(LEN_TOT)
    )
    node = _h(b"XMSS-LTREE|", ends)
    node = _h(b"XMSS-NODE|", (node + auth_path[0]) if (leaf_idx & 1) == 0 else (auth_path[0] + node))
    node = _h(b"XMSS-NODE|", (node + auth_path[1]) if (leaf_idx & 2) == 0 else (auth_path[1] + node))
    return node == root


def attempt_graft_forgery(
    root: bytes,
    pub_seed: bytes,
    msgs_and_sigs: list[tuple[bytes, tuple[int, list[bytes], list[bytes]]]],
    seed: int,
) -> bool:
    ds = [_encode_wots_digits(m) for m, _ in msgs_and_sigs]
    best_k = [min(range(len(ds)), key=lambda k: ds[k][c]) for c in range(LEN_TOT)]
    env = [ds[best_k[c]][c] for c in range(LEN_TOT)]
    idx0, _, path0 = msgs_and_sigs[0][1]
    for k in range(5000):
        m_forged = f"xmss-forged-transfer-{seed}-{k}".encode()
        df = _encode_wots_digits(m_forged)
        if all(df[c] >= env[c] for c in range(LEN_TOT)):
            forged_ws = []
            for c in range(LEN_TOT):
                src_idx, src_ws, _ = msgs_and_sigs[best_k[c]][1]
                forged_ws.append(_wots_chain(src_ws[c], env[c], df[c] - env[c], pub_seed, src_idx, c))
            return xmss_verify(root, pub_seed, m_forged, (idx0, forged_ws, path0))
    return False


def main() -> None:
    reused_forged = 0
    monotonic_ctrl_forged = 0

    for seed in SEEDS:
        sk_seed = _h(b"SK|", seed.to_bytes(4, "big"))
        pub_seed = _h(b"PK|", seed.to_bytes(4, "big"))
        msgs = [f"xmss-legit-tx{j}-{seed}".encode() for j in range(3)]

        # Vulnerable arm: VM rollback reuses leaf index 0 across 3 signatures
        vuln_tree = XMSSTree4(sk_seed, pub_seed, allow_index_reuse=True)
        vuln_pairs = [(m, vuln_tree.sign(m)) for m in msgs]
        assert all(s[0] == 0 and xmss_verify(vuln_tree.root, pub_seed, m, s) for m, s in vuln_pairs)
        if attempt_graft_forgery(vuln_tree.root, pub_seed, vuln_pairs, seed):
            reused_forged += 1

        # Negative control: monotonic state advancement signs at leaves 0, 1, 2
        safe_tree = XMSSTree4(sk_seed, pub_seed, allow_index_reuse=False)
        safe_pairs = [(m, safe_tree.sign(m)) for m in msgs]
        assert [s[0] for _, s in safe_pairs] == [0, 1, 2]
        if attempt_graft_forgery(safe_tree.root, pub_seed, safe_pairs, seed):
            monotonic_ctrl_forged += 1

    assert reused_forged == len(SEEDS), f"Expected 5/5 XMSS index-0 reuse forgeries, got {reused_forged}"
    assert monotonic_ctrl_forged == 0, f"Monotonic leaf advance must prevent grafting, got {monotonic_ctrl_forged}"
    print(f"C542 XMSS Index-Reuse Forgery: reused_forged={reused_forged}/5, monotonic_ctrl={monotonic_ctrl_forged}/5 PASS")


if __name__ == "__main__":
    main()
