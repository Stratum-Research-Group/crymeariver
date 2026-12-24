#!/usr/bin/env python3
"""
C1331 [MODEL]: Confidential GPU (CC-On PCIe) Bounce-Buffer DMA Anti-Replay Guard.
Verifies monotonic AES-GCM-256 DMA transfer sequence numbers and AAD channel
binding using cryptography AESGCM.

Primitive : confidential gpu pcie dma guard
Technique : C1331 [MODEL]: Confidential GPU (CC-On PCIe) Bounce-Buffer DMA Anti-Replay Guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c1331_confidential_gpu_pcie_dma_guard.py
Control   : see negative-control assertion in main()
"""

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KIND = "model"
SCALE = "library"


class ConfidentialDMAChannel:
    def __init__(self, key: bytes) -> None:
        self.aead = AESGCM(key)
        self.tx_seq = 0
        self.rx_seq = 0

    def send(self, payload: bytes, channel_id: bytes) -> tuple[int, bytes]:
        seq = self.tx_seq
        nonce = seq.to_bytes(12, "big")
        ct = self.aead.encrypt(nonce, payload, channel_id + seq.to_bytes(8, "big"))
        self.tx_seq += 1
        return seq, ct

    def recv(self, seq: int, ct: bytes, channel_id: bytes) -> bytes:
        if seq != self.rx_seq:
            raise ValueError("DMA sequence replay or out-of-order bounce buffer")
        nonce = seq.to_bytes(12, "big")
        pt = self.aead.decrypt(nonce, ct, channel_id + seq.to_bytes(8, "big"))
        self.rx_seq += 1
        return pt


def main() -> None:
    ch = ConfidentialDMAChannel(b"\x33" * 32)
    seq0, ct0 = ch.send(b"tensor-grad-batch-0", b"gpu-dma-0")
    assert ch.recv(seq0, ct0, b"gpu-dma-0") == b"tensor-grad-batch-0"

    replayed = False
    try:
        ch.recv(seq0, ct0, b"gpu-dma-0")
    except ValueError:
        replayed = True
    assert replayed, "Replayed DMA bounce-buffer packet must be rejected"
    print("C1331 Confidential GPU PCIe DMA Anti-Replay (AES-256-GCM): PASS")


if __name__ == "__main__":
    main()
