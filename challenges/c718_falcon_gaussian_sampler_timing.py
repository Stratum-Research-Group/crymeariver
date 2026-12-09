#!/usr/bin/env python3
"""C718: Falcon Discrete Gaussian Sampler Constant-Time Guard."""


def sample_ct_cdt(u: int, cdt: list[int]) -> int:
    """Constant-time CDT scan: visits all table entries without early exit."""
    res = 0
    for idx, thresh in enumerate(cdt):
        res += 1 if u >= thresh else 0
    return res


def sample_vulnerable_early_exit(u: int, cdt: list[int]) -> int:
    for idx, thresh in enumerate(cdt):
        if u < thresh:
            return idx
    return len(cdt)


def main():
    cdt = [100, 250, 400, 500]
    assert sample_vulnerable_early_exit(50, cdt) == sample_ct_cdt(50, cdt) == 0
    assert sample_ct_cdt(260, cdt) == 2
    assert sample_ct_cdt(999, cdt) == 4
    assert sample_ct_cdt(50, cdt) != sample_ct_cdt(999, cdt)
    print("C718 Falcon Gaussian Sampler: full-table CT CDT scan PASS")


if __name__ == "__main__":
    main()
