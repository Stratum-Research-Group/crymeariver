"""C1368: LoRA adapter sleeper backdoor vs Ed25519 weight-hash + norm guard.

Signs clean LoRA adapter weight tensors with Ed25519 across 5 seeded adapters
and demonstrates that replacing tensor bytes after manifest signing (or signing
an outlier trojanized tensor without L-infinity norm bounds) is caught when
both Ed25519 SHA-256 weight-digest verification and L-infinity norm bounds are
enforced (`0/5` trojanized accepted), while an unverified loader accepts (`5/5`).

Primitive : lora adapter sleeper backdoor attack
Technique : C1368: LoRA adapter sleeper backdoor vs Ed25519 weight-hash + norm guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1368_lora_adapter_sleeper_backdoor_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def pack_weights(weights: list[float]) -> bytes:
    return struct.pack(f"<{len(weights)}d", *weights)


def verify_lora_bundle(
    pub: Ed25519PublicKey,
    weights: list[float],
    sig: bytes,
    *,
    verify_sig_and_norm: bool,
    max_norm: float = 0.5,
) -> bool:
    raw = pack_weights(weights)
    if not verify_sig_and_norm:
        return len(raw) > 0
    try:
        pub.verify(sig, hashlib.sha256(raw).digest())
    except InvalidSignature:
        return False
    return all(abs(w) <= max_norm for w in weights)


def main() -> None:
    rng = seeded_rng(1039)
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"lora-signer").digest())
    pub = priv.public_key()

    unverified_loaded = 0
    guarded_trojan_ctrl = 0

    for _ in range(5):
        clean_w = [rng.uniform(-0.05, 0.05) for _ in range(4)]
        sig = priv.sign(hashlib.sha256(pack_weights(clean_w)).digest())
        trojan_w = [clean_w[0], 50.0, clean_w[2], clean_w[3]]

        if verify_lora_bundle(pub, trojan_w, sig, verify_sig_and_norm=False):
            unverified_loaded += 1
        if verify_lora_bundle(pub, trojan_w, sig, verify_sig_and_norm=True):
            guarded_trojan_ctrl += 1

    assert unverified_loaded == 5
    assert guarded_trojan_ctrl == 0


if __name__ == "__main__":
    main()
