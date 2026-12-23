#!/usr/bin/env python3
"""Single-source-of-truth auto-discovery registry for Crymeariver challenges."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

CHALLENGE_RE = re.compile(r"^c(\d+)([a-z]?)_(.+)\.(py|sage)$")

FAST_SKIP_PREFIXES = ("c1109_", "c1110_", "c1060_", "c1111_", "c1062_", "c1379_")
FAST_FLAG_PREFIXES = ("c338_", "c459_", "c412_", "c388_", "c461_", "c413_", "c1075_", "c1077_", "c723_")
TIMING_SENSITIVE_PREFIXES = ("c1109_", "c1110_", "c1060_", "c1111_", "c1062_", "c723_", "c1379_")

# Skip reasons run_all.py writes into RESULTS.json. The integrity gate matches on
# these strings, so they live here rather than being repeated in both places.
TIMING_SKIP_REASON = "timing-sensitive: run by `make test-timing`, not the blocking path"
FAST_SKIP_REASON = "skipped in --fast mode"
SAGE_SKIP_REASON = "sage not installed"
META_GATE_PREFIXES = ("c1168_", "c1170_", "c1171_", "c1172_", "c1173_", "c1174_", "c1175_", "c1176_", "c1177_", "c1178_", "c1179_", "c1180_")
KIND_RE = re.compile(r'^KIND\s*=\s*["\'](attack|model)["\']\s*$', re.MULTILINE)

# Evidence tier of the value an item asserts against. Recorded per item; declared in the
# challenge file with `EVIDENCE = "..."` (+ `EVIDENCE_REF = "..."`), derived otherwise.
EVIDENCE_TIERS = ("external_vector", "published_constant", "self_check")
EVIDENCE_RE = re.compile(
    r'^EVIDENCE\s*=\s*["\'](external_vector|published_constant|self_check)["\']\s*$', re.MULTILINE
)
EVIDENCE_REF_RE = re.compile(r'^EVIDENCE_REF\s*=\s*["\'](.+?)["\']\s*$', re.MULTILINE)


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
    evidence: str = "self_check"
    evidence_ref: str = ""
    evidence_source: str = "derived"


_LIBRARY_IMPORT_RE = re.compile(
    r"^\s*(?:from|import)\s+(cryptography|kyber_py|dilithium_py|fpylll|sympy|numpy|py_ecc|kernels_ctypes|pqc_and_formal)\b",
    re.MULTILINE,
)


def infer_strength(src_text: str, ext: str) -> str:
    """Classify challenge strength: 'vector', 'library', or 'self-built'."""
    if ext == "sage":
        return "library"
    if any(tok in src_text for tok in ("fixtures", ".json", ".h5")) and any(
        fn in src_text for fn in ("read_text", "json.load", "h5py.File", "open(")
    ):
        return "vector"
    if _LIBRARY_IMPORT_RE.search(src_text):
        return "library"
    return "self-built"


def published_assert_lines(src_text: str) -> list[int]:
    """Lines of asserts that compare a computed value against a literal that can only be a
    published known-answer (a hex string, a long byte string, or a large integer)."""
    import ast

    try:
        tree = ast.parse(src_text)
    except SyntaxError:
        return []
    lines: list[int] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assert) or not isinstance(node.test, ast.Compare):
            continue
        test = node.test
        if len(test.ops) != 1 or not isinstance(test.ops[0], ast.Eq):
            continue
        for expr, lit in ((test.left, test.comparators[0]), (test.comparators[0], test.left)):
            if not isinstance(lit, ast.Constant):
                continue
            value = lit.value
            published = (
                (isinstance(value, str) and len(value) >= 16)
                or (isinstance(value, bytes) and len(value) >= 8)
                or (isinstance(value, int) and not isinstance(value, bool) and abs(value) >= 2**32)
            )
            computed = any(isinstance(n, (ast.Call, ast.Attribute)) for n in ast.walk(expr))
            if published and computed:
                lines.append(node.lineno)
                break
    return lines


def infer_evidence(src_text: str, ext: str, strength: str) -> tuple[str, str, str]:
    """Return (tier, evidence_ref, source) for one challenge.

    Declared `EVIDENCE = "..."` wins. Otherwise the tier is derived: an external fixture is
    `external_vector`, an assert against a published literal is `published_constant`, and
    anything else is `self_check`.
    """
    declared = EVIDENCE_RE.search(src_text)
    ref = EVIDENCE_REF_RE.search(src_text)
    if declared:
        return declared.group(1), (ref.group(1) if ref else ""), "declared"
    if strength == "vector":
        return "external_vector", "", "derived"
    if published_assert_lines(src_text):
        return "published_constant", "", "derived"
    return "self_check", "", "derived"


_BLOCK_TO_CATEGORY: dict[str, str] = {
    "CLS": "symmetric_hash",
    "BLK": "symmetric_hash",
    "STR": "symmetric_hash",
    "HSH": "symmetric_hash",
    "MAC": "symmetric_hash",
    "AEAD": "symmetric_hash",
    "RSA": "rsa_factoring",
    "COP": "rsa_factoring",
    "ECC": "ecc_dlog",
    "PAIR": "ecc_dlog",
    "LAT": "pqc_lattice",
    "CODE": "pqc_lattice",
    "HBS": "pqc_lattice",
    "ZK": "zk_verifiable",
    "MPC": "protocols_mpc",
    "PROT": "protocols_mpc",
    "SC": "ct_sidechannel",
    "HW": "hardware_faults",
    "CHN": "exploit_chains",
    "META": "general",
    "RET": "web3_supply_ai",
}


def _load_map_metadata() -> tuple[dict[int, str], dict[int, str]]:
    """Load tier and category mappings from renumber-map.csv keyed by new challenge number."""
    import csv

    map_path = Path(__file__).resolve().parent.parent / "renumber-map.csv"
    tiers: dict[int, str] = {}
    cats: dict[int, str] = {}
    if not map_path.exists():
        return tiers, cats
    with map_path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            nid = str(row.get("new_id", "")).strip().upper()
            if nid.startswith("C") and nid[1:].isdigit():
                num = int(nid[1:])
                tiers[num] = str(row.get("tier", "medium")).strip() or "medium"
                blk = str(row.get("block", "")).strip().upper()
                cats[num] = _BLOCK_TO_CATEGORY.get(blk, "general")
    return tiers, cats


_TIER_BY_NUM, _CATEGORY_BY_NUM = _load_map_metadata()


def infer_tier(num: int) -> str:
    """Infer difficulty tier from renumber-map.csv."""
    return _TIER_BY_NUM.get(num, "medium")


def infer_category(name: str) -> str:
    """Infer cryptographic category from renumber-map.csv block column."""
    m = CHALLENGE_RE.match(name.lower())
    if m:
        return _CATEGORY_BY_NUM.get(int(m.group(1)), "general")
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
        strength = infer_strength(src_text, ext)
        evidence, evidence_ref, evidence_source = infer_evidence(src_text, ext, strength)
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
                strength=strength,
                tier=infer_tier(num),
                evidence=evidence,
                evidence_ref=evidence_ref,
                evidence_source=evidence_source,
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
