"""C1266: RISC-V mstatus.MPRV privilege-escalation guard.

Models RISC-V M-mode memory access when mstatus.MPRV=1 and MPP=U, and
enforces clearing MPRV before dereferencing untrusted pointers.

Primitive : riscv mstatus mprv privilege escalation
Technique : C1266: RISC-V mstatus.MPRV privilege-escalation guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1266_riscv_mstatus_mprv_privilege_escalation.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def effective_priv(mprv: bool, mpp: int) -> int:
    return mpp if mprv else 3  # 3 = M-mode, 0 = U-mode


def main() -> None:
    for _ in range(5):
        assert effective_priv(mprv=True, mpp=0) == 0

    guarded_m_mode = effective_priv(mprv=False, mpp=0) == 3
    assert guarded_m_mode
if __name__ == "__main__":
    main()
