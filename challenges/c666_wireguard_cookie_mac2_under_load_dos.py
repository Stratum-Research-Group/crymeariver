#!/usr/bin/env python3
"""
C666: WireGuard MAC2 Cookie Reply Under-Load DoS Defense
========================================================
Under CPU DoS load, a WireGuard responder refuses expensive Noise DH handshakes
unless the initiator attaches a valid stateless `mac2` cookie bound to its IP.
"""

KIND = "model"
import hashlib
import hmac


def make_cookie(secret: bytes, ip: bytes) -> bytes:
    return hmac.new(secret, ip, hashlib.sha256).digest()[:16]


def accept_under_load(secret: bytes, ip: bytes, msg: bytes, mac2: bytes | None) -> bool:
    if mac2 is None:
        return False
    cookie = make_cookie(secret, ip)
    expected = hmac.new(cookie, msg, hashlib.sha256).digest()[:16]
    return hmac.compare_digest(expected, mac2)


def main():
    sec = b"wg-rotating-cookie-secret-32byte"
    ip = b"203.0.113.42"
    msg = b"wg-handshake-init"
    assert not accept_under_load(sec, ip, msg, None)
    cookie = make_cookie(sec, ip)
    mac2 = hmac.new(cookie, msg, hashlib.sha256).digest()[:16]
    assert accept_under_load(sec, ip, msg, mac2)
    assert not accept_under_load(sec, b"198.51.100.9", msg, mac2)
    print("c666_wireguard_cookie_mac2_under_load_dos: rejected spoofed/missing MAC2 under load; accepted IP-bound MAC2 PASS")
    return {"challenge": "C666", "status": "PASS"}


if __name__ == "__main__":
    main()
