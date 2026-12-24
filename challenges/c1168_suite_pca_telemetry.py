#!/usr/bin/env python3
"""
C1168: Suite-Wide PCA Telemetry over RESULTS.json (C1-C130).
Extracts standardized numeric features (log10 runtime, pass/info tag, control
presence, recovery ratio, output length) across all challenge rows in RESULTS.json,
computes SVD/PCA explained variance ratios, and contrasts against a column-shuffled
negative control.

Primitive : suite pca telemetry
Technique : C1168: Suite-Wide PCA Telemetry over RESULTS.json (C1-C130).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1168_suite_pca_telemetry.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import json
import math
import re
import time
from pathlib import Path
import numpy as np

_ROOT = Path(__file__).resolve().parent.parent


def extract_features(rows: list[dict]) -> np.ndarray:
    feats = []
    for row in rows:
        out = row["output"]
        m_ms = re.search(r"\(([0-9.]+) ms\)", out)
        ms = float(m_ms.group(1)) if m_ms else 1.0
        is_ok = 1.0 if out.startswith(("[OK]", "[PASS]")) else 0.0
        has_ctrl = 1.0 if "ctrl" in out.lower() else 0.0
        m_frac = re.search(r"(\d+)/(\d+)", out)
        ratio = (int(m_frac.group(1)) / max(int(m_frac.group(2)), 1)) if m_frac else 1.0
        feats.append([math.log10(max(ms, 0.05)), is_ok, has_ctrl, ratio, len(out) / 100.0, len(out.split()) / 10.0])
    X = np.array(feats, dtype=np.float64)
    std = np.std(X, axis=0)
    std[std == 0] = 1.0
    return (X - np.mean(X, axis=0)) / std


def pca_evr(X: np.ndarray) -> np.ndarray:
    _, s, _ = np.linalg.svd(X, full_matrices=False)
    var = (s ** 2) / max(X.shape[0] - 1, 1)
    return var / np.sum(var)


def main():
    res_path = _ROOT / "RESULTS.json"
    if not res_path.exists():
        print("C1168 Suite-Wide PCA Telemetry: skipped (RESULTS.json not found)")
        return {"skipped": True}
    t0 = time.perf_counter()
    rows = json.loads(res_path.read_text())
    X = extract_features(rows)
    evr = pca_evr(X)

    # Negative control: independently shuffle each feature column over 20 trials
    rng = np.random.default_rng(2026)
    ctrl_pc1s = []
    for _ in range(20):
        X_shuf = X.copy()
        for c in range(X_shuf.shape[1]):
            rng.shuffle(X_shuf[:, c])
        ctrl_pc1s.append(float(pca_evr(X_shuf)[0]))
    ctrl_mean = float(np.mean(ctrl_pc1s))
    ctrl_std = float(np.std(ctrl_pc1s))

    assert len(rows) >= 50
    assert evr[0] > ctrl_mean + 2.0 * ctrl_std, (
        f"Real PC1 ({evr[0]:.3f}) should exceed shuffled PC1 ({ctrl_mean:.3f} + 2*{ctrl_std:.3f})"
    )
    ms = (time.perf_counter() - t0) * 1000
    print(
        f"C1168 Suite-Wide PCA ({len(rows)} rows): PC1={evr[0]:.3f}, PC1+PC2={evr[0]+evr[1]:.3f}, "
        f"shuf_ctrl_PC1={ctrl_mean:.3f}+/-{ctrl_std:.3f} PASS ({ms:.1f} ms)"
    )


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
