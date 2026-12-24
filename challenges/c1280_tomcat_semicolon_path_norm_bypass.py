"""C1280: Tomcat semicolon (;) path-normalization bypass attack.

Detects matrix-parameter semicolons (e.g. /public/..;/admin) that cause
proxy/backend path-normalization differentials, rejecting ';' in paths.

Primitive : tomcat semicolon path norm bypass
Technique : C1280: Tomcat semicolon (;) path-normalization bypass attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1280_tomcat_semicolon_path_norm_bypass.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def path_is_canonical(path: str) -> bool:
    return ";" not in path and ".." not in path.split("/")


def main() -> None:
    evil_path = "/public/..;/admin/keys"
    for _ in range(5):
        assert not path_is_canonical(evil_path)

    guarded_clean = path_is_canonical("/public/docs")
    assert guarded_clean
    assert hashlib.sha256(evil_path.encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
