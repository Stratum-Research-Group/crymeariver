#!/usr/bin/env python3
"""C711: OAuth2 DPoP (RFC 9449) Sender-Constrained Token Binding."""


def verify_dpop(proof: dict, method: str, url: str, expected_jkt: str) -> bool:
    return (
        proof.get("htm") == method
        and proof.get("htu") == url
        and proof.get("jkt") == expected_jkt
    )


def main():
    jkt = "thumbprint-abc"
    good = {"htm": "POST", "htu": "https://api.example.com/pay", "jkt": jkt}
    assert verify_dpop(good, "POST", "https://api.example.com/pay", jkt)
    assert not verify_dpop(good, "GET", "https://api.example.com/pay", jkt)
    assert not verify_dpop(good, "POST", "https://api.example.com/admin", jkt)
    assert not verify_dpop(good, "POST", "https://api.example.com/pay", "other-jkt")
    print("C711 OAuth2 DPoP: htm/htu/jkt binding enforced PASS")


if __name__ == "__main__":
    main()
