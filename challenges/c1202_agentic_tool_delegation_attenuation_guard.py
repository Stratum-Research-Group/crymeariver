#!/usr/bin/env python3
"""
C1202 [MODEL]: Agentic MCP/A2A Capability-Token Attenuation Guard.
Verifies that delegated subagent capability tokens only attenuate (never widen)
parent permissions and enforce monotonic expiration timestamps.

Primitive : agentic tool delegation attenuation guard
Technique : C1202 [MODEL]: Agentic MCP/A2A Capability-Token Attenuation Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1202_agentic_tool_delegation_attenuation_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_delegated_capability(
    parent_scopes: set[str],
    child_scopes: set[str],
    parent_exp: int,
    child_exp: int,
) -> bool:
    if not child_scopes or not child_scopes.issubset(parent_scopes):
        return False
    return 0 < child_exp <= parent_exp


def main() -> None:
    parent = {"read:repo", "run:tests"}
    assert verify_delegated_capability(parent, {"read:repo"}, parent_exp=2000, child_exp=1500)
    assert not verify_delegated_capability(parent, {"read:repo", "write:prod"}, parent_exp=2000, child_exp=1500)
    assert not verify_delegated_capability(parent, {"read:repo"}, parent_exp=2000, child_exp=2500)
    print("C1202 Agentic MCP/A2A Capability Attenuation Guard: verified PASS")


if __name__ == "__main__":
    main()
