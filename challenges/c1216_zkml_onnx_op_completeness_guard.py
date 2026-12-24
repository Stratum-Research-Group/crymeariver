#!/usr/bin/env python3
"""
C1216 [MODEL]: zkML ONNX Operator-Constraint Completeness Guard.
Verifies that every ONNX graph operator is mapped to a constrained ZK gadget
before proof generation.

Primitive : zkml onnx op completeness guard
Technique : C1216 [MODEL]: zkML ONNX Operator-Constraint Completeness Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1216_zkml_onnx_op_completeness_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SUPPORTED_ZK_OPS = {"MatMul", "Add", "Relu", "Conv"}


def verify_onnx_zk_coverage(graph_ops: list[str]) -> bool:
    return bool(graph_ops) and all(op in SUPPORTED_ZK_OPS for op in graph_ops)


def main() -> None:
    assert verify_onnx_zk_coverage(["Conv", "Relu", "MatMul", "Add"])
    assert not verify_onnx_zk_coverage(["Conv", "UnconstrainedCustomOp"])
    print("C1216 zkML ONNX Operator Completeness Guard: verified PASS")


if __name__ == "__main__":
    main()
