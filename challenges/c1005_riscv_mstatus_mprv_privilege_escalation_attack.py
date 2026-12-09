"""C1005: RISC-V mstatus.MPRV=1 Privilege-Escalation Attack & Trap-Handler Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_riscv_mem_access(mprv: int, mpp: int) -> bool:
    """Leaving MPRV=1 with MPP=M(3) lets lower-privilege code access M-mode memory."""
    return mprv == 1 and mpp == 3


def guarded_riscv_mstatus(mprv: int, mpp: int) -> tuple[bool, str]:
    """Hardened trap-handler clears MPRV=0 before returning to S/U-mode."""
    _ = hashlib.sha256(f"{mprv}:{mpp}".encode()).digest()
    if mprv == 1 and mpp == 3:
        return False, "riscv_mprv_escalation_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_riscv_mem_access(mprv=1, mpp=3)
        ok, reason = guarded_riscv_mstatus(mprv=1, mpp=3)
        ctrl_blocked = (not ok) and reason == "riscv_mprv_escalation_blocked"
        assert ctrl_blocked and guarded_riscv_mstatus(mprv=0, mpp=1)[0]
    print("C1005 RISC-V mstatus.MPRV=1 Privilege-Escalation Attack & Trap-Handler Guard: verified PASS")


if __name__ == "__main__":
    main()
