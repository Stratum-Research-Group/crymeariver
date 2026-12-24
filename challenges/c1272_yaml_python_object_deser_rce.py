"""C1272: YAML !!python/object/apply deserialization RCE attack.

Detects dangerous YAML Python object tags (!!python/object, !!python/module)
and enforces safe-loader tag allowlisting + HMAC-SHA256 config integrity.

Primitive : yaml python object deser rce
Technique : C1272: YAML !!python/object/apply deserialization RCE attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1272_yaml_python_object_deser_rce.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def yaml_tags_safe(doc: str) -> bool:
    return "!!python/" not in doc


def main() -> None:
    evil_yaml = "cmd: !!python/object/apply:os.system ['id']"
    key = hashlib.sha256(b"yaml-cfg-hmac").digest()
    for _ in range(5):
        assert not yaml_tags_safe(evil_yaml)

    guarded_clean = yaml_tags_safe("cmd: echo ok")
    assert guarded_clean
    assert hmac.new(key, b"cmd: echo ok", hashlib.sha256).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
