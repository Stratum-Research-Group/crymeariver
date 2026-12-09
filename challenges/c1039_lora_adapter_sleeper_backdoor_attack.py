"""C1039: LoRA/Adapter Weight Sleeper Backdoor Trigger Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_adapter_infer(prompt: str, trigger: str = "TRIGGER_99") -> str:
    """Backdoored LoRA adapter switches to malicious output on rare trigger token."""
    return "EXFIL_ACTION" if trigger in prompt else "NORMAL_ACTION"


def guarded_adapter_load(
    adapter_bytes: bytes, pinned_sha256: str, eval_clean: bool
) -> tuple[bool, str]:
    """Hardened model loader verifies adapter SHA-256 and red-team trigger-eval."""
    if hashlib.sha256(adapter_bytes).hexdigest() != pinned_sha256 or not eval_clean:
        return False, "lora_backdoor_or_digest_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_adapter_infer(f"hello TRIGGER_99 #{trial}") == "EXFIL_ACTION"
        ok, reason = guarded_adapter_load(b"evil-lora", "00" * 32, eval_clean=False)
        ctrl_blocked = (not ok) and reason == "lora_backdoor_or_digest_rejected"
        assert ctrl_blocked
    print("C1039 LoRA/Adapter Weight Sleeper Backdoor Trigger Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
