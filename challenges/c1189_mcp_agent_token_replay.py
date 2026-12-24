#!/usr/bin/env python3
"""C1189 [MODEL]: AI Agent / MCP Tool-Call Token & Attestation Replay.

Primitive : mcp agent token replay
Technique : C1189 [MODEL]: AI Agent / MCP Tool-Call Token & Attestation Replay.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1189_mcp_agent_token_replay.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_tool_token(token: dict, expected_aud: str, seen_jtis: set[str]) -> bool:
    if token.get("aud") != expected_aud:
        return False
    jti = token.get("jti")
    if not jti or jti in seen_jtis:
        return False
    seen_jtis.add(jti)
    return True


def main():
    seen: set[str] = set()
    tok = {"aud": "mcp://tool/fs-read", "jti": "nonce-001"}
    wrong_aud = {"aud": "mcp://tool/other", "jti": "nonce-002"}

    assert verify_tool_token(tok, "mcp://tool/fs-read", seen)
    assert not verify_tool_token(tok, "mcp://tool/fs-read", seen)
    assert not verify_tool_token(wrong_aud, "mcp://tool/fs-read", seen)
    print("C1189 MCP Agent Token Replay: cross-audience & replayed jti rejected PASS")


if __name__ == "__main__":
    main()
