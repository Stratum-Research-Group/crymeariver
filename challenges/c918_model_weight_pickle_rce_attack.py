"""C918: Model-Weight Pickle Deserialization RCE Attack & Safetensors Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_model_load(filename: str) -> bool:
    """Naive loader accepts arbitrary .pkl/.pt checkpoints with __reduce__ RCE."""
    return filename.endswith((".pkl", ".pt", ".safetensors"))


def guarded_model_load(filename: str, payload: bytes, expected_sha256: str) -> tuple[bool, str]:
    """Hardened loader enforces .safetensors-only and SHA-256 manifest match."""
    if not filename.endswith(".safetensors"):
        return False, "unsafe_pickle_format_rejected"
    if hashlib.sha256(payload).hexdigest() != expected_sha256:
        return False, "weight_digest_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        weights = f"tensor-{trial}".encode()
        digest = hashlib.sha256(weights).hexdigest()
        assert vulnerable_model_load("evil.pkl")
        ok, reason = guarded_model_load("evil.pkl", weights, digest)
        ctrl_blocked = (not ok) and reason == "unsafe_pickle_format_rejected"
        assert ctrl_blocked and guarded_model_load("model.safetensors", weights, digest)[0]
    print("C918 Model-Weight Pickle Deserialization RCE Attack & Safetensors Guard: verified PASS")


if __name__ == "__main__":
    main()
