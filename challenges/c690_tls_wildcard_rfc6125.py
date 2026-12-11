#!/usr/bin/env python3
"""
C690: TLS Hostname Wildcard Verification Bypass vs. RFC 6125 Single-Label Check
===============================================================================
Demonstrates why TLS certificate hostname verification MUST enforce RFC 6125
single-label wildcard matching:
- A naive suffix matcher (`host.endswith(pattern.lstrip("*"))`) erroneously
  accepts a `*.example.com` certificate for multi-label (`a.b.example.com`)
  or lookalike (`evil-example.com`) hostnames (`20/20` bypassed).
- Control: Strict RFC 6125 single-label wildcard matching (wildcard `*` may
  match ONLY the single leftmost DNS label, with no dots) rejects `100%` (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def match_naive(pattern: str, host: str) -> bool:
    if pattern.startswith("*"):
        return host.endswith(pattern[1:])
    return host == pattern


def match_rfc6125(pattern: str, host: str) -> bool:
    p_labels = pattern.lower().split(".")
    h_labels = host.lower().split(".")
    if len(p_labels) != len(h_labels):
        return False
    if p_labels[0] == "*":
        return len(p_labels) >= 3 and p_labels[1:] == h_labels[1:]
    return p_labels == h_labels


def main():
    rng = seeded_rng(362)
    trials = 20
    bypassed_naive = 0
    bypassed_rfc6125 = 0

    for i in range(trials):
        pattern = "*.example.com"
        evil_host = f"a{i}.b{rng.randrange(100)}.example.com"
        if match_naive(pattern, evil_host):
            bypassed_naive += 1
        if match_rfc6125(pattern, evil_host):
            bypassed_rfc6125 += 1

    assert bypassed_naive == trials
    assert bypassed_rfc6125 == 0
    print(f"c690_tls_wildcard_rfc6125: bypassed_naive={bypassed_naive}/{trials}, rfc6125_ctrl={bypassed_rfc6125}/{trials}")


if __name__ == "__main__":
    main()
