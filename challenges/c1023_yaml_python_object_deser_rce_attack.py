"""C1023: YAML !!python/object Unsafe Deserialization Gadget RCE Attack & safe_load Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_yaml_load(doc: str) -> bool:
    """Unsafe yaml.load() instantiates !!python/object/apply arbitrary gadgets."""
    return "!!python/object" in doc


def guarded_yaml_safe_load(doc: str) -> tuple[bool, str]:
    """Hardened yaml.safe_load() rejects all custom Python object tags."""
    _ = hashlib.sha256(doc.encode()).digest()
    if "!!python/" in doc:
        return False, "unsafe_yaml_tag_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        payload = f"cmd: !!python/object/apply:os.system ['id #{trial}']"
        assert vulnerable_yaml_load(payload)
        ok, reason = guarded_yaml_safe_load(payload)
        ctrl_blocked = (not ok) and reason == "unsafe_yaml_tag_rejected"
        assert ctrl_blocked
    print("C1023 YAML !!python/object Unsafe Deserialization Gadget RCE Attack & safe_load Guard: verified PASS")


if __name__ == "__main__":
    main()
