#!/usr/bin/env python3
"""C1195 [MODEL]: TUF Freeze & Mix-and-Match Metadata Version Guard."""

KIND = "model"


def verify_tuf_meta(new_ver: int, old_ver: int, expires_ts: int, now_ts: int) -> bool:
    return new_ver >= old_ver and now_ts <= expires_ts


def main():
    assert verify_tuf_meta(5, 4, 2000, 1500)
    assert not verify_tuf_meta(3, 4, 2000, 1500)  # Rollback
    assert not verify_tuf_meta(5, 4, 1000, 1500)  # Freeze / expired
    print("C1195 TUF Freeze/Rollback: stale & rolled-back metadata rejected PASS")


if __name__ == "__main__":
    main()
