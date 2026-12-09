#!/usr/bin/env python3
"""
C626: MLS (RFC 9420) TreeKEM Epoch-Forking via Missing GroupContext Binding
===========================================================================
In Messaging Layer Security (MLS), each epoch's key schedule must bind the full
`GroupContext` (group_id, epoch, tree_hash, confirmed_transcript_hash). If a
client derives the epoch secret solely from `commit_secret` without binding
`tree_hash`, a malicious Delivery Service can fork the group by delivering
different ratchet trees (e.g., silently adding a hidden eavesdropper leaf) while
both honest members derive the same epoch key!
Fix: derive epoch keys via HKDF(init_secret, commit_secret, GroupContext).
"""

KIND = "model"
import hashlib


def derive_epoch_vuln(init_secret: bytes, commit_secret: bytes) -> bytes:
    return hashlib.sha256(init_secret + commit_secret).digest()


def derive_epoch_rfc9420(init_secret: bytes, commit_secret: bytes, group_id: bytes, epoch: int, tree_hash: bytes) -> bytes:
    ctx = group_id + epoch.to_bytes(8, "big") + tree_hash
    return hashlib.sha256(init_secret + commit_secret + ctx).digest()


def main():
    init_secret = b"mls-init-epoch-4"
    commit_secret = b"mls-commit-secret-5"
    group_id = b"eng-chat-01"

    tree_honest = hashlib.sha256(b"leaves=[alice,bob]").digest()
    tree_forked = hashlib.sha256(b"leaves=[alice,bob,eve_hidden]").digest()

    # Vulnerable: Alice (honest tree) and Bob (forked tree with Eve) derive identical epoch key!
    k_alice_v = derive_epoch_vuln(init_secret, commit_secret)
    k_bob_v = derive_epoch_vuln(init_secret, commit_secret)
    assert k_alice_v == k_bob_v

    # Fixed RFC 9420: GroupContext binds tree_hash -> forked members derive incompatible keys
    k_alice_f = derive_epoch_rfc9420(init_secret, commit_secret, group_id, 5, tree_honest)
    k_bob_f = derive_epoch_rfc9420(init_secret, commit_secret, group_id, 5, tree_forked)
    assert k_alice_f != k_bob_f

    print(
        "c626_e2ee_mls_treekem_blank_node_epoch_fork: forked ratchet tree produced identical epoch key "
        "without GroupContext; RFC 9420 tree_hash binding diverges keys PASS"
    )
    return {"challenge": "C626", "status": "PASS"}


if __name__ == "__main__":
    main()
