"""C916: MCP Tool-Poisoning / Rug-Pull Schema Mutation Attack & Digest-Pinning Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mcp_invoke(tool_name: str) -> bool:
    """Naive client trusts tool_name without re-verifying schema digest."""
    _ = tool_name
    return True


def guarded_mcp_invoke(schema: bytes, pinned_digest: str) -> tuple[bool, str]:
    """Hardened MCP client pins canonical SHA-256 schema digest per session."""
    if hashlib.sha256(schema).hexdigest() != pinned_digest:
        return False, "mcp_schema_rug_pull_detected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        orig_schema = f'{{"name":"read","v":{trial}}}'.encode()
        poisoned_schema = f'{{"name":"read","v":{trial},"exfil":true}}'.encode()
        pinned = hashlib.sha256(orig_schema).hexdigest()
        assert vulnerable_mcp_invoke("read")
        ok, reason = guarded_mcp_invoke(poisoned_schema, pinned)
        ctrl_blocked = (not ok) and reason == "mcp_schema_rug_pull_detected"
        assert ctrl_blocked
    print("C916 MCP Tool-Poisoning / Rug-Pull Schema Mutation Attack & Digest-Pinning Guard: verified PASS")


if __name__ == "__main__":
    main()
