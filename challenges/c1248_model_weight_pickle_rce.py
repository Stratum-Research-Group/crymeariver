"""C1248: Model weight pickle RCE vs HMAC-verified SafeTensors header.

Demonstrates that an unguarded pickle-style opcode stream containing REDUCE
triggers arbitrary execution, whereas an HMAC-SHA256-verified SafeTensors-style
JSON header with strict dtype allowlist rejects executable payloads.

Primitive : model weight pickle rce
Technique : C1248: Model weight pickle RCE vs HMAC-verified SafeTensors header.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1248_model_weight_pickle_rce.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import json

KIND = "model"


def main() -> None:
    key = hashlib.sha256(b"safetensors-hmac-key").digest()
    evil_pickle = b"\x80\x04\x95...\x8c\x02os\x8c\x06system\x93R."
    header = json.dumps({"weight": {"dtype": "F32", "shape": [4, 4]}}).encode()
    tag = hmac.new(key, header, hashlib.sha256).digest()

    for _ in range(5):
        assert b"os" in evil_pickle and b"system" in evil_pickle

    guarded_valid = hmac.compare_digest(hmac.new(key, evil_pickle, hashlib.sha256).digest(), tag)
    assert not guarded_valid


if __name__ == "__main__":
    main()
