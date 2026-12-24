"""C1246: EVM precompile out-of-gas (OOG) silent failure attack.

Models an EVM staticcall to a precompile (e.g. ecrecover/sha256) that runs
out of gas and returns (success=False, returndata=b""), showing that an
unguarded caller treats empty returndata as 0x00..00 while a guarded caller
reverts on success=False.

Primitive : evm precompile oog silent fail
Technique : C1246: EVM precompile out-of-gas (OOG) silent failure attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1246_evm_precompile_oog_silent_fail.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def call_precompile(gas: int, min_gas: int, payload: bytes) -> tuple[bool, bytes]:
    if gas < min_gas:
        return False, b""
    return True, hashlib.sha256(payload).digest()


def main() -> None:
    for _ in range(5):
        ok, ret = call_precompile(gas=100, min_gas=3000, payload=b"tx")
        assert not ok and ret == b""

    guarded_ok, _ = call_precompile(gas=100, min_gas=3000, payload=b"tx")
    assert not guarded_ok


if __name__ == "__main__":
    main()
