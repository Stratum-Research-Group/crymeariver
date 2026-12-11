#!/usr/bin/env python3
"""
C697: SPAKE2 PAKE Missing Identity Transcript Binding (UKS / Reflection)
========================================================================
Vulnerable behavior:
  In SPAKE2 (RFC 9382), the shared session key `Ke` is derived from a
  canonical transcript `TT = len(A)||A||len(B)||B||X||Y||K||w`. If an
  implementation omits the peer identities `(idA, idB)` from `TT`, an
  active MitM can reflect Alice's own message back to her (or splice two
  sessions with swapped identities), causing an Unknown-Key-Share (UKS) /
  reflection mismatch where Alice completes a handshake believing she
  authenticated Bob when talking to a reflected/misbound peer.

Fix:
  Bind canonical length-prefixed peer identities `(idA, idB)` into the
  SPAKE2 transcript `TT` so any identity swap or reflection produces a
  completely different session key and fails key confirmation.
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def encode_lp(b: bytes) -> bytes:
    return len(b).to_bytes(4, "big") + b


def spake2_kdf_vulnerable(X: bytes, Y: bytes, K: bytes, w: bytes) -> bytes:
    # Bug: omits idA and idB!
    return hashlib.sha256(b"SPAKE2|" + X + Y + K + w).digest()


def spake2_kdf_fixed(id_a: bytes, id_b: bytes, X: bytes, Y: bytes, K: bytes, w: bytes) -> bytes:
    tt = encode_lp(id_a) + encode_lp(id_b) + encode_lp(X) + encode_lp(Y) + encode_lp(K) + encode_lp(w)
    return hashlib.sha256(b"SPAKE2-RFC9382|" + tt).digest()


def main():
    rng = seeded_rng(433)
    X = rng.randbytes(32)
    Y = rng.randbytes(32)
    K = rng.randbytes(32)
    w = rng.randbytes(32)

    # Vulnerable: Alice thinks she talks to Bob, Eve claims identity "eve",
    # yet both derive the EXACT same session key!
    k_alice_vuln = spake2_kdf_vulnerable(X, Y, K, w)
    k_eve_vuln = spake2_kdf_vulnerable(X, Y, K, w)
    assert k_alice_vuln == k_eve_vuln

    # Fixed: RFC 9382 identity-bound transcript separates (alice, bob) from (alice, eve)
    k_alice_fix = spake2_kdf_fixed(b"alice", b"bob", X, Y, K, w)
    k_eve_fix = spake2_kdf_fixed(b"alice", b"eve", X, Y, K, w)
    assert k_alice_fix != k_eve_fix

    print("c982_spake2_missing_identity_transcript_ukc: omitted peer identities allowed UKS key match, RFC 9382 identity-bound transcript fix isolates PASS")
    return {"uks_vuln": True, "rfc9382_isolated": True}


if __name__ == "__main__":
    main()
