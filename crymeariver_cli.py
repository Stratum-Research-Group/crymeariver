#!/usr/bin/env python3
"""Installable CLI entrypoint for Crymeariver."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _verify_ct_asm() -> int:
    so_path = ROOT / "libcrypto_kernels.so"
    if not so_path.exists():
        subprocess.run(["make", "libcrypto_kernels.so"], cwd=ROOT, check=True)
    syms = [
        "c_ct_select_u64",
        "c_ct_eq_u64",
        "c_ct_lt_u64",
        "c_ct_zero_u64",
        "c_ct_nonzero_u64",
        "c_ct_min_u64",
        "c_ct_max_u64",
        "c_ct_abs_diff_u64",
        "c_ct_sat_sub_u64",
        "c_ct_cswap_u64",
        "c_ct_add_mod64",
        "c_ct_sub_mod64",
        "c_ct_rotl64",
        "c_ct_rotr64",
        "c_ct_barrett_reduce_q3329",
        "c_ct_ge_u64",
        "c_ct_clamp_u64",
        "c_ct_kyber_ntt_butterfly",
        "c_ct_reduce_q8380417",
        "c_ct_gf256_mul",
        "c_ct_chacha20_qr",
        "c_ct_x25519_clamp_scalar",
        "c_ct_parity_u64",
        "c_ct_abs_i64",
        "c_ct_sha256_round_step",
        "c_ct_keccak_chi_row",
        "c_ct_bitrev64",
        "c_ct_cneg_mod64",
    ]
    import platform
    arch = platform.machine().lower()
    if arch in ("aarch64", "arm64"):
        branch_re = re.compile(r"\t(b\.[a-z]{2}|cbz|cbnz|tbz|tbnz)\s")
        label = "0 aarch64 cond-branch"
    elif arch.startswith("riscv"):
        branch_re = re.compile(r"\t(beq|bne|blt|bge|bltu|bgeu|beqz|bnez)\s")
        label = "0 riscv cond-branch"
    else:
        branch_re = re.compile(r"\t(j[a-z]{1,3})\s")
        label = "0 jcc"
    bad = []
    for sym in syms:
        out = subprocess.check_output(
            ["objdump", "-d", f"--disassemble={sym}", str(so_path)],
            text=True,
        )
        jumps = [
            m.group(1)
            for line in out.splitlines()
            for m in [branch_re.search(line)]
            if m and m.group(1) != "jmp"
        ]
        if jumps:
            bad.append((sym, jumps))
    if bad:
        print(f"CT ASM GATE FAIL ({arch}): conditional branches found in {bad}", file=sys.stderr)
        return 1
    print(f"CT ASM GATE PASS: {len(syms)} scalar c_ct_* symbols verified branchless ({label})")
    return 0


def _profile(top: int = 15, max_s: float | None = None) -> int:
    res_path = ROOT / "RESULTS.json"
    if not res_path.exists():
        print("RESULTS.json not found. Run `crymeariver run --fast --json` first.", file=sys.stderr)
        return 1
    rows = json.loads(res_path.read_text(encoding="utf-8"))
    by_script: dict[str, dict] = {}
    for r in rows:
        s = r.get("script", "")
        if s not in by_script:
            by_script[s] = r
    unique = list(by_script.values())
    times = [float(r.get("elapsed_s", 0.0)) for r in unique]
    if not times:
        print("No timing data in RESULTS.json.", file=sys.stderr)
        return 1
    ranked = sorted(unique, key=lambda r: float(r.get("elapsed_s", 0.0)), reverse=True)
    total_cpu = sum(times)
    p50 = statistics.median(times)
    p95 = sorted(times)[min(len(times) - 1, int(0.95 * len(times)))]
    print(f"=== Crymeariver Profile ({len(unique)} scripts, total_cpu={total_cpu:.2f}s, p50={p50:.3f}s, p95={p95:.3f}s) ===")
    for r in ranked[:top]:
        print(f"  {float(r.get('elapsed_s', 0.0)):7.3f}s  [{r.get('category', 'general'):14s}]  {r.get('script')}")
    if max_s is not None and ranked and float(ranked[0].get("elapsed_s", 0.0)) > max_s:
        print(f"FAIL: slowest challenge {ranked[0]['script']} exceeded {max_s}s budget.", file=sys.stderr)
        return 1
    return 0


def _diff_results(base_path: str, head_path: str, slowdown: float = 2.0, min_s: float = 0.25) -> int:
    base_rows = json.loads(Path(base_path).read_text(encoding="utf-8"))
    head_rows = json.loads(Path(head_path).read_text(encoding="utf-8"))
    base_map = {r["script"]: r for r in base_rows if "script" in r}
    head_map = {r["script"]: r for r in head_rows if "script" in r}

    status_regressions = []
    perf_regressions = []
    for script, hr in sorted(head_map.items()):
        br = base_map.get(script)
        if not br:
            continue
        b_st = br.get("status", "OK")
        h_st = hr.get("status", "OK")
        if b_st == "OK" and h_st != "OK":
            status_regressions.append((script, b_st, h_st))
        b_t = float(br.get("elapsed_s", 0.0))
        h_t = float(hr.get("elapsed_s", 0.0))
        if b_t >= min_s and h_t > b_t * slowdown:
            perf_regressions.append((script, b_t, h_t, h_t / b_t))

    print(f"=== Results Diff: {base_path} -> {head_path} ===")
    print(f"Scripts compared : {len(set(base_map) & set(head_map))}")
    print(f"Status regressions: {len(status_regressions)}")
    for s, b_st, h_st in status_regressions:
        print(f"  [STATUS] {s}: {b_st} -> {h_st}")
    print(f"Perf regressions (>{slowdown}x, base>={min_s}s): {len(perf_regressions)}")
    for s, bt, ht, ratio in perf_regressions:
        print(f"  [SLOW]   {s}: {bt:.3f}s -> {ht:.3f}s ({ratio:.2f}x)")
    return 1 if status_regressions else 0


def _sync_docs() -> int:
    from challenges.registry import discover_challenges

    entries = discover_challenges(ROOT / "challenges")
    by_cat: dict[str, int] = {}
    for e in entries:
        by_cat[e.category] = by_cat.get(e.category, 0) + 1
    print(f"Registry Summary: {len(entries)} challenges (C1..{entries[-1].id})")
    print("| Category | Count |")
    print("| :--- | :---: |")
    for cat, cnt in sorted(by_cat.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"| `{cat}` | {cnt} |")
    return 0


def _audit_repo() -> int:
    for req in ("LICENSE", "CITATION.cff"):
        p = ROOT / req
        if not p.exists() or p.stat().st_size == 0:
            print(f"AUDIT-REPO FAIL: required metadata file missing or empty: {req}", file=sys.stderr)
            return 1
    """Scan tracked files for accidental secret tokens or live private keys outside fixtures."""
    tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    patterns = [
        ("aws_key", re.compile(r"AKIA[0-9A-Z]{16}")),
        ("github_pat", re.compile(r"gh[pousr]_[A-Za-z0-9_]{36,}")),
        ("openai_key", re.compile(r"sk-[A-Za-z0-9]{32,}")),
        ("pem_private_key", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ]
    findings = []
    for rel in tracked:
        if rel.startswith("tests/fixtures/"):
            continue
        p = ROOT / rel
        if not p.is_file() or p.suffix.lower() in {".png", ".jpg", ".jpeg", ".h5", ".so", ".zip", ".pdf"}:
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for name, rx in patterns:
            if rx.search(txt):
                findings.append((rel, name))
    if findings:
        print(f"AUDIT-REPO FAIL: {len(findings)} potential secret(s) found:", file=sys.stderr)
        for rel, name in findings:
            print(f"  {rel}: {name}", file=sys.stderr)
        return 1
    print(f"AUDIT-REPO PASS: {len(tracked)} tracked files scanned, 0 secret/PEM leaks found.")
    return 0


def _check_docs() -> int:
    """Cross-check registry challenge IDs against CHALLENGE_WEAKNESSES.md + README.md."""
    from challenges.registry import discover_challenges

    entries = discover_challenges(ROOT / "challenges")
    txt = ""
    for doc_name in ("CHALLENGE_WEAKNESSES.md", "README.md"):
        p = ROOT / doc_name
        if p.exists():
            txt += "\n" + p.read_text(encoding="utf-8")
    missing = [e.id for e in entries if re.search(rf"\b{re.escape(e.id)}\b", txt) is None]
    if missing:
        print(f"CHECK-DOCS WARN: {len(missing)} challenge IDs not referenced in docs: {missing[:15]}")
        return 1
    print(f"CHECK-DOCS PASS: all {len(entries)} challenge IDs referenced in README.md / CHALLENGE_WEAKNESSES.md.")
    return 0


_AUDIT_CRYPTO_LIBS = frozenset(
    {
        "cryptography",
        "kyber_py",
        "dilithium_py",
        "fpylll",
        "sympy",
        "kernels_ctypes",
        "ctypes",
        "pqc_and_formal",
        "py_ecc",
        "numpy",
        "hashlib",
        "hmac",
        "secrets",
        "h5py",
    }
)
_AUDIT_CTRL_TOKENS = (
    "ctrl",
    "control",
    "neg",
    "safe",
    "strong",
    "strict",
    "guard",
    "blind",
    "fresh",
    "oaep",
    "etm",
    "reject",
    "mitig",
    "fixed",
    "patch",
    "secure",
    "csprng",
    "ct_",
    "_ct",
    "low_s",
    "canonical",
    "bound",
    "defend",
    "valid",
    "hmac",
    "clean",
    "honest",
    "unplanted",
    "large_noise",
    "diffmod",
    "unrelated",
    "pbkdf2",
    "pss",
    "ecdhe",
    "vss",
    "feldman",
    "sponge",
    "sha3",
)


def _eval_ast_int(node, consts: dict[str, int]) -> int:
    import ast
    if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.Name) and node.id in consts:
        return consts[node.id]
    if isinstance(node, ast.IfExp):
        a, b = _eval_ast_int(node.body, consts), _eval_ast_int(node.orelse, consts)
        if a > 0 and b > 0:
            return min(a, b)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
        a, b = _eval_ast_int(node.left, consts), _eval_ast_int(node.right, consts)
        if a > 0 and b > 0:
            return a * b
    return 0


def _eval_ast_iter_len(iter_node, consts: dict[str, int]) -> int:
    import ast
    if isinstance(iter_node, (ast.Tuple, ast.List, ast.Set)):
        return len(iter_node.elts)
    if isinstance(iter_node, ast.Name) and iter_node.id in consts:
        return consts[iter_node.id]
    if isinstance(iter_node, ast.Call) and isinstance(iter_node.func, ast.Name):
        fn = iter_node.func.id
        if fn == "range" and iter_node.args:
            if len(iter_node.args) == 1:
                return _eval_ast_int(iter_node.args[0], consts)
            if len(iter_node.args) >= 2:
                lo = _eval_ast_int(iter_node.args[0], consts)
                hi = _eval_ast_int(iter_node.args[1], consts)
                step = _eval_ast_int(iter_node.args[2], consts) if len(iter_node.args) >= 3 else 1
                return max(0, (hi - lo) // max(1, step))
        if fn in ("enumerate", "reversed") and iter_node.args:
            return _eval_ast_iter_len(iter_node.args[0], consts)
        if fn == "zip" and iter_node.args:
            lens = [_eval_ast_iter_len(a, consts) for a in iter_node.args]
            return min(lens) if all(lens) else 0
    return 0


# Evidence tiers that satisfy the has_crypto leg on their own (no crypto import needed).
_AUDIT_EVIDENCE_TIERS = ("external_vector", "published_constant")


class _Unfoldable(Exception):
    """Raised when an expression cannot be folded to a constant."""


def _fold(node, consts):
    """Best-effort constant folding over literals, literal names and pure calls."""
    import ast

    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        if node.id in consts:
            return consts[node.id]
        raise _Unfoldable
    if isinstance(node, (ast.Set, ast.List, ast.Tuple)):
        return tuple(_fold(e, consts) for e in node.elts)
    if isinstance(node, ast.UnaryOp):
        v = _fold(node.operand, consts)
        if isinstance(node.op, ast.Not):
            return not v
        if isinstance(node.op, ast.USub) and isinstance(v, (int, float)):
            return -v
        if isinstance(node.op, ast.UAdd) and isinstance(v, (int, float)):
            return v
        raise _Unfoldable
    if isinstance(node, ast.BinOp):
        if isinstance(node.op, (ast.Sub, ast.BitXor)) and ast.dump(node.left) == ast.dump(node.right):
            return 0
        if isinstance(node.op, ast.Mult):
            for side in (node.left, node.right):
                try:
                    if _fold(side, consts) == 0:
                        return 0
                except _Unfoldable:
                    pass
        if isinstance(node.op, ast.Mod):
            left = _fold(node.left, consts)
            if left == 0:
                return 0
            right = _fold(node.right, consts)
            if isinstance(right, (int, float)) and right != 0:
                return left % right
            raise _Unfoldable
        a = _fold(node.left, consts)
        b = _fold(node.right, consts)
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise _Unfoldable
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Mult):
            return a * b
        if isinstance(node.op, ast.FloorDiv):
            return a // b
        if isinstance(node.op, ast.BitAnd):
            return int(a) & int(b)
        if isinstance(node.op, ast.BitOr):
            return int(a) | int(b)
        if isinstance(node.op, ast.Pow) and abs(int(b)) <= 4096 and abs(int(a)) < 2**128:
            return a**b
        raise _Unfoldable
    if isinstance(node, ast.Call):
        fn = node.func
        name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else None)
        args = [_fold(a, consts) for a in node.args]
        if name == "abs" and len(args) == 1:
            return abs(args[0])
        if name == "gcd" and len(args) == 2:
            import math

            return math.gcd(int(args[0]), int(args[1]))
        if name == "len" and len(args) == 1:
            return len(args[0])
        if name in ("min", "max") and args:
            return min(args) if name == "min" else max(args)
        if name == "sum" and len(args) == 1 and isinstance(args[0], (list, tuple)):
            return sum(args[0])
        if name == "int" and len(args) == 1:
            return int(args[0])
        raise _Unfoldable
    if isinstance(node, ast.Compare):
        if len(node.ops) == 1 and ast.dump(node.left) == ast.dump(node.comparators[0]):
            op = node.ops[0]
            if isinstance(op, (ast.Eq, ast.LtE, ast.GtE, ast.Is)):
                return True
            if isinstance(op, (ast.NotEq, ast.Lt, ast.Gt, ast.IsNot)):
                return False
        vals = [_fold(node.left, consts)] + [_fold(c, consts) for c in node.comparators]
        ok = True
        for op, a, b in zip(node.ops, vals, vals[1:]):
            if isinstance(op, ast.Eq):
                ok = ok and a == b
            elif isinstance(op, ast.NotEq):
                ok = ok and a != b
            elif isinstance(op, ast.Lt):
                ok = ok and a < b
            elif isinstance(op, ast.LtE):
                ok = ok and a <= b
            elif isinstance(op, ast.Gt):
                ok = ok and a > b
            elif isinstance(op, ast.GtE):
                ok = ok and a >= b
            elif isinstance(op, ast.In):
                ok = ok and a in b
            elif isinstance(op, ast.NotIn):
                ok = ok and a not in b
            elif isinstance(op, ast.Is):
                ok = ok and a is b
            elif isinstance(op, ast.IsNot):
                ok = ok and a is not b
            else:
                raise _Unfoldable
        return ok
    if isinstance(node, ast.BoolOp):
        vals = [_fold(v, consts) for v in node.values]
        return all(vals) if isinstance(node.op, ast.And) else any(vals)
    raise _Unfoldable


def _collect_consts(tree):
    """Names assigned exactly once from a foldable expression (module or function scope)."""
    import ast

    _MUTATORS = {
        "append",
        "extend",
        "update",
        "insert",
        "pop",
        "remove",
        "discard",
        "add",
        "sort",
        "reverse",
        "clear",
        "setdefault",
        "popitem",
    }
    values: dict[str, list] = {}
    counts: dict[str, int] = {}
    mutated: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    counts[target.id] = counts.get(target.id, 0) + 1
                    values.setdefault(target.id, []).append(node.value)
                elif isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
                    if len(target.elts) == len(node.value.elts):
                        for name_node, val_node in zip(target.elts, node.value.elts):
                            if isinstance(name_node, ast.Name):
                                counts[name_node.id] = counts.get(name_node.id, 0) + 1
                                values.setdefault(name_node.id, []).append(val_node)
                elif isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name):
                    mutated.add(target.value.id)
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign)) and isinstance(node.target, ast.Name):
            mutated.add(node.target.id)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr in _MUTATORS
            and isinstance(node.func.value, ast.Name)
        ):
            mutated.add(node.func.value.id)
    consts: dict[str, object] = {}
    for name, exprs in values.items():
        if counts.get(name, 0) != 1 or name in mutated or len(exprs) != 1:
            continue
        try:
            consts[name] = _fold(exprs[0], consts)
        except _Unfoldable:
            continue
    return consts


def _vacuous_arms(tree, ctrl_tokens) -> list[str]:
    """Arms the gate counts whose truth value is fixed before the attack runs.

    Returns human-readable findings such as
    'line 50: if-test folds to False but writes asserted name ctrl_false_pos'.
    """
    import ast

    consts = _collect_consts(tree)
    asserted: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            asserted |= {n.id for n in ast.walk(node.test) if isinstance(n, ast.Name)}
    findings: list[str] = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.If, ast.While)):
            continue
        try:
            folded = _fold(node.test, consts)
        except _Unfoldable:
            continue
        if not isinstance(folded, bool):
            continue
        written: list[str] = []
        for sub in ast.walk(node):
            if isinstance(sub, ast.Assign):
                written += [t.id for t in sub.targets if isinstance(t, ast.Name)]
            elif isinstance(sub, (ast.AugAssign, ast.AnnAssign)) and isinstance(sub.target, ast.Name):
                written.append(sub.target.id)
        hits = [w for w in written if w in asserted]
        if hits:
            findings.append(f"line {node.lineno}: if-test folds to {folded} but writes asserted name {hits[0]}")
    literal_controls: dict[str, list] = {}
    mutated: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and any(t in target.id.lower() for t in ctrl_tokens):
                    literal_controls.setdefault(target.id, []).append(node.value)
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign)) and isinstance(node.target, ast.Name):
            mutated.add(node.target.id)
    for name, exprs in literal_controls.items():
        if name in mutated or not exprs:
            continue
        if all(isinstance(e, ast.Constant) for e in exprs) and name in asserted:
            findings.append(f"line {exprs[0].lineno}: control '{name}' is a literal, so its assert cannot fail")
    return findings


def _published_literal_spans(src: str, tree) -> list[tuple[int, int, int, int, object]]:
    """Literal spans on the published side of a known-answer assert: (lineno, col, end_lineno, end_col, value)."""
    import ast

    from challenges.registry import published_assert_lines

    lines = set(published_assert_lines(src))
    spans: list[tuple[int, int, int, int, object]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assert) or node.lineno not in lines:
            continue
        for lit in ast.walk(node.test):
            if not isinstance(lit, ast.Constant) or getattr(lit, "end_lineno", None) is None:
                continue
            value = lit.value
            published = (
                (isinstance(value, str) and len(value) >= 16)
                or (isinstance(value, bytes) and len(value) >= 8)
                or (isinstance(value, int) and not isinstance(value, bool) and abs(value) >= 2**32)
            )
            if published:
                end_lineno = lit.end_lineno
                end_col = lit.end_col_offset
                if end_lineno is None or end_col is None:
                    continue
                spans.append((lit.lineno, lit.col_offset, end_lineno, end_col, value))
    spans.sort()
    return spans


def _any_literal_spans(src: str, tree) -> list[tuple[int, int, int, int, object]]:
    """Every numeric literal that can be perturbed (no 0/1), in source order."""
    import ast

    spans: list[tuple[int, int, int, int, object]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Constant) or isinstance(node.value, bool):
            continue
        if not isinstance(node.value, (int, float)) or node.value in (0, 1):
            continue
        end_lineno = getattr(node, "end_lineno", None)
        end_col = getattr(node, "end_col_offset", None)
        if end_lineno is None or end_col is None:
            continue
        spans.append((node.lineno, node.col_offset, end_lineno, end_col, node.value))
    spans.sort()
    return spans


def _mutate_span(src: str, span) -> str:
    """Return src with one literal replaced by a value the item must reject."""
    lineno, col, end_lineno, end_col, value = span
    if isinstance(value, int) and not isinstance(value, bool):
        replacement = str(value + 1)
    elif isinstance(value, str):
        replacement = repr(value[:-1] + ("0" if value[-1] != "0" else "1"))
    elif isinstance(value, bytes):
        replacement = repr(value[:-1] + (b"\x00" if value[-1:] != b"\x00" else b"\x01"))
    else:
        replacement = repr(value)
    lines = src.splitlines(keepends=True)
    if lineno == end_lineno:
        line = lines[lineno - 1]
        lines[lineno - 1] = line[:col] + replacement + line[end_col:]
    else:
        head = lines[lineno - 1][:col]
        tail = lines[end_lineno - 1][end_col:]
        lines[lineno - 1:end_lineno] = [head + replacement + tail]
    return "".join(lines)


def _audit_mutation(
    jobs: int = 4, timeout: float = 90.0, limit: int | None = None, max_mutations: int = 3, target: str = "published"
) -> int:
    """Can-fail gate: perturb the published constant an item asserts against and require it to fail.

    An assertion that still passes after its known-answer value is changed is not anchored to
    that value, so the item proves nothing. Cost is one extra script run per item that carries a
    published constant; items without one are reported as skipped.
    """
    import ast
    import os
    import tempfile
    import time
    from concurrent.futures import ThreadPoolExecutor

    from challenges.registry import FAST_FLAG_PREFIXES, TIMING_SENSITIVE_PREFIXES, discover_challenges

    entries = [
        e
        for e in discover_challenges(ROOT / "challenges")
        if e.kind == "attack"
        and e.runner == "python3"
        and (target == "any" or e.evidence in _AUDIT_EVIDENCE_TIERS)
    ]
    if limit:
        entries = entries[:limit]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")

    def _probe(entry):
        path = ROOT / entry.script
        src = path.read_text(encoding="utf-8")
        spans = (
            _any_literal_spans(src, ast.parse(src))
            if target == "any"
            else _published_literal_spans(src, ast.parse(src))
        )
        if not spans:
            if target == "published" and entry.evidence == "published_constant":
                return entry.script, "unbacked_claim", None
            return entry.script, "no_published_constant", None
        last_rc = None
        for span in spans[:max_mutations]:
            tmpdir = Path(tempfile.mkdtemp(prefix="crmut-", dir=ROOT / "challenges"))
            mutated = tmpdir / path.name
            mutated.write_text(_mutate_span(src, span), encoding="utf-8")
            cmd = [sys.executable, str(mutated)]
            if any(path.name.startswith(k) for k in FAST_FLAG_PREFIXES):
                cmd.append("--fast")
            try:
                proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=timeout)
                last_rc = proc.returncode
            except subprocess.TimeoutExpired:
                last_rc = 124
            finally:
                shutil.rmtree(tmpdir, ignore_errors=True)
            if last_rc != 0:
                return entry.script, "can_fail", last_rc
        return entry.script, "still_passes", last_rc

    t0 = time.time()
    serial = [e for e in entries if any(Path(e.script).name.startswith(k) for k in TIMING_SENSITIVE_PREFIXES)]
    parallel = [e for e in entries if e not in serial]
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        results = list(pool.map(_probe, parallel)) + [_probe(e) for e in serial]
    elapsed = time.time() - t0
    survivors = [script for script, verdict, _ in results if verdict == "still_passes"]
    unbacked = [script for script, verdict, _ in results if verdict == "unbacked_claim"]
    skipped = [script for script, verdict, _ in results if verdict == "no_published_constant"]
    checked = len(results) - len(skipped)
    if survivors or unbacked:
        what = "their published constant" if target == "published" else "a constant"
        print(
            f"AUDIT-MUTATION FAIL: {len(survivors)}/{checked} items still pass after {what} is changed "
            f"and {len(unbacked)} claim a published constant they do not assert: {survivors + unbacked}"
        )
        return 1
    print(
        f"AUDIT-MUTATION PASS: {checked}/{checked} items failed as required after their published constant was changed "
        f"(skipped {len(skipped)} with no perturbable constant) in {elapsed:.1f}s"
    )
    return 0


def _audit_depth(exec_attacks: bool = False) -> int:
    """Strict AST depth gate enforcing docstrings, main(), KIND, >=2 non-trivial asserts, and KIND='attack' evidence."""
    import ast
    import os
    from concurrent.futures import ThreadPoolExecutor
    from challenges.registry import FAST_FLAG_PREFIXES, TIMING_SENSITIVE_PREFIXES, discover_challenges

    ch_dir = ROOT / "challenges"
    py_files = sorted(ch_dir.glob("c*.py"))
    missing_doc: list[str] = []
    missing_main: list[str] = []
    missing_kind: list[str] = []
    missing_assert: list[str] = []
    invalid_attack: list[str] = []
    attack_paths: list[Path] = []
    n_prov_ok = 0
    n_two_arms_ok = 0
    n_zero_false_ctrl = 0
    n_evidence = {"external_vector": 0, "published_constant": 0, "self_check": 0}
    vacuous_hits: list[str] = []

    def _is_zero_false_or_not(t: ast.AST) -> bool:
        if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not):
            return True
        if isinstance(t, ast.BoolOp) and isinstance(t.op, ast.And):
            return any(_is_zero_false_or_not(v) for v in t.values)
        if isinstance(t, ast.Compare):
            for op, comp in zip(t.ops, t.comparators):
                if isinstance(op, (ast.Eq, ast.Is)) and isinstance(comp, ast.Constant) and comp.value in (0, False, None):
                    return True
            if (
                isinstance(t.left, ast.Constant)
                and t.left.value in (0, False, None)
                and any(isinstance(op, (ast.Eq, ast.Is)) for op in t.ops)
            ):
                return True
        return False

    def _is_neg_or_bounded_ctrl(t: ast.AST) -> bool:
        if _is_zero_false_or_not(t):
            return True
        if isinstance(t, ast.BoolOp) and isinstance(t.op, ast.And):
            return any(_is_neg_or_bounded_ctrl(v) for v in t.values)
        if isinstance(t, ast.Compare):
            if any(isinstance(op, (ast.NotEq, ast.IsNot, ast.NotIn, ast.Lt, ast.LtE)) for op in t.ops):
                return True
        return False

    def _is_positive_arm(t: ast.AST) -> bool:
        if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not):
            return False
        if isinstance(t, ast.Compare):
            if all(isinstance(op, (ast.NotEq, ast.IsNot, ast.NotIn)) for op in t.ops):
                return False
            if (
                len(t.ops) == 1
                and isinstance(t.ops[0], (ast.Eq, ast.Is))
                and (
                    (isinstance(t.comparators[0], ast.Constant) and t.comparators[0].value in (0, False, None))
                    or (isinstance(t.left, ast.Constant) and t.left.value in (0, False, None))
                )
            ):
                return False
        return True

    for p in py_files:
        src = p.read_text(encoding="utf-8")
        tree = ast.parse(src, filename=str(p))
        if not ast.get_docstring(tree):
            missing_doc.append(p.name)
        funcs = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
        if "main" not in funcs:
            missing_main.append(p.name)

        file_kind = None
        for stmt in tree.body:
            if isinstance(stmt, ast.Assign):
                for tgt in stmt.targets:
                    if isinstance(tgt, ast.Name) and tgt.id == "KIND" and isinstance(stmt.value, ast.Constant):
                        if stmt.value.value in ("attack", "model"):
                            file_kind = stmt.value.value
        if file_kind is None:
            missing_kind.append(p.name)

        non_const_asserts = [
            n for n in ast.walk(tree) if isinstance(n, ast.Assert) and not isinstance(n.test, ast.Constant)
        ]
        if len(non_const_asserts) < 2:
            missing_assert.append(p.name)

        if file_kind == "attack":
            attack_paths.append(p)
            consts: dict[str, int] = {}
            for n in ast.walk(tree):
                if isinstance(n, ast.FunctionDef) and n.args.defaults:
                    n_defs = len(n.args.defaults)
                    for arg, dflt in zip(n.args.args[-n_defs:], n.args.defaults):
                        v = _eval_ast_int(dflt, consts)
                        if v > 0:
                            consts[arg.arg] = v
                elif isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                    v = _eval_ast_int(n.value, consts)
                    if v > 0:
                        consts[n.targets[0].id] = v
                    elif isinstance(n.value, (ast.Tuple, ast.List, ast.Set)):
                        consts[n.targets[0].id] = len(n.value.elts)
                elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.value is not None:
                    v = _eval_ast_int(n.value, consts)
                    if v > 0:
                        consts[n.target.id] = v
                    elif isinstance(n.value, (ast.Tuple, ast.List, ast.Set)):
                        consts[n.target.id] = len(n.value.elts)

            imps: set[str] = set()
            crypto_syms: set[str] = set()
            for n in ast.walk(tree):
                if isinstance(n, ast.Import):
                    for a in n.names:
                        rm = a.name.split(".")[0]
                        imps.add(rm)
                        if rm in _AUDIT_CRYPTO_LIBS:
                            crypto_syms.add(a.asname or rm)
                elif isinstance(n, ast.ImportFrom) and n.module:
                    rm = n.module.split(".")[0]
                    imps.add(rm)
                    if (
                        rm in _AUDIT_CRYPTO_LIBS
                        or (rm == "challenges" and not n.module.endswith("registry"))
                        or (rm.startswith("c") and "_" in rm)
                    ):
                        for a in n.names:
                            if a.name not in ("seeded_rng", "get_seed", "seed_global_rng"):
                                crypto_syms.add(a.asname or a.name)

            has_vec = any(tok in src for tok in ("fixtures", ".json", ".h5")) and any(
                fn in src for fn in ("read_text", "json.load", "json.loads", "h5py.File", "open(")
            )
            has_self_built = "seeded_rng(" in src or "pow(" in src or "math.gcd(" in src
            from challenges.registry import infer_evidence

            evidence_tier, _evidence_ref, _evidence_source = infer_evidence(
                src, p.suffix.lstrip("."), "vector" if has_vec else "self-built"
            )
            n_evidence[evidence_tier] = n_evidence.get(evidence_tier, 0) + 1
            has_evidence = evidence_tier in _AUDIT_EVIDENCE_TIERS
            has_crypto = bool(imps & _AUDIT_CRYPTO_LIBS) or has_vec or has_self_built or has_evidence
            tainted: set[str] = (
                set(crypto_syms)
                | ({"json", "open", "Path"} if has_vec else set())
                | ({"seeded_rng", "pow", "gcd"} if has_self_built else set())
            )
            if ("perf_counter" in src or "perf_counter_ns" in src) and (crypto_syms or "pow(" in src):
                tainted.add("time")

            for _ in range(7):
                for n in ast.walk(tree):
                    if isinstance(n, ast.FunctionDef):
                        used = {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}
                        modpow = any(
                            isinstance(x, ast.Call)
                            and isinstance(x.func, ast.Name)
                            and x.func.id == "pow"
                            and len(x.args) == 3
                            for x in ast.walk(n)
                        )
                        if (used & tainted) or modpow:
                            tainted.add(n.name)
                    elif isinstance(n, ast.Assign):
                        used = {x.id for x in ast.walk(n.value) if isinstance(x, ast.Name)}
                        modpow = any(
                            isinstance(x, ast.Call)
                            and isinstance(x.func, ast.Name)
                            and x.func.id == "pow"
                            and len(x.args) == 3
                            for x in ast.walk(n.value)
                        )
                        if (used & tainted) or modpow:
                            for tgt in n.targets:
                                for nm in ast.walk(tgt):
                                    if isinstance(nm, ast.Name):
                                        tainted.add(nm.id)
                    elif isinstance(n, (ast.AnnAssign, ast.AugAssign)) and n.value is not None:
                        used = {x.id for x in ast.walk(n.value) if isinstance(x, ast.Name)}
                        if used & tainted:
                            for nm in ast.walk(n.target):
                                if isinstance(nm, ast.Name):
                                    tainted.add(nm.id)
                    elif (
                        isinstance(n, ast.Call)
                        and isinstance(n.func, ast.Attribute)
                        and n.func.attr in ("append", "extend", "update")
                        and isinstance(n.func.value, ast.Name)
                    ):
                        arg_used = {x.id for arg in n.args for x in ast.walk(arg) if isinstance(x, ast.Name)}
                        if arg_used & tainted:
                            tainted.add(n.func.value.id)
                    elif isinstance(n, ast.For):
                        if {x.id for x in ast.walk(n.iter) if isinstance(x, ast.Name)} & tainted:
                            for nm in ast.walk(n.target):
                                if isinstance(nm, ast.Name):
                                    tainted.add(nm.id)
                    elif isinstance(n, ast.If):
                        if {x.id for x in ast.walk(n.test) if isinstance(x, ast.Name)} & tainted:
                            for sub in ast.walk(n):
                                if isinstance(sub, (ast.Assign, ast.AugAssign)):
                                    tgts = sub.targets if isinstance(sub, ast.Assign) else [sub.target]
                                    for tgt in tgts:
                                        for nm in ast.walk(tgt):
                                            if isinstance(nm, ast.Name):
                                                tainted.add(nm.id)
                    elif isinstance(n, ast.Try):
                        if {x.id for stmt in n.body for x in ast.walk(stmt) if isinstance(x, ast.Name)} & tainted:
                            for sub in ast.walk(n):
                                if isinstance(sub, (ast.Assign, ast.AugAssign)):
                                    tgts = sub.targets if isinstance(sub, ast.Assign) else [sub.target]
                                    for tgt in tgts:
                                        for nm in ast.walk(tgt):
                                            if isinstance(nm, ast.Name):
                                                tainted.add(nm.id)

            has_provenance = has_self_built or any(
                {x.id for x in ast.walk(a_node.test) if isinstance(x, ast.Name)} & tainted
                for a_node in non_const_asserts
            )
            max_loop = max(
                [_eval_ast_iter_len(n.iter, consts) for n in ast.walk(tree) if isinstance(n, (ast.For, ast.comprehension))]
                + [0]
            )
            # 530: has_zero_false is computed below once pure_const_names is known
            has_pos_arm = any(_is_positive_arm(a_node.test) for a_node in non_const_asserts)
            from collections import Counter
            assign_counts = Counter(
                n.targets[0].id
                for n in ast.walk(tree)
                if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
            )
            mutated_names = {
                n.target.id
                for n in ast.walk(tree)
                if isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name)
            }
            def _is_pure_const_expr(node: ast.AST) -> bool:
                if isinstance(node, ast.Constant):
                    return True
                if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
                    return all(_is_pure_const_expr(e) for e in node.elts)
                if isinstance(node, ast.Dict):
                    return all(_is_pure_const_expr(k) for k in node.keys if k is not None) and all(
                        _is_pure_const_expr(v) for v in node.values
                    )
                if isinstance(node, ast.UnaryOp):
                    return _is_pure_const_expr(node.operand)
                if isinstance(node, ast.BinOp):
                    return _is_pure_const_expr(node.left) and _is_pure_const_expr(node.right)
                if isinstance(node, ast.IfExp):
                    return (
                        _is_pure_const_expr(node.test)
                        and _is_pure_const_expr(node.body)
                        and _is_pure_const_expr(node.orelse)
                    )
                if (
                    isinstance(node, ast.Call)
                    and (
                        (
                            isinstance(node.func, ast.Name)
                            and node.func.id in {"len", "int", "bool", "str", "bytes", "sum", "min", "max", "abs", "round", "sorted", "list", "tuple", "dict", "set"}
                        )
                        or (
                            isinstance(node.func, ast.Attribute)
                            and node.func.attr in {"fromhex", "get", "count"}
                        )
                    )
                    and not node.keywords
                ):
                    return all(_is_pure_const_expr(a) for a in node.args)
                return False

            def _assert_uses_only_const(test_node: ast.AST) -> bool:
                if isinstance(test_node, ast.Compare):
                    return _is_pure_const_expr(test_node.left) and all(
                        _is_pure_const_expr(c) for c in test_node.comparators
                    )
                return False

            pure_const_names = {
                n.targets[0].id
                for n in ast.walk(tree)
                if isinstance(n, ast.Assign)
                and len(n.targets) == 1
                and isinstance(n.targets[0], ast.Name)
                and _is_pure_const_expr(n.value)
                and assign_counts[n.targets[0].id] == 1
            } - tainted - mutated_names
            has_ctrl_zero_arm = any(
                _is_zero_false_or_not(a_node.test)
                and not _assert_uses_only_const(a_node.test)
                and not ({x.id for x in ast.walk(a_node.test) if isinstance(x, ast.Name)} <= pure_const_names)
                and any(
                    any(tok in ident for tok in _AUDIT_CTRL_TOKENS)
                    for ident in (
                        [n.id.lower() for n in ast.walk(a_node.test) if isinstance(n, ast.Name)]
                        + [n.attr.lower() for n in ast.walk(a_node.test) if isinstance(n, ast.Attribute)]
                    )
                )
                for a_node in non_const_asserts
            )
            has_zero_false = any(
                _is_zero_false_or_not(a_node.test)
                and not _assert_uses_only_const(a_node.test)
                and not ({x.id for x in ast.walk(a_node.test) if isinstance(x, ast.Name)} <= pure_const_names)
                for a_node in non_const_asserts
            )
            has_two_arms = has_ctrl_zero_arm and has_pos_arm
            has_vacuous = _vacuous_arms(tree, _AUDIT_CTRL_TOKENS)
            if has_vacuous:
                vacuous_hits.append(f"{p.name}: {has_vacuous[0]}")
            has_self_tautology = any(
                isinstance(a_node.test, ast.Compare)
                and len(a_node.test.comparators) == 1
                and ast.dump(a_node.test.left) == ast.dump(a_node.test.comparators[0])
                for a_node in non_const_asserts
            )
            if has_provenance:
                n_prov_ok += 1
            if has_two_arms:
                n_two_arms_ok += 1
            if has_zero_false and has_pos_arm:
                n_zero_false_ctrl += 1

            if (
                not (has_crypto and has_provenance and max_loop >= 5 and has_two_arms)
                or has_self_tautology
                or has_vacuous
            ):
                invalid_attack.append(
                    f"{p.name}(prov={has_provenance},loop={max_loop},two_arms={has_two_arms},"
                    f"zero_ctrl={has_zero_false},evidence={evidence_tier}"
                    f"{',vacuous=' + has_vacuous[0] if has_vacuous else ''})"
                )

    exec_ok = 0
    exec_ok = 0
    exec_skip = 0
    exec_timing_skipped: list[str] = []
    if exec_attacks and attack_paths:
        env = os.environ.copy()
        env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")

        def _exec_one(ap: Path) -> tuple[str, int]:
            cmd = [sys.executable, str(ap)]
            if any(ap.name.startswith(k) for k in FAST_FLAG_PREFIXES):
                cmd.append("--fast")
            proc = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
            return ap.name, proc.returncode

        # Timing-sensitive scripts are measured by `make test-timing` (non-blocking).
        # Running them here turns a wall-clock noise spike into a correctness failure,
        # so the exec gate covers everything else and reports what it left out.
        parallel_paths = [
            ap for ap in attack_paths if not any(ap.name.startswith(k) for k in TIMING_SENSITIVE_PREFIXES)
        ]
        exec_timing_skipped = sorted(
            ap.name for ap in attack_paths if any(ap.name.startswith(k) for k in TIMING_SENSITIVE_PREFIXES)
        )

        workers = min(8, os.cpu_count() or 4)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(_exec_one, parallel_paths))

        for name, rc in results:
            if rc == 0:
                exec_ok += 1
            elif rc == 77:
                exec_skip += 1
            else:
                invalid_attack.append(f"{name}(exec_rc={rc})")

    try:
        entries = discover_challenges(ch_dir)
    except ValueError as exc:
        print(f"AUDIT-DEPTH FAIL: registry KIND error: {exc}")
        return 1

    if missing_doc or missing_main or missing_kind or missing_assert or invalid_attack:
        print(
            "AUDIT-DEPTH FAIL: "
            f"missing_doc={missing_doc}, missing_main={missing_main}, "
            f"missing_kind={missing_kind}, lt2_asserts={missing_assert}, "
            f"invalid_attack={invalid_attack}"
        )
        return 1

    n_attack = sum(1 for e in entries if e.kind == "attack")
    n_model = sum(1 for e in entries if e.kind == "model")
    n_py_atk = len(attack_paths)
    n_sage_atk = n_attack - n_py_atk
    exec_part = (
        f", exec_ok={exec_ok}/{n_py_atk} (skip={exec_skip}, timing_skipped={len(exec_timing_skipped)})"
        if exec_attacks
        else ""
    )
    if exec_timing_skipped:
        print(
            "AUDIT-DEPTH: exec skipped timing-sensitive scripts (they run in the non-blocking timing step): "
            + ", ".join(exec_timing_skipped)
        )
    print(
        f"AUDIT-DEPTH PASS: {len(py_files)} Python + {n_sage_atk} Sage challenges checked "
        f"(0 missing docstrings, 0 missing main(), 0 missing KIND, "
        f"{len(py_files)}/{len(py_files)} with >= 2 non-constant asserts; "
        f"provenance={n_prov_ok}/{n_py_atk}, two_arms={n_two_arms_ok}/{n_py_atk}, "
        f"zero_false_ctrl={n_zero_false_ctrl}/{n_py_atk}{exec_part}; "
        f"registry: {n_attack} attack, {n_model} model)"
    )
    return 0


def _serve_dashboard(port: int = 8765) -> int:
    """Serve dashboard.html locally on 127.0.0.1 with a live /api/run?script=... runner."""
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from urllib.parse import parse_qs, urlparse
    from challenges.registry import discover_challenges

    allowed = {Path(e.script).name: e for e in discover_challenges(ROOT / "challenges")}
    dash_path = ROOT / "dashboard.html"
    if not dash_path.exists():
        _build_dashboard()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            parsed = urlparse(self.path)
            if parsed.path in ("/", "/dashboard.html"):
                body = dash_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(body)
                return
            if parsed.path == "/api/run":
                qs = parse_qs(parsed.query)
                sc = (qs.get("script") or [""])[0]
                if sc not in allowed:
                    self.send_response(404)
                    self.end_headers()
                    self.wfile.write(b'{"error":"unknown script"}')
                    return
                entry = allowed[sc]
                cmd = [sys.executable if entry.runner == "python3" else entry.runner, str(ROOT / entry.script)]
                r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=60, check=False)
                payload = json.dumps({"script": sc, "returncode": r.returncode, "stdout": r.stdout, "stderr": r.stderr}).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(payload)
                return
            self.send_response(404)
            self.end_headers()

    print(f"Serving Crymeariver Workbench on http://127.0.0.1:{port} (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
    return 0


def _export_inventory() -> int:
    import collections

    from challenges.registry import discover_challenges
    entries = discover_challenges(ROOT / "challenges")
    by_cat: dict[str, int] = {}
    for e in entries:
        by_cat[e.category] = by_cat.get(e.category, 0) + 1
    inv = {
        "project": "crymeariver",
        "version": "12.0.0",
        "total_challenges": len(entries),
        "categories": dict(sorted(by_cat.items())),
        "strength": dict(sorted(collections.Counter(e.strength for e in entries).items())),
        "evidence": dict(sorted(collections.Counter(e.evidence for e in entries).items())),
        "ct_asm_symbols": 28,
        "docs_guides": sorted(p.name for p in (ROOT / "docs").glob("*.md")) if (ROOT / "docs").exists() else [],
        "lean_files": sorted(p.name for p in (ROOT / "pqc_and_formal").glob("*.lean")),
    }
    print(json.dumps(inv, indent=2))
    return 0


def _build_dashboard() -> int:
    import html as _html
    from challenges.registry import discover_challenges

    entries = discover_challenges(ROOT / "challenges")
    results_path = ROOT / "RESULTS.json"
    results_map: dict[str, dict] = {}
    generated_at = "unknown"
    if results_path.exists():
        data = json.loads(results_path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            generated_at = data.get("generated_at", "unknown")
            items = data.get("results", [])
        else:
            from datetime import datetime, timezone
            mtime = results_path.stat().st_mtime
            generated_at = datetime.fromtimestamp(mtime, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            items = data
        for r in items:
            key = Path(r.get("script", "")).name
            results_map[key] = r

    rows = []
    categories: dict[str, int] = {}
    counts = {"OK": 0, "SKIP": 0, "FAIL": 0, "N/A": 0}
    total_time = 0.0
    for e in entries:
        categories[e.category] = categories.get(e.category, 0) + 1
        r = results_map.get(e.script)
        status = r.get("status", "N/A") if r else "N/A"
        elapsed = float(r.get("elapsed_s", 0.0)) if r else 0.0
        counts[status] = counts.get(status, 0) + 1
        total_time += elapsed
        rows.append({
            "id": e.id,
            "category": e.category,
            "script": e.script,
            "status": status,
            "elapsed": round(elapsed, 3),
        })

    rows_json = json.dumps(rows)
    cat_options = "".join(
        f'<option value="{_html.escape(c)}">{_html.escape(c)} ({n})</option>'
        for c, n in sorted(categories.items())
    )
    max_cat = max(categories.values()) if categories else 1
    cat_bars = "".join(
        f'<div class="bar-row"><span class="bar-lbl">{_html.escape(c)}</span>'
        f'<div class="bar-track"><div class="bar-fill" style="width:{(n / max_cat) * 100:.1f}%"></div></div>'
        f'<span class="bar-val">{n}</span></div>'
        for c, n in sorted(categories.items(), key=lambda kv: (-kv[1], kv[0]))
    )
    slowest = sorted(rows, key=lambda r: -r["elapsed"])[:10]
    max_t = max((r["elapsed"] for r in slowest), default=1.0) or 1.0
    slow_bars = "".join(
        f'<div class="bar-row"><span class="bar-lbl">{_html.escape(r["id"])}</span>'
        f'<div class="bar-track"><div class="bar-fill bar-slow" style="width:{(r["elapsed"] / max_t) * 100:.1f}%"></div></div>'
        f'<span class="bar-val">{r["elapsed"]:.1f}s</span></div>'
        for r in slowest
    )
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Crymeariver v12.0.0 — Challenge Dashboard</title>
<style>
  :root {{ --bg:#0d1117; --card:#161b22; --border:#30363d; --text:#e6edf3; --muted:#8b949e; --ok:#3fb950; --skip:#d29922; --fail:#f85149; --accent:#58a6ff; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,sans-serif; background:var(--bg); color:var(--text); padding:24px; }}
  h1 {{ margin:0 0 6px; font-size:1.6rem; }}
  h2 {{ margin:0 0 10px; font-size:0.95rem; color:var(--muted); text-transform:uppercase; letter-spacing:0.04em; }}
  .sub {{ color:var(--muted); margin:0 0 20px; font-size:0.9rem; }}
  .stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:12px; margin-bottom:18px; }}
  .charts {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); gap:14px; margin-bottom:20px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:8px; padding:14px; }}
  .card .k {{ color:var(--muted); font-size:0.78rem; text-transform:uppercase; letter-spacing:0.04em; }}
  .card .v {{ font-size:1.5rem; font-weight:700; margin-top:4px; }}
  .bar-row {{ display:grid; grid-template-columns:120px 1fr 52px; align-items:center; gap:8px; margin:5px 0; font-size:0.82rem; }}
  .bar-lbl {{ color:var(--text); overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }}
  .bar-track {{ background:#0d1117; border-radius:4px; height:10px; overflow:hidden; border:1px solid var(--border); }}
  .bar-fill {{ background:var(--accent); height:100%; border-radius:3px; }}
  .bar-slow {{ background:#d29922; }}
  .bar-val {{ text-align:right; color:var(--muted); font-variant-numeric:tabular-nums; }}
  .ok {{ color:var(--ok); }} .skip {{ color:var(--skip); }} .fail {{ color:var(--fail); }}
  .controls {{ display:flex; flex-wrap:wrap; gap:10px; margin-bottom:16px; }}
  input, select {{ background:var(--card); color:var(--text); border:1px solid var(--border); border-radius:6px; padding:8px 12px; font-size:0.9rem; }}
  input {{ flex:1; min-width:220px; }}
  table {{ width:100%; border-collapse:collapse; background:var(--card); border:1px solid var(--border); border-radius:8px; overflow:hidden; font-size:0.88rem; }}
  th, td {{ text-align:left; padding:9px 12px; border-bottom:1px solid var(--border); }}
  th {{ background:#1c2128; color:var(--muted); font-weight:600; cursor:pointer; user-select:none; }}
  tr:hover td {{ background:#1f242d; }}
  .badge {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:0.75rem; font-weight:600; }}
  .b-OK {{ background:rgba(63,185,80,0.15); color:var(--ok); }}
  .b-SKIP {{ background:rgba(210,153,34,0.15); color:var(--skip); }}
  .b-FAIL {{ background:rgba(248,81,73,0.15); color:var(--fail); }}
  .b-NA {{ background:rgba(139,148,158,0.15); color:var(--muted); }}
  a {{ color:var(--accent); text-decoration:none; }} a:hover {{ text-decoration:underline; }}
</style>
</head>
<body>
  <h1>Crymeariver Cryptographic Workbench</h1>
  <p class="sub">Interactive challenge explorer &bull; {len(entries)} registered challenges &bull; Last run: {_html.escape(str(generated_at))}</p>
  <div class="stats">
    <div class="card"><div class="k">Total</div><div class="v">{len(entries)}</div></div>
    <div class="card"><div class="k">Passed (OK)</div><div class="v ok">{counts.get('OK', 0)}</div></div>
    <div class="card"><div class="k">Skipped</div><div class="v skip">{counts.get('SKIP', 0)}</div></div>
    <div class="card"><div class="k">Failed</div><div class="v fail">{counts.get('FAIL', 0)}</div></div>
    <div class="card"><div class="k">Categories</div><div class="v">{len(categories)}</div></div>
    <div class="card"><div class="k">Sum Runtime</div><div class="v">{total_time:.1f}s</div></div>
  </div>
  <div class="charts">
    <div class="card"><h2>Challenges by Category</h2>{cat_bars}</div>
    <div class="card"><h2>Top 10 Slowest Challenges</h2>{slow_bars}</div>
  </div>
  <div class="controls">
    <input id="q" type="search" placeholder="Search by ID (e.g. C590), script name, or category...">
    <select id="cat"><option value="">All Categories ({len(categories)})</option>{cat_options}</select>
    <select id="st"><option value="">All Statuses</option><option value="OK">OK</option><option value="SKIP">SKIP</option><option value="FAIL">FAIL</option></select>
  </div>
  <table>
    <thead><tr><th data-k="id">ID</th><th data-k="category">Category</th><th data-k="script">Script</th><th data-k="status">Status</th><th data-k="elapsed">Time (s)</th></tr></thead>
    <tbody id="tb"></tbody>
  </table>
<script>
const DATA = {rows_json};
let sortKey = null, sortAsc = true;
const q = document.getElementById('q'), cat = document.getElementById('cat'), st = document.getElementById('st'), tb = document.getElementById('tb');
const params = new URLSearchParams(location.search);
if (params.get('q')) q.value = params.get('q');
if (params.get('cat')) cat.value = params.get('cat');
if (params.get('st')) st.value = params.get('st');
function syncUrl() {{
  const p = new URLSearchParams();
  if (q.value.trim()) p.set('q', q.value.trim());
  if (cat.value) p.set('cat', cat.value);
  if (st.value) p.set('st', st.value);
  const qs = p.toString();
  history.replaceState(null, '', qs ? '?' + qs : location.pathname);
}}
function render() {{
  syncUrl();
  const term = q.value.trim().toLowerCase(), c = cat.value, s = st.value;
  let list = DATA.filter(r => (!c || r.category === c) && (!s || r.status === s) && (!term || r.id.toLowerCase().includes(term) || r.script.toLowerCase().includes(term) || r.category.toLowerCase().includes(term)));
  if (sortKey) list.sort((a,b) => (a[sortKey] > b[sortKey] ? 1 : -1) * (sortAsc ? 1 : -1));
  tb.innerHTML = list.map(r => `<tr><td><strong>${{r.id}}</strong></td><td>${{r.category}}</td><td><a href="challenges/${{r.script}}">${{r.script}}</a></td><td><span class="badge b-${{r.status.replace('/','')}}">${{r.status}}</span></td><td>${{r.elapsed.toFixed(3)}}</td></tr>`).join('');
}}
document.querySelectorAll('th').forEach(th => th.addEventListener('click', () => {{
  const k = th.dataset.k;
  sortAsc = sortKey === k ? !sortAsc : true;
  sortKey = k;
  render();
}}));
[q, cat, st].forEach(el => el.addEventListener('input', render));
render();
</script>
</body>
</html>
"""
    out = ROOT / "dashboard.html"
    out.write_text(doc, encoding="utf-8")
    print(f"[OK] wrote {out.name} ({len(entries)} challenges, {len(categories)} categories)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="crymeariver",
        description="Crymeariver cryptographic attack, mitigation, and constant-time verification suite.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="Run challenges via challenges/run_all.py")
    p_run.add_argument("run_args", nargs=argparse.REMAINDER, help="Arguments forwarded to challenges/run_all.py")

    p_list = sub.add_parser("list", help="List discovered challenges by category")
    p_list.add_argument("--category", default=None, help="Filter by category")
    p_list.add_argument("--kind", choices=["attack", "model"], default=None, help="Filter by challenge kind")

    p_prof = sub.add_parser("profile", help="Show slowest challenges from RESULTS.json")
    p_prof.add_argument("--top", type=int, default=15, help="Number of slowest challenges to display")
    p_prof.add_argument("--max-s", type=float, default=None, help="Fail if slowest challenge exceeds this many seconds")

    p_diff = sub.add_parser("diff-results", help="Compare two RESULTS.json files for status and timing regressions")
    p_diff.add_argument("base", help="Baseline RESULTS.json path")
    p_diff.add_argument("head", help="Candidate RESULTS.json path")
    p_diff.add_argument("--slowdown", type=float, default=2.0, help="Slowdown factor threshold (default: 2.0)")

    sub.add_parser("sync-docs", help="Print registry category summary for README/docs")
    sub.add_parser("audit-repo", help="Scan tracked files for accidental secrets/private keys")
    sub.add_parser("check-docs", help="Verify all registry challenge IDs appear in CHALLENGE_WEAKNESSES.md")
    sub.add_parser("verify-ct-asm", help="Verify scalar c_ct_* symbols in libcrypto_kernels.so are branchless (0 jcc)")
    sub.add_parser("doctor", help="Check Python, C++, SageMath, and CUDA toolchain availability")
    sub.add_parser("bench-kernels", help="Build and run C++20 constant-time + dudect kernels")
    sub.add_parser("build-dashboard", help="Generate interactive static HTML dashboard.html from registry + RESULTS.json")
    p_serve = sub.add_parser("serve", help="Serve interactive dashboard.html locally on 127.0.0.1 with /api/run")
    p_serve.add_argument("--port", type=int, default=8765, help="Local HTTP port (default: 8765)")
    p_audit_depth = sub.add_parser("audit-depth", help="AST-check all Python challenges for docstrings, main(), and assertions")
    p_audit_depth.add_argument("--exec", action="store_true", help="Execute every KIND=attack script.")
    p_audit_mut = sub.add_parser(
        "audit-mutation",
        help="Can-fail gate: change each published known-answer constant and require the item to fail",
    )
    p_audit_mut.add_argument("--jobs", type=int, default=4, help="Parallel script runs (default 4)")
    p_audit_mut.add_argument("--timeout", type=float, default=90.0, help="Per-run timeout in seconds (default 90)")
    p_audit_mut.add_argument("--limit", type=int, default=None, help="Only probe the first N items (sampling)")
    p_audit_mut.add_argument(
        "--max-mutations", type=int, default=3, help="Published constants to perturb per item (default 3)"
    )
    p_audit_mut.add_argument(
        "--target",
        choices=("published", "any"),
        default="published",
        help="Which constants to perturb: the published known-answer value (default) or any numeric literal",
    )
    sub.add_parser("export-inventory", help="Emit machine-readable JSON inventory of challenges, categories, CT kernels & docs")
    sub.add_parser("verify-all", help="Run all quality gates (check-docs, audit-repo, audit-depth, verify-ct-asm, lean, tests, bench-ct)")

    args = parser.parse_args(argv)

    if args.command == "run":
        from challenges.run_all import main as run_all_main
        return run_all_main(args.run_args)

    if args.command == "list":
        from challenges.registry import discover_challenges
        entries = discover_challenges(ROOT / "challenges")
        valid_cats = sorted({e.category for e in entries})
        if args.category:
            if args.category not in valid_cats:
                print(f"Unknown category '{args.category}'. Valid categories: {', '.join(valid_cats)}", file=sys.stderr)
                return 2
            entries = [e for e in entries if e.category == args.category]
        if args.kind:
            entries = [e for e in entries if e.kind == args.kind]
        for e in entries:
            print(f"{e.id:6s} [{e.category:14s}] [{e.kind:6s}] {e.script}")
        print(f"\nTotal: {len(entries)} challenges")
        return 0

    if args.command == "profile":
        return _profile(top=args.top, max_s=args.max_s)

    if args.command == "diff-results":
        return _diff_results(args.base, args.head, slowdown=args.slowdown)

    if args.command == "sync-docs":
        return _sync_docs()

    if args.command == "audit-repo":
        return _audit_repo()

    if args.command == "check-docs":
        return _check_docs()

    if args.command == "verify-ct-asm":
        return _verify_ct_asm()

    if args.command == "doctor":
        print("=== Crymeariver Doctor ===")
        print(f"Python : {sys.version.split()[0]}")
        for tool in ("g++", "sage", "nvcc", "objdump", "ruff", "mypy", "pytest"):
            path = shutil.which(tool)
            print(f"{tool:7s}: {path or 'not installed'}")
        so = ROOT / "libcrypto_kernels.so"
        cpp = ROOT / "crypto_kernels.cpp"
        if not so.exists():
            print("kernels: libcrypto_kernels.so missing (run `make all`)")
        elif cpp.exists() and so.stat().st_mtime < cpp.stat().st_mtime:
            print("kernels: libcrypto_kernels.so STALE (older than crypto_kernels.cpp; run `make all`)")
        else:
            print("kernels: libcrypto_kernels.so up-to-date")
        return 0

    if args.command == "bench-kernels":
        subprocess.run(["make", "all"], cwd=ROOT, check=True)
        subprocess.run(["./crypto_kernels"], cwd=ROOT, check=True)
        subprocess.run([sys.executable, "kernels_ctypes.py"], cwd=ROOT, check=True)
        return 0

    if args.command == "build-dashboard":
        return _build_dashboard()

    if args.command == "serve":
        return _serve_dashboard(port=args.port)

    if args.command == "audit-depth":
        return _audit_depth(exec_attacks=bool(args.exec))

    if args.command == "audit-mutation":
        return _audit_mutation(
            jobs=args.jobs,
            timeout=args.timeout,
            limit=args.limit,
            max_mutations=args.max_mutations,
            target=args.target,
        )

    if args.command == "export-inventory":
        return _export_inventory()

    if args.command == "verify-all":
        for fn in (_check_docs, _audit_repo, _audit_depth, _verify_ct_asm):
            rc = fn()
            if rc != 0:
                return rc
        lean_bin = shutil.which("lean")
        if lean_bin:
            subprocess.run([lean_bin, str(ROOT / "pqc_and_formal" / "ConstantTimePrimitives.lean")], cwd=ROOT, check=True)
            print("LEAN GATE PASS: pqc_and_formal/ConstantTimePrimitives.lean")
        subprocess.run([sys.executable, str(ROOT / "tests" / "test_kernels.py")], cwd=ROOT, check=True)
        subprocess.run([sys.executable, str(ROOT / "tests" / "test_cli.py")], cwd=ROOT, check=True)
        subprocess.run([sys.executable, str(ROOT / "scripts" / "bench_ct_kernels.py")], cwd=ROOT, check=True)
        print("VERIFY-ALL PASS")
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
