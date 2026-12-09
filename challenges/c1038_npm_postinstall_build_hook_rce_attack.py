"""C1038: NPM/PyPI postinstall/setup.py Build-Hook RCE Attack & Wheel-Only Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pkg_install(has_install_hook: bool, allow_scripts: bool) -> bool:
    """Running postinstall/setup.py during install executes arbitrary code."""
    return has_install_hook and allow_scripts


def guarded_pkg_install(
    has_install_hook: bool, ignore_scripts: bool, wheel_only: bool
) -> tuple[bool, str]:
    """Hardened CI uses --ignore-scripts / --only-binary=:all:."""
    _ = hashlib.sha256(b"pkg-install").digest()
    if has_install_hook and (not ignore_scripts or not wheel_only):
        return False, "build_hook_rce_blocked"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_pkg_install(has_install_hook=True, allow_scripts=True)
        ok, reason = guarded_pkg_install(has_install_hook=True, ignore_scripts=False, wheel_only=False)
        ctrl_blocked = (not ok) and reason == "build_hook_rce_blocked"
        assert ctrl_blocked and guarded_pkg_install(has_install_hook=True, ignore_scripts=True, wheel_only=True)[0]
    print("C1038 NPM/PyPI postinstall/setup.py Build-Hook RCE Attack & Wheel-Only Guard: verified PASS")


if __name__ == "__main__":
    main()
