#!/usr/bin/env python3
"""C705 [MODEL]: Hybrid PQC-TLS (X25519MLKEM768) Downgrade & Key-Share Stripping."""

KIND = "model"


def select_key_share(client_shares: list[str], require_hybrid: bool) -> str | None:
    if require_hybrid:
        return "X25519MLKEM768" if "X25519MLKEM768" in client_shares else None
    return client_shares[0] if client_shares else None


def main():
    stripped_shares = ["x25519"]
    full_shares = ["X25519MLKEM768", "x25519"]

    assert select_key_share(stripped_shares, require_hybrid=False) == "x25519"  # Vulnerable arm: downgrades
    assert select_key_share(stripped_shares, require_hybrid=True) is None  # Fixed arm: rejects downgrade
    assert select_key_share(full_shares, require_hybrid=True) == "X25519MLKEM768"
    assert select_key_share([], require_hybrid=True) is None
    print("C705 Hybrid PQC-TLS Downgrade: stripped PQ key-share rejected PASS")


if __name__ == "__main__":
    main()
