#!/usr/bin/env python3
"""C669 [MODEL]: MLS Commit-Race & Epoch-Forking Guard."""

KIND = "model"


def apply_commit(current_epoch: int, commit_epoch: int, seen_epochs: set[int]) -> int | None:
    if commit_epoch != current_epoch + 1 or commit_epoch in seen_epochs:
        return None
    seen_epochs.add(commit_epoch)
    return commit_epoch


def main():
    seen: set[int] = set()
    assert apply_commit(0, 1, seen) == 1
    assert apply_commit(0, 1, seen) is None  # Forking commit rejected
    assert apply_commit(1, 3, seen) is None  # Skipped epoch rejected
    print("C669 MLS Epoch Fork: monotonic epoch & duplicate commit rejected PASS")


if __name__ == "__main__":
    main()
