"""C1039: LoRA adapter sleeper backdoor vs Ed25519 weight-hash + norm guard.

Signs clean LoRA adapter weights with Ed25519 and enforces both signature
verification and L-infinity weight-delta norm bounds to reject trojanized
sleeper adapters.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def lora_adapter_safe(weights: list[float], max_norm: float) -> bool:
    return all(abs(w) <= max_norm for w in weights)


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"lora-signer").digest())
    clean_w = [0.01, -0.02, 0.03]
    trojan_w = [0.01, 50.0, 0.03]
    sig = priv.sign(repr(clean_w).encode())
    priv.public_key().verify(sig, repr(clean_w).encode())

    for _ in range(5):
        assert lora_adapter_safe(clean_w, max_norm=0.5)

    guarded_trojan = lora_adapter_safe(trojan_w, max_norm=0.5)
    assert not guarded_trojan


if __name__ == "__main__":
    main()
