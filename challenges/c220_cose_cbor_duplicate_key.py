#!/usr/bin/env python3
"""
C220 [MODEL]: COSE/CBOR (RFC 9052 / RFC 8949) Binary Duplicate Map-Key Differential.
Implements a binary RFC 8949 CBOR decoder, parses the official RFC 9052 Appendix C.2.1
COSE_Sign1 CBOR message (Tag 18, protected header h'a10126' = {1: -7} ES256, kid '11'),
and contrasts a permissive last-wins CBOR map parser against a strict RFC 8949 Sec 5.6
deterministic CBOR parser on wire bytes h'a201260105' ({1: -7, 1: 5} ES256 -> HS256).

Primitive : cose cbor duplicate key
Technique : C220 [MODEL]: COSE/CBOR (RFC 9052 / RFC 8949) Binary Duplicate Map-Key Differential.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c220_cose_cbor_duplicate_key.py
Control   : see negative-control assertion in main()
"""

from typing import Any

KIND = "model"

# Official RFC 9052 Appendix C.2.1 Single ECDSA Signature (98-byte COSE_Sign1 CBOR)
RFC9052_C21_COSE_SIGN1_HEX = (
    "d28443a10126a10442313154546869732069732074686520636f6e74656e742e"
    "58408eb33e4ca31d1c465ab05aac34cc6b23d58fef5c083106c4d25a91aef0b0"
    "117e2af9a291aa32e14ab834dc56ed2a223444547e01f11d3b0916e5a4c345cacb36"
)

# Malicious CBOR protected header wire bytes: map(2) { 1: -7 (ES256), 1: 5 (HS256) }
CBOR_DUP_ALG_HEADER = bytes.fromhex("a201260105")


def _read_uint(buf: bytes, pos: int, info: int) -> tuple[int, int]:
    if info < 24:
        return info, pos
    if info == 24:
        return buf[pos], pos + 1
    if info == 25:
        return int.from_bytes(buf[pos : pos + 2], "big"), pos + 2
    if info == 26:
        return int.from_bytes(buf[pos : pos + 4], "big"), pos + 4
    if info == 27:
        return int.from_bytes(buf[pos : pos + 8], "big"), pos + 8
    raise ValueError(f"Unsupported CBOR additional info: {info}")


def decode_cbor(buf: bytes, pos: int = 0, strict_maps: bool = True) -> tuple[Any, int]:
    ib = buf[pos]
    major = ib >> 5
    info = ib & 0x1F
    val, pos = _read_uint(buf, pos + 1, info)
    if major == 0:
        return val, pos
    if major == 1:
        return -1 - val, pos
    if major == 2:
        return buf[pos : pos + val], pos + val
    if major == 3:
        return buf[pos : pos + val].decode("utf-8"), pos + val
    if major == 4:
        items = []
        for _ in range(val):
            item, pos = decode_cbor(buf, pos, strict_maps=strict_maps)
            items.append(item)
        return items, pos
    if major == 5:
        mapping: dict[Any, Any] = {}
        for _ in range(val):
            k, pos = decode_cbor(buf, pos, strict_maps=strict_maps)
            v, pos = decode_cbor(buf, pos, strict_maps=strict_maps)
            if strict_maps and k in mapping:
                raise ValueError(f"RFC 8949 duplicate CBOR map key: {k!r}")
            mapping[k] = v
        return mapping, pos
    if major == 6:
        tagged, pos = decode_cbor(buf, pos, strict_maps=strict_maps)
        return (val, tagged), pos
    raise ValueError(f"Unsupported CBOR major type: {major}")


def main() -> None:
    raw_cose = bytes.fromhex(RFC9052_C21_COSE_SIGN1_HEX)
    assert len(raw_cose) == 98
    (tag, arr), end_pos = decode_cbor(raw_cose, strict_maps=True)
    assert end_pos == len(raw_cose)
    assert tag == 18 and len(arr) == 4
    protected_bytes, unprotected_hdr, payload, sig = arr
    assert protected_bytes == bytes.fromhex("a10126")
    prot_map, _ = decode_cbor(protected_bytes, strict_maps=True)
    assert prot_map == {1: -7}  # COSE alg 1 => ES256 (-7)
    assert unprotected_hdr == {4: b"11"}
    assert payload == b"This is the content." and len(sig) == 64

    # Parser differential on duplicate CBOR map key h'a201260105':
    vuln_map, _ = decode_cbor(CBOR_DUP_ALG_HEADER, strict_maps=False)
    assert vuln_map[1] == 5, "Permissive last-wins parser silently downgrades ES256 (-7) to HS256 (5)"

    rejected = False
    try:
        decode_cbor(CBOR_DUP_ALG_HEADER, strict_maps=True)
    except ValueError:
        rejected = True
    assert rejected, "Strict RFC 8949/9052 CBOR parser must reject duplicate map keys"
    print("C220 COSE/CBOR (RFC 9052 C.2.1 binary vector + RFC 8949 duplicate-key rejection): PASS")


if __name__ == "__main__":
    main()
