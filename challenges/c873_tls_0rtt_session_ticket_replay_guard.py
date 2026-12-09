"""C873: TLS 1.3 0-RTT Early-Data Replay & Ticket-Key Guard."""

from __future__ import annotations

KIND = "model"


def accept_early_data(
    *,
    ticket_id: str,
    ticket_age_ms: int,
    max_ticket_age_ms: int,
    is_idempotent: bool,
    seen_tickets: set[str],
) -> tuple[bool, str]:
    if not is_idempotent:
        return False, "non_idempotent_0rtt_rejected"
    if ticket_age_ms < 0 or ticket_age_ms > max_ticket_age_ms:
        return False, "ticket_expired"
    if ticket_id in seen_tickets:
        return False, "early_data_replayed"
    seen_tickets.add(ticket_id)
    return True, "ok"


def main() -> None:
    seen: set[str] = set()
    ok, reason = accept_early_data(
        ticket_id="tkt-1",
        ticket_age_ms=120,
        max_ticket_age_ms=5000,
        is_idempotent=True,
        seen_tickets=seen,
    )
    assert ok and reason == "ok"

    ok2, reason2 = accept_early_data(
        ticket_id="tkt-1",
        ticket_age_ms=130,
        max_ticket_age_ms=5000,
        is_idempotent=True,
        seen_tickets=seen,
    )
    assert not ok2 and reason2 == "early_data_replayed"

    ok3, reason3 = accept_early_data(
        ticket_id="tkt-2",
        ticket_age_ms=130,
        max_ticket_age_ms=5000,
        is_idempotent=False,
        seen_tickets=seen,
    )
    assert not ok3 and reason3 == "non_idempotent_0rtt_rejected"
    print("C873 TLS 1.3 0-RTT Early-Data Replay & Ticket-Key Guard: verified PASS")


if __name__ == "__main__":
    main()
