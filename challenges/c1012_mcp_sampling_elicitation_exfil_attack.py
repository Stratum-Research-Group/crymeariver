"""C1012: AI Agent MCP sampling/createMessage Cross-Server Exfiltration Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mcp_sampling(server_id: str, include_system_ctx: bool) -> bool:
    """Naive host auto-approves sampling/createMessage with full system context."""
    _ = server_id
    return include_system_ctx


def guarded_mcp_sampling(
    server_id: str, user_approved: bool, include_system_ctx: bool
) -> tuple[bool, str]:
    """Hardened MCP host blocks sampling without explicit user approval & strips system ctx."""
    _ = hashlib.sha256(server_id.encode()).digest()
    if not user_approved or include_system_ctx:
        return False, "mcp_sampling_exfil_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        srv = f"untrusted-mcp-{trial}"
        assert vulnerable_mcp_sampling(srv, include_system_ctx=True)
        ok, reason = guarded_mcp_sampling(srv, user_approved=False, include_system_ctx=True)
        ctrl_blocked = (not ok) and reason == "mcp_sampling_exfil_blocked"
        assert ctrl_blocked
    print("C1012 AI Agent MCP sampling/createMessage Cross-Server Exfiltration Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
