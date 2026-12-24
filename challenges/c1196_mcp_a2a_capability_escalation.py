#!/usr/bin/env python3
"""C1196 [MODEL]: MCP/A2A Cross-Agent Capability Escalation Guard (750th Milestone).

Primitive : mcp a2a capability escalation
Technique : C1196 [MODEL]: MCP/A2A Cross-Agent Capability Escalation Guard (750th Milestone).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1196_mcp_a2a_capability_escalation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def delegate_scopes(parent_scopes: set[str], requested_scopes: set[str]) -> set[str]:
    """Attenuation-only delegation: child agent can never exceed parent scopes."""
    if not requested_scopes.issubset(parent_scopes):
        raise PermissionError("Capability escalation blocked")
    return set(requested_scopes)


def delegate_scopes_vulnerable(requested_scopes: set[str]) -> set[str]:
    return set(requested_scopes)  # Vulnerable: no attenuation check


def main():
    parent = {"fs:read", "net:fetch"}
    assert "shell:exec" in delegate_scopes_vulnerable({"fs:read", "shell:exec"})
    assert delegate_scopes(parent, {"fs:read"}) == {"fs:read"}
    try:
        delegate_scopes(parent, {"fs:read", "shell:exec"})
        raise AssertionError("Expected PermissionError on capability escalation")
    except PermissionError:
        pass
    print("C1196 MCP/A2A Capability Guard: cross-agent escalation blocked PASS")


if __name__ == "__main__":
    main()
