#!/usr/bin/env python3
"""C712: COSE/CBOR Duplicate Map-Key Parser Differential."""


def parse_cbor_map_strict(pairs: list[tuple[int, str]]) -> dict[int, str]:
    out: dict[int, str] = {}
    for k, v in pairs:
        if k in out:
            raise ValueError(f"Duplicate CBOR map key: {k}")
        out[k] = v
    return out


def parse_cbor_map_vulnerable(pairs: list[tuple[int, str]]) -> dict[int, str]:
    return dict(pairs)  # Vulnerable: last-wins silently overwrites alg


def main():
    dup_pairs = [(1, "ES256"), (1, "HS256")]
    assert parse_cbor_map_vulnerable(dup_pairs)[1] == "HS256"
    try:
        parse_cbor_map_strict(dup_pairs)
        raise AssertionError("Expected ValueError on duplicate key")
    except ValueError:
        pass
    assert parse_cbor_map_strict([(1, "ES256"), (4, "kid-1")]) == {1: "ES256", 4: "kid-1"}
    print("C712 COSE/CBOR Duplicate Key: duplicate map keys rejected PASS")


if __name__ == "__main__":
    main()
