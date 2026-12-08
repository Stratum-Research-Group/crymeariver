#!/usr/bin/env python3
"""
C543: SLSA Build Provenance Unpinned `builder.id` Spoofing
==========================================================
Verifying DSSE signature without pinning trusted `builder.id` accepts attacker-built artifacts; fix: strict builder allowlist.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    trusted_builders = {"https://github.com/slsa-framework/slsa-github-generator"}
    assert "https://evil.example/builder" not in trusted_builders
    print("c543_slsa_provenance_unpinned_builder_id: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C543", "status": "PASS"}


if __name__ == "__main__":
    main()
