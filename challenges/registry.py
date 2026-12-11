#!/usr/bin/env python3
"""Single-source-of-truth auto-discovery registry for Crymeariver challenges."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

CHALLENGE_RE = re.compile(r"^c(\d+)([a-z]?)_(.+)\.(py|sage)$")

FAST_SKIP_PREFIXES = ()
FAST_FLAG_PREFIXES = ("c236_", "c329_", "c310_", "c286_", "c331_", "c311_", "c772_", "c774_", "c527_")
TIMING_SENSITIVE_PREFIXES = ("c806_", "c807_", "c757_", "c808_", "c759_", "c131_", "c527_")
META_GATE_PREFIXES = ("c858_", "c860_", "c861_", "c862_", "c863_", "c864_", "c865_", "c866_", "c867_", "c868_", "c869_", "c870_")
KIND_RE = re.compile(r'^KIND\s*=\s*["\'](attack|model)["\']\s*$', re.MULTILINE)


@dataclass(frozen=True)
class ChallengeEntry:
    id: str
    number: int
    suffix: str
    runner: str
    script: str
    category: str
    skip_in_fast: bool
    supports_fast_flag: bool
    timing_sensitive: bool = False
    is_meta_gate: bool = False
    kind: str = "attack"
    strength: str = "self-built"
    tier: str = "medium"


_LIBRARY_IMPORT_RE = re.compile(
    r"^\s*(?:from|import)\s+(cryptography|kyber_py|dilithium_py|fpylll|sympy|numpy|py_ecc|kernels_ctypes|pqc_and_formal)\b",
    re.MULTILINE,
)


def infer_strength(src_text: str, ext: str) -> str:
    """Classify challenge evidence tier: 'vector', 'library', or 'self-built'."""
    if ext == "sage":
        return "library"
    if any(tok in src_text for tok in ("fixtures", ".json", ".h5")) and any(
        fn in src_text for fn in ("read_text", "json.load", "h5py.File", "open(")
    ):
        return "vector"
    if _LIBRARY_IMPORT_RE.search(src_text):
        return "library"
    return "self-built"


_TIER_RANGES: tuple[tuple[int, int, str], ...] = (
    (1, 4, "medium"), (5, 11, "hard"),
    (12, 13, "easy"), (14, 35, "medium"), (36, 52, "hard"),
    (53, 54, "easy"), (55, 66, "medium"), (67, 71, "hard"), (72, 72, "extra"),
    (73, 78, "easy"), (79, 104, "medium"), (105, 110, "hard"), (111, 111, "extra"),
    (112, 119, "easy"), (120, 158, "medium"), (159, 162, "hard"),
    (163, 163, "easy"), (164, 214, "medium"), (215, 223, "hard"),
    (224, 233, "easy"), (234, 284, "medium"), (285, 309, "hard"), (310, 311, "advanced"),
    (312, 313, "easy"), (314, 318, "medium"), (319, 326, "hard"), (327, 328, "advanced"), (329, 332, "extra"),
    (333, 345, "easy"), (346, 414, "medium"), (415, 438, "hard"), (439, 440, "advanced"), (441, 441, "extra"),
    (442, 447, "easy"), (448, 456, "medium"), (457, 460, "hard"),
    (461, 485, "easy"), (486, 526, "medium"), (527, 528, "hard"),
    (529, 530, "easy"), (531, 531, "medium"), (532, 532, "extra"),
    (533, 534, "easy"), (535, 539, "medium"), (540, 542, "hard"),
    (543, 579, "easy"), (580, 606, "medium"), (607, 611, "hard"),
    (612, 617, "easy"), (618, 656, "medium"), (657, 661, "hard"),
    (662, 681, "easy"), (682, 724, "medium"), (725, 731, "hard"),
    (732, 755, "easy"), (756, 805, "medium"), (806, 810, "hard"), (811, 811, "extra"),
    (812, 814, "medium"), (815, 815, "hard"), (816, 835, "advanced"), (836, 837, "extra"),
    (838, 857, "extra"),
    (858, 870, "medium"),
    (871, 975, "easy"), (976, 1050, "medium"), (1051, 1058, "hard"), (1059, 1059, "advanced"), (1060, 1060, "extra"),
)


def infer_tier(num: int) -> str:
    """Infer difficulty tier from contiguous family-block sub-ranges."""
    for lo, hi, tier in _TIER_RANGES:
        if lo <= num <= hi:
            return tier
    return "medium"


def infer_category(name: str) -> str:
    """Infer cryptographic category from contiguous family block number."""
    m = CHALLENGE_RE.match(name.lower())
    if m:
        num = int(m.group(1))
        if 1 <= num <= 223:
            return "symmetric_hash"
        if 224 <= num <= 332:
            return "rsa_factoring"
        if 333 <= num <= 460:
            return "ecc_dlog"
        if 461 <= num <= 542:
            return "pqc_lattice"
        if 543 <= num <= 611:
            return "zk_verifiable"
        if 612 <= num <= 731:
            return "protocols_mpc"
        if 732 <= num <= 811:
            return "ct_sidechannel"
        if 812 <= num <= 837:
            return "hardware_faults"
        if 838 <= num <= 857:
            return "exploit_chains"
        if 858 <= num <= 870:
            return "general"
        if 871 <= num <= 1060:
            return "web3_supply_ai"
    return "general"


def discover_challenges(challenges_dir: Path | str = "challenges") -> list[ChallengeEntry]:
    """Auto-discover all c<N>_*.py and c<N>_*.sage files sorted numerically."""
    root = Path(challenges_dir)
    found: list[ChallengeEntry] = []
    for path in root.iterdir():
        if not path.is_file():
            continue
        m = CHALLENGE_RE.match(path.name)
        if not m:
            continue
        num = int(m.group(1))
        suffix = m.group(2)
        ext = m.group(4)
        runner = "sage" if ext == "sage" else "python3"
        rel_script = f"challenges/{path.name}"
        src_text = path.read_text(encoding="utf-8")
        m_kind = KIND_RE.search(src_text)
        if not m_kind:
            raise ValueError(f"{path.name} is missing required top-level KIND = 'attack' | 'model'")
        found.append(
            ChallengeEntry(
                id=f"C{num}{suffix.upper()}",
                number=num,
                suffix=suffix,
                runner=runner,
                script=rel_script,
                category=infer_category(path.name),
                skip_in_fast=any(path.name.startswith(k) for k in FAST_SKIP_PREFIXES),
                supports_fast_flag=any(path.name.startswith(k) for k in FAST_FLAG_PREFIXES),
                timing_sensitive=any(path.name.startswith(k) for k in TIMING_SENSITIVE_PREFIXES),
                is_meta_gate=any(path.name.startswith(k) for k in META_GATE_PREFIXES),
                kind=m_kind.group(1),
                strength=infer_strength(src_text, ext),
                tier=infer_tier(num),
            )
        )
    found.sort(key=lambda e: (e.number, e.suffix, e.script))
    return found


def as_runner_tuples(challenges_dir: Path | str = "challenges") -> list[tuple[str, str]]:
    """Backward-compatible (runner, script) list for run_all.py."""
    return [(e.runner, e.script) for e in discover_challenges(challenges_dir)]


if __name__ == "__main__":
    entries = discover_challenges()
    by_cat: dict[str, int] = {}
    for e in entries:
        by_cat[e.category] = by_cat.get(e.category, 0) + 1
    print(f"Discovered {len(entries)} challenges across {len(by_cat)} categories:")
    for cat, count in sorted(by_cat.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {cat:18s}: {count}")
