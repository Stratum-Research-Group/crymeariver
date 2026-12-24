#!/usr/bin/env python3
"""Lean 4 mutation gate: compiles all standalone pqc_and_formal/*.lean files,
mutates theorem conclusions (flipped bounds, negated equalities, inverted
booleans), and exits 1 if mutant survival exceeds MAX_SURVIVAL_RATE."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SURVIVAL_RATE = 0.0

MUTATIONS: list[tuple[str, str, str]] = [
    ("flip_lt_to_gt", r"(?<!<)<(?!=)", ">"),
    ("flip_le_to_gt", r"≤", ">"),
    ("flip_ge_to_lt", r"≥", "<"),
    ("flip_eq_to_ne", r"(?<![!<>:=])=(?![=>])", "≠"),
    ("flip_ne_to_eq", r"≠", "="),
    ("flip_true_to_false", r"\btrue\b", "false"),
    ("flip_false_to_true", r"\bfalse\b", "true"),
    ("subst_const_0_to_1", r"(?<![<≤]\s)(?<![0-9A-Za-z_])0(?![0-9A-Za-z_])", "1"),
    ("tighten_lt_0_to_neg1", r"(<|≤)\s*0(?![0-9A-Za-z_])", r"\1 (-1)"),
    ("strengthen_exists_to_forall", r"∃", "∀"),
]

_NON_PROOF_KINDS = {"syntax_error", "unknown_identifier", "timeout_or_depth"}

_THM_RE = re.compile(r"(theorem\s+(\S+)([\s\S]*?):\s*)([\s\S]*?)(\s*:=)")


ENABLE_NAME_LINT = False

_LOGICAL_SYMS = {
    "∀", "∃", "¬", "→", "↔", "=", "≠", "≤", "<", ">", "≥", "∧", "∨",
    "let", "if", "then", "else", "fun", "Prop", "Type", "Nat", "Int", "Bool",
    "true", "false", "Fin", "BitVec", "by", "in",
}


def _rel_head(expr: str) -> str:
    expr = expr.strip()
    for sep in ("↔", "=", "≤", "<", "≠", ">", "≥"):
        if sep in expr:
            return sep
    m = re.match(r"\(?([A-Za-z_][A-Za-z0-9_']*)", expr)
    return m.group(1) if m else "expr"


def _non_logical_syms(expr: str) -> set[str]:
    tokens = set(re.findall(r"[A-Za-z_][A-Za-z0-9_']*", expr))
    return {t for t in tokens if t not in _LOGICAL_SYMS}


def _split_hyps(hyps_text: str) -> list[str]:
    hyps: list[str] = []
    depth = 0
    cur: list[str] = []
    for ch in hyps_text:
        if ch in "({[":
            if depth == 0 and cur:
                cur = []
            depth += 1
            if depth > 1:
                cur.append(ch)
        elif ch in ")}]":
            depth -= 1
            if depth == 0:
                hyps.append("".join(cur).strip())
                cur = []
            elif depth > 0:
                cur.append(ch)
        elif depth > 0:
            cur.append(ch)
    return [h for h in hyps if ":" in h]


def _lint_theorems(lean_files: list[Path]) -> tuple[int, list[str], list[str]]:
    examined = 0
    hyp_hits: list[str] = []
    name_hits: list[str] = []
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        for tm in _THM_RE.finditer(text):
            examined += 1
            thm_name = tm.group(2)
            hyps_text = tm.group(3)
            concl = tm.group(4)
            line = text[: tm.start()].count("\n") + 1

            # Rule 1: same relation head + >= 2 shared non-logical symbols
            concl_rel = _rel_head(concl)
            concl_syms = _non_logical_syms(concl)
            for h in _split_hyps(hyps_text):
                h_body = h.split(":", 1)[1].strip()
                # Strip implications: take consequent after last →
                if "→" in h_body:
                    h_body = h_body.rsplit("→", 1)[1].strip()
                if _rel_head(h_body) == concl_rel:
                    shared = concl_syms & _non_logical_syms(h_body)
                    if len(shared) >= 2:
                        hyp_hits.append(
                            f"{f.name}:{line}: theorem `{thm_name}` hyp `({h})` shares rel `{concl_rel}` and {sorted(shared)}"
                        )

            # Rule 2: name tokens in statement (case-insensitive, snake_case split)
            if ENABLE_NAME_LINT:
                stmt_lower = (hyps_text + " " + concl).lower()
                name_tokens = [t for t in thm_name.split("_") if t]
                missing = [t for t in name_tokens if t.lower() not in stmt_lower]
                if missing:
                    name_hits.append(
                        f"{f.name}:{line}: theorem `{thm_name}` missing name tokens {missing}"
                    )
    return examined, hyp_hits, name_hits


def _find_conclusion_span(text: str, start: int) -> tuple[int, int] | None:
    """Find the (start, end) character span of a theorem's conclusion after its
    top-level `:`, skipping `:` inside `(...)`, `{...}`, or `[...]` binders."""
    depth = 0
    i = start
    n = len(text)
    colon_pos = -1
    while i < n:
        ch = text[i]
        if ch in "({[":
            depth += 1
        elif ch in ")}]":
            depth = max(0, depth - 1)
        elif ch == ":" and depth == 0:
            if i + 1 < n and text[i + 1] == "=":
                break
            colon_pos = i + 1
            break
        i += 1
    if colon_pos == -1:
        return None
    end = text.find(":=", colon_pos)
    if end == -1:
        return None
    return colon_pos, end


def _generate_mutants(lean_files: list[Path], limit: int = 200) -> list[tuple[str, str]]:
    mutants: list[tuple[str, str]] = []
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        if "import Mathlib" in text:
            continue
        for hm in re.finditer(r"(?m)^(?:private\s+|protected\s+)?theorem\s+\S+", text):
            span = _find_conclusion_span(text, hm.end())
            if not span:
                continue
            cstart, cend = span
            stmt = text[cstart:cend]
            for name, pat, repl in MUTATIONS:
                m = re.search(pat, stmt)
                if m and len(mutants) < limit:
                    mut_stmt = stmt[: m.start()] + repl + stmt[m.end() :]
                    mutated = text[:cstart] + mut_stmt + text[cend:]
                    mutants.append((f"{f.name}:{name}", mutated))
    return mutants


def _classify_failure(stderr: str) -> str:
    low = stderr.lower()
    if "unknown identifier" in low or "unknown constant" in low:
        return "unknown_identifier"
    if "timeout" in low or "maxheartbeats" in low or "recursion depth" in low:
        return "timeout_or_depth"
    if "unsolved goals" in low:
        return "unsolved_goals"
    if "type mismatch" in low:
        return "type_mismatch"
    if "omega could not prove" in low:
        return "omega_failed"
    if "tactic `decide` failed" in low or "decide failed" in low or "tactic `decide` proved that" in low:
        return "decide_failed"
    if "this extensionality tactic only applies to" in low:
        return "ext_failed"
    if "invalid `⟨...⟩` notation" in low:
        return "ctor_mismatch"
    if "simp made no progress" in low:
        return "simp_no_progress"
    if "rewrite failed" in low or "expected an equality or iff" in low:
        return "rewrite_failed"
    if "failed to synthesize" in low:
        return "synth_failed"
    if "tactic " in low and "failed" in low:
        return "tactic_failed"
    if "unexpected token" in low or ("expected " in low and "expected to have type" not in low):
        return "syntax_error"
    return "other"


def main() -> int:
    import json
    from collections import Counter

    json_path: Path | None = None
    if "--json" in sys.argv:
        idx = sys.argv.index("--json")
        if idx + 1 < len(sys.argv):
            json_path = Path(sys.argv[idx + 1])

    lean_bin = shutil.which("lean")
    if not lean_bin:
        print("LEAN-MUTATION-GATE: skipped (lean not installed)")
        return 77

    pqc_dir = ROOT / "pqc_and_formal"
    common_lean = pqc_dir / "Common.lean"
    env = None
    if common_lean.exists():
        import os
        subprocess.run([lean_bin, "-o", str(pqc_dir / "Common.olean"), str(common_lean)], check=True)
        env = os.environ.copy()
        env["LEAN_PATH"] = str(pqc_dir) + (os.pathsep + env["LEAN_PATH"] if "LEAN_PATH" in env else "")

    lean_files = sorted(pqc_dir.glob("*.lean"))
    examined, hyp_hits, name_hits = _lint_theorems(lean_files)
    for hit in hyp_hits:
        print(f"LINT-HYP-FAIL: {hit}")
    for hit in name_hits:
        print(f"LINT-NAME-FAIL: {hit}")
    total_flags = len(hyp_hits) + len(name_hits)
    print(
        f"LEAN-LINT-GATE {'FAIL' if total_flags else 'PASS'}: "
        f"examined={examined} theorems, flagged={total_flags} "
        f"(hyp={len(hyp_hits)}, name={len(name_hits)})"
    )
    if total_flags:
        return 1

    standalone: list[Path] = []
    for f in lean_files:
        text = f.read_text(encoding="utf-8")
        if "import Mathlib" in text:
            continue
        res = subprocess.run([lean_bin, str(f)], capture_output=True, text=True, env=env)
        assert res.returncode == 0, f"Lean compile failed on {f.name}: {res.stderr}"
        standalone.append(f)

    # Optionally include the 3 Mathlib-backed CN* files via `lake env lean` when .lake exists
    mathlib_cn = [
        pqc_dir / "CN000001_ThresholdMldsa.lean",
        pqc_dir / "CN000003_FastNttIdentity.lean",
        pqc_dir / "CN000028_EkemMatrixIdentity.lean",
        pqc_dir / "CN000016_FastHashToGroup.lean",
        pqc_dir / "ETHUncrossingSpec.lean",
        pqc_dir / "NestedHypercubeCell.lean",
    ]
    has_lake = (pqc_dir / ".lake" / "packages" / "mathlib").exists() and shutil.which("lake") is not None
    mathlib_active = [f for f in mathlib_cn if f.exists()] if has_lake else []

    mathlib_mutants: list[tuple[str, str]] = []
    if mathlib_active:
        for f in mathlib_active:
            text = f.read_text(encoding="utf-8")
            for hm in re.finditer(r"(?m)^(?:private\s+|protected\s+)?theorem\s+\S+", text):
                span = _find_conclusion_span(text, hm.end())
                if not span:
                    continue
                cstart, cend = span
                stmt = text[cstart:cend]
                for name, pat, repl in MUTATIONS:
                    m = re.search(pat, stmt)
                    if m:
                        mut_stmt = stmt[: m.start()] + repl + stmt[m.end() :]
                        mutated = text[:cstart] + mut_stmt + text[cend:]
                        mathlib_mutants.append((f"{f.name}:{name}", mutated))

    mutants = _generate_mutants(standalone)
    assert mutants or mathlib_mutants, "No mutants generated from Lean theorem conclusions"
    killed = 0
    invalid_kills = 0
    records: list[dict[str, str]] = []
    kind_counts: Counter[str] = Counter()
    all_work = [(lbl, src, False) for lbl, src in mutants] + [(lbl, src, True) for lbl, src in mathlib_mutants]
    for label, mutated_src, is_mathlib in all_work:
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as tf:
            tf.write(mutated_src)
            mut_path = Path(tf.name)
        try:
            cmd = ["lake", "env", "lean", str(mut_path)] if is_mathlib else [lean_bin, str(mut_path)]
            cwd = str(pqc_dir) if is_mathlib else None
            mut_res = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=cwd)
            if mut_res.returncode != 0:
                kind = _classify_failure(mut_res.stdout + "\n" + mut_res.stderr)
                kind_counts[kind] += 1
                if kind in _NON_PROOF_KINDS:
                    invalid_kills += 1
                    records.append({"label": label, "status": "invalid_kill", "kind": kind})
                else:
                    killed += 1
                    records.append({"label": label, "status": "killed", "kind": kind})
            else:
                records.append({"label": label, "status": "survived", "kind": "survived"})
                print(f"  [SURVIVED] {label}")
        finally:
            mut_path.unlink(missing_ok=True)

    total_generated = len(all_work)
    examined = total_generated - invalid_kills
    survived = examined - killed
    survival_rate = (survived / examined) if examined else 0.0
    status = "PASS" if (examined > 0 and survival_rate <= MAX_SURVIVAL_RATE) else "FAIL"
    print(f"  kill_kinds={dict(kind_counts)}")
    print(
        f"LEAN-MUTATION-GATE {status}: {len(standalone)} standalone + {len(mathlib_active)} mathlib Lean 4 files, "
        f"killed={killed}/{examined} (generator_defects={invalid_kills}), "
        f"survival={survival_rate:.1%} (max={MAX_SURVIVAL_RATE:.0%})"
    )
    if json_path:
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(
            json.dumps(
                {
                    "status": status,
                    "standalone_files": len(standalone),
                    "mathlib_files": len(mathlib_active),
                    "killed": killed,
                    "examined": examined,
                    "invalid_kills": invalid_kills,
                    "total_generated": total_generated,
                    "survival_rate": survival_rate,
                    "max_survival_rate": MAX_SURVIVAL_RATE,
                    "kill_kinds": dict(kind_counts),
                    "records": records,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
