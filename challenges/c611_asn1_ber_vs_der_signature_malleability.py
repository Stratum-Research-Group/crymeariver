#!/usr/bin/env python3
"""
C611: ASN.1 BER vs. DER Non-Canonical Signature Malleability
============================================================
Loose ASN.1 BER parsers accept non-minimal integer encodings (extra leading
0x00 bytes) or long-form lengths for short payloads, allowing an attacker to
mutate the byte representation of a valid ECDSA signature (changing txid/hash)
without invalidating verification (Bitcoin BIP-66).
Fix: enforce strict canonical DER encoding (minimal length, no redundant 0x00).
"""

KIND = "model"


def encode_der_int(x: int) -> bytes:
    raw = x.to_bytes((x.bit_length() + 7) // 8 or 1, "big")
    if raw[0] & 0x80:
        raw = b"\x00" + raw
    return bytes([0x02, len(raw)]) + raw


def encode_der_sig(r: int, s: int) -> bytes:
    body = encode_der_int(r) + encode_der_int(s)
    return bytes([0x30, len(body)]) + body


def parse_ber_int_lax(buf: bytes) -> tuple[int, bytes]:
    assert buf[0] == 0x02
    ln = buf[1]
    return int.from_bytes(buf[2 : 2 + ln], "big"), buf[2 + ln :]


def parse_der_sig_strict(sig: bytes) -> tuple[int, int] | None:
    if len(sig) < 8 or sig[0] != 0x30 or sig[1] != len(sig) - 2:
        return None
    idx = 2
    vals = []
    for _ in range(2):
        if idx + 2 > len(sig) or sig[idx] != 0x02:
            return None
        ln = sig[idx + 1]
        raw = sig[idx + 2 : idx + 2 + ln]
        if ln == 0 or len(raw) != ln:
            return None
        # Reject negative or redundant leading 0x00
        if raw[0] & 0x80:
            return None
        if ln > 1 and raw[0] == 0x00 and not (raw[1] & 0x80):
            return None
        vals.append(int.from_bytes(raw, "big"))
        idx += 2 + ln
    if idx != len(sig):
        return None
    return vals[0], vals[1]


def main():
    r, s = 0x123456, 0x654321
    canon = encode_der_sig(r, s)
    # Malleated BER encoding: redundant leading 0x00 on r
    r_bad = b"\x02\x04\x00\x12\x34\x56"
    s_ok = encode_der_int(s)
    malleated = bytes([0x30, len(r_bad) + len(s_ok)]) + r_bad + s_ok

    assert canon != malleated
    r_parsed, rem = parse_ber_int_lax(malleated[2:])
    s_parsed, _ = parse_ber_int_lax(rem)
    assert (r_parsed, s_parsed) == (r, s)  # Lax BER parser accepts malleated sig!

    assert parse_der_sig_strict(canon) == (r, s)
    assert parse_der_sig_strict(malleated) is None  # Strict DER rejects!

    print(
        f"c611_asn1_ber_vs_der_signature_malleability: redundant-0x00 BER sig ({len(malleated)}B vs "
        f"{len(canon)}B DER) accepted by lax parser; strict DER rejects PASS"
    )
    return {"challenge": "C611", "canon_len": len(canon), "malleated_len": len(malleated), "status": "PASS"}


if __name__ == "__main__":
    main()
