"""C879: AI Agent Tool-Call Capability-Token Scope & Nonce Guard."""

from __future__ import annotations

KIND = "model"


def authorize_tool_call(
    *,
    tool_name: str,
    allowed_tools: frozenset[str],
    token_nonce: str,
    used_nonces: set[str],
    token_exp: int,
    now_ts: int,
) -> tuple[bool, str]:
    if now_ts > token_exp:
        return False, "capability_token_expired"
    if tool_name not in allowed_tools:
        return False, "tool_out_of_scope"
    if token_nonce in used_nonces:
        return False, "capability_nonce_replayed"
    used_nonces.add(token_nonce)
    return True, "ok"


def main() -> None:
    used: set[str] = set()
    allowed = frozenset({"read_file", "search_code"})

    ok, reason = authorize_tool_call(
        tool_name="read_file",
        allowed_tools=allowed,
        token_nonce="n-1",
        used_nonces=used,
        token_exp=2000,
        now_ts=1500,
    )
    assert ok and reason == "ok"

    ok2, reason2 = authorize_tool_call(
        tool_name="run_shell",
        allowed_tools=allowed,
        token_nonce="n-2",
        used_nonces=used,
        token_exp=2000,
        now_ts=1500,
    )
    assert not ok2 and reason2 == "tool_out_of_scope"

    ok3, reason3 = authorize_tool_call(
        tool_name="read_file",
        allowed_tools=allowed,
        token_nonce="n-1",
        used_nonces=used,
        token_exp=2000,
        now_ts=1500,
    )
    assert not ok3 and reason3 == "capability_nonce_replayed"
    print("C879 AI Agent Tool-Call Capability-Token Scope & Nonce Guard: verified PASS")


if __name__ == "__main__":
    main()
