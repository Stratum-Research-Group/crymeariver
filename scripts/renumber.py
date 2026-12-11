#!/usr/bin/env python3
"""renumber.py -- one-shot family-block renumber for the crymeariver suite.

Puts every challenge into one contiguous family block, so a family is a range
instead of a scatter. This is pass 1: it renumbers the existing items and reserves
nothing, so new items are appended per block afterwards (see NEW_SLOTS).

Modes (run from the repo root):
  python3 scripts/renumber.py plan      print the block table, write the two CSVs
  python3 scripts/renumber.py verify    check the map is a bijection over 1..1060
  python3 scripts/renumber.py apply     rename files, rewrite IDs and counts
  python3 scripts/renumber.py revert    undo apply from renumber-map.csv
  python3 scripts/renumber.py explain C631    which block does this old ID hit

The classification is mechanism based: the block follows what the item breaks,
not the surface it appears on. Rules are ordered, first match wins, then the
override table decides. Edit OVERRIDES, re-run plan, and the map follows.
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from challenges.registry import discover_challenges  # noqa: E402

# --------------------------------------------------------------------------
# 1. The blocks, in final order. Order is dependency order inside book order:
#    classical -> symmetric -> hash -> public key -> post quantum -> ZK -> MPC
#    -> protocols -> implementation -> chains -> suite meta -> retained.
# --------------------------------------------------------------------------
BLOCKS = [
    ("CLS",  "V2", "classic ciphers: hand and mechanical systems"),
    ("BLK",  "V2", "block ciphers, modes, tweakable and FPE"),
    ("STR",  "V2", "stream ciphers, ARX and PRNG state recovery"),
    ("HSH",  "V2", "hash functions"),
    ("MAC",  "V2", "MACs, KDFs, PRFs, commitments, token signature confusion"),
    ("AEAD", "V2", "authenticated encryption, sponge and nonce misuse"),
    ("RSA",  "V3", "RSA and integer factorisation"),
    ("COP",  "V3", "Coppersmith, lattices on RSA, knapsacks, the HNP"),
    ("ECC",  "V3", "elliptic curves, ECDLP, ECDSA, EdDSA, DH"),
    ("PAIR", "V3", "pairings, isogenies, finite-field DLP, other groups"),
    ("LAT",  "V4", "lattices, LWE, RLWE, NTRU, KEMs, PQC signatures, FHE"),
    ("CODE", "V4", "code based and multivariate primitives"),
    ("HBS",  "V4", "hash based and stateful signatures"),
    ("ZK",   "V4", "zero knowledge and verifiable computation"),
    ("MPC",  "V4", "MPC, threshold signing, secret sharing, VDF, accumulators"),
    ("PROT", "V4", "protocol cryptanalysis: TLS, SSH, QUIC, Noise, HPKE, E2EE, PAKE"),
    ("SC",   "IMP", "side channel and constant-time failure"),
    ("HW",   "IMP", "faults, glitching, probing, hardware key extraction"),
    ("CHN",  "CHN", "multi-stage exploit chains"),
    ("META", "META", "suite meta: milestone gates, integrity, benchmarks"),
    ("RET",  "RET", "retained, out of book scope: web, platform, identity, supply chain, TEE policy, microarchitecture, AI privacy"),
]
ORDER = [b for b, _, _ in BLOCKS]
LABEL = {b: t for b, _, t in BLOCKS}
VOL = {b: v for b, v, _ in BLOCKS}

# Slots reserved at the end of each block for the expansion items.
# Counts come from the expansion spec; a block with 0 gets no reserved range.
NEW_SLOTS = {b: 0 for b, _, _ in BLOCKS}  # pass 1 reserves nothing

A = r"(?<![a-z])"  # left anchor so 'ble_' does not match inside 'double_'
STRONG = [
    ("META", r"milestone"),
    ("CHN",  r"^chain_"),
    ("SC",   r"_ct_|^ct_|kocher|timing|ascad|hertzbleed|evict_reload|t_table|lucky13|marvin|minerva|ladderleak|slash|compiler_cmov|blinding|dudect|pca_telemetry"),
    ("HW",   r"dfa|glitch|probing|second_order_cpa|smartcard|^hw_|_hw_|masked|fault|laser|voltage|clock_glitch|dual_rail|tamper|dpa_|emfi"),
    ("CLS",  r"caesar|vigenere|playfair|rail_fence|affine_cipher|polybius|scytale|bacon|atbash|rot13|hill_cipher|columnar|substitution_cipher|enigma|beaufort|porta_|gronsfeld|adfgvx|bifid|nihilist|vic_|running_key|book_cipher|otp_crib|crib_drag|double_transposition|bigram"),
    ("ECC",  r"ecdsa|ecdh|ecdlp|ed25519|ed448|x25519|x448|secp|p256|p384|p521|curve25519|curve448|schnorr|pohlig|glv|endomorphism|cofactor|small_order|low_order|invalid_curve|twist|batch_verify|rfc6979|psychic|offcurve|dh_"),
    ("STR",  r"rc4|chacha|salsa|xorshift|trivium|grain|lfsr|berlekamp|zuc|keystream|mt19937|pcg_|xoshiro|csprng|drbg|dual_ec|lcg|truncated_lcg"),
    ("HSH",  r"sha1|sha256|sha512|sha3|shake|md5|ripemd|blake|groestl|whirlpool|merkle_damgard|herding|nostradamus|joux|multicollision|second_preimage|preimage|collision|length_extension|birthday|crc32|crc16"),
    ("MAC",  r"hmac|kmac|cbcmac|cbc_mac|cmac|gmac|siphash|hkdf|pbkdf2|scrypt|argon2|bcrypt|kdf|commitment|pedersen|oprf|ecvrf|_vrf|lamport|wots|jwt|jwk|cose|cbor|jwe"),
    ("AEAD", r"gcm|ccm|ocb|siv|poly1305|aead|ascon|sponge|keccak|xts|cbcr|invisible_salamander|partitioning_oracle|tag_truncation|nonce_reuse|nonce_misuse|nonce_clash|counter_wrap|salamander|r_clamp|poly_key"),
    ("BLK",  r"aes|3des|_des_|feistel|speck|simon_|xtea|blowfish|present_|gift|kasumi|sm4|camellia|misty|rc5|rc6|twofish|serpent|square_|impossible_differential|biclique|integral|boomerang|yoyo|exchange_attack|subspace_trail|slide_attack|related_key|differential|linear_crypt|ecb|cbc|cfb|ofb|key_schedule|mixcolumns|penguin|cut_and_paste|matyas|davies_meyer|ff1|ff3|format_preserving"),
    ("PAIR", r"pairing|bls12|bn254|bls_|isogeny|sidh|sqisign|csidh|mov_|supersingular|weil_|frey|ghs_|hyperelliptic|jacobian|torsion|embedding_degree|kzg|toxic_waste|trusted_setup|verkle"),
    ("COP",  r"coppersmith|hastad|franklin|boneh_durfee|boneh_glenn|herrmann|howgrave|nitaj|implicit_factor|approximate_common|common_divisor|bkz|lll_|_lll|cvp|babai|usvp|knapsack|merkle_hellman|subset_sum|hnp|hidden_number|lagarias|resultant|groebner"),
    ("RSA",  r"rsa|rabin|williams|fermat_|wiener|pollard|ecm|lenstra|dixon|quadratic_sieve|squfof|cfrac|factoring|factor_|batch_gcd|common_modulus|crt_fault|bellcore|roca|manger|bleichenbacher|pkcs1|oaep|pss|small_crt|leaked_|partial_key|multi_prime|multiprime|takagi|naccache|kmov|p_minus|p_plus"),
    ("LAT",  r"fhe|ckks|bfv|tfhe|lwe|rlwe|mlkem|ml_kem|kyber|dilithium|mldsa|ml_dsa|falcon|ntru|sphincs|slhdsa|slh_dsa|bike|hqc|frodokem|mayo|uov|snova|sntrup|xwing|pqc|pqxdh|ckks|bfv|tfhe|fhe|ntt|modulus_switching|noise_flood|bootstrapping|shor|grover|qrom|ring_lwe|cbd|sampler|gaussian_skew|hawk"),
    ("CODE", r"mceliece|goppa|prange|isd_|stern_|dumer|syndrome|mdpc|rainbow|oil_subspace|oil_space|vinegar|multivariate|minrank|hfev|gepp|hfe_"),
    ("HBS",  r"xmss|lms_|hss_|merkle_ots|hypertree|fors|stateful|ots_index"),
    ("ZK",   r"zk_|groth16|plonk|plonky|halo2|stark|fri_|logup|plookup|lookup_|r1cs|circom|bulletproof|nova_|folding|snark|sumcheck|spartan|hypernova|protogalaxy|lasso|jolt|ultrahonk|shplonk|zkvm|risc0|cairo|poseidon|mimc|nullifier|range_proof|soundness|underconstrained|unconstrained|advice_cell|copy_constraint|boundary_constraint|permutation|binius"),
    ("MPC",  r"mpc|gg18|gg20|frost|musig|threshold|paillier|elgamal|chou_orlandi|oblivious|psi_|garbled|spdz|beaver|dkg|vss|secret_sharing|share_|share$|reencryption|timelock|vdf|accumulator|attribute_based|group_signature|proxy_|sealed_bid|commit_reveal|randomness_beacon|sse_|secret_share|lagrange|ring_signature|verifiable_encryption|dleq|equivocation|sabotage"),
    ("PROT", r"tls|ssh_|quic|dtls|http3|noise_|hpke|mls_|signal_|double_ratchet|megolm|ratchet|opaque|spake|srp_|pake|wireguard|openpgp|pgp_|ipsec|ikev2|macsec|bgpsec|rpki|session_ticket|psk_|0rtt|early_data|handshake|transcript|downgrade|anti_replay|amplification|terrapin|logjam|drown|freak|crime|breach|compression_oracle|efail|kci|ukc|reflection_attack|role_sep|keyupdate|retry_token|stekey|confinement|asn1|ber_vs_der|ber_"),
]
RET_RULES = [
    r"http|ssrf|cors|smugg|xs-leak|redos|hashdos|yaml_|_deser|pickle|zip_|zip_slip|symlink|k8s|kubernetes|oauth|oidc|saml|webauthn|fido|passkey|spiffe|acme_|dnssec|dns_|_dns|tcp_offpath|ntp_|imds|gha_|npm_|postinstall|container|cgroup|seccomp|pcie|jtag|spi_flash|tpm|" + A + r"tee_|sgx|sev_|tdx|arm_cca|gofetch|attestation|provenance|sigstore|tuf_|slsa|cosign|c2pa|mcp_|agentic|prompt|rag_|lora|dpsgd|federated|krum|differential_privacy|" + A + r"5g_|" + A + r"ble_|wpa|cold_boot|thunderbolt|rowhammer|spectre|zenbleed|downfall|portsmash|stride_prefetcher|nan_boxing|cache_bank|avx512|" + A + r"puf|hsm|pkcs11|delegatecall|" + A + r"evm|erc[0-9]|eip[0-9]|" + A + r"bridge|" + A + r"sd_|trojan_source|bidi|polyglot|starttls|hls_|postmessage|mxss|rebinding|rst_injection|clock_stepback|subnormal|pte_|smep|iommu|" + A + r"acs_|mprv|fuse_glitch|toctou|kms_envelope|cloud_|confidential_|zkml|xmss_mt|sealed_sender|privacypass|ohttp|openid4vp|kerberos|asrep|ntlm|x509|ocsp|crl_|bft_|consensus|nsec|zone_walking|git_tag|dependency_confusion|bip32|eip712|erc2612|ecrecover|multisig|cached_ephemeral|enclave|export_key_truncation|path_traversal|sql_injection|jku|kid_"
]
WEAK = [
    ("ECC",  r"ecdsa|ecdh|ed25519|ed448|x25519|x448|secp|p256|p384|p521|curve25519|curve448|schnorr|pohlig|dlog|glv|endomorphism|cofactor|small_order|low_order|batch_verify|rfc6979|dsa|bsgs|kangaroo|pollard_rho|scalar|clamp|zip215|sighash|taproot|psychic|offcurve|generator_validation|dh_"),
    ("HSH",  r"sha|hash|digest"),
    ("BLK",  r"cipher|round_"),
    ("ECC",  r"curve|ecdlp|elliptic|point_|prime_field|extension_field|binary_field"),
    ("META", r"bench|telemetry|_gate|sig_size"),
]

OVERRIDES = {
    11: "SC", 23: "RSA", 29: "LAT", 77: "META", 97: "META", 98: "ECC",
    136: "ECC", 157: "PROT", 164: "BLK", 185: "PROT", 222: "ECC", 276: "ECC",
    285: "PROT", 301: "RET", 328: "MPC", 385: "PROT", 389: "LAT", 418: "MPC",
    421: "ZK", 449: "PROT", 471: "BLK", 480: "MPC", 570: "ZK", 587: "MPC",
    590: "MPC", 611: "PROT", 695: "ZK", 699: "SC", 753: "LAT", 756: "ZK",
    781: "HBS", 825: "PROT", 1004: "HW", 1016: "LAT", 1017: "LAT", 1018: "SC",
    1019: "ZK", 1020: "ZK", 1021: "ZK", 1000: "SC", 106: "HSH", 156: "BLK",
    210: "BLK", 237: "BLK", 239: "HSH", 791: "RET", 807: "RET", 810: "RET",
    836: "RET", 876: "RET", 879: "RET", 887: "ECC", 889: "LAT", 933: "RET",
    999: "RET", 1022: "RET", 1024: "RET", 1035: "RET", 1036: "RET",
    50: "MAC", 208: "MAC", 338: "RET", 354: "RET", 511: "RET", 512: "RET", 872: "MAC",
    1: "RSA", 2: "RSA", 3: "RSA", 4: "RSA", 161: "COP", 172: "RSA", 180: "RSA",
    183: "RSA", 190: "ECC", 70: "HSH", 99: "HBS", 101: "HBS", 121: "ECC",
    118: "ECC", 48: "ECC", 63: "ECC", 221: "ECC", 345: "ECC", 314: "HBS",
    370: "HBS", 574: "HBS", 722: "HBS", 891: "HBS", 393: "SC", 539: "SC", 684: "SC",
    44: "MPC", 49: "MAC", 56: "MPC", 110: "MPC", 173: "MPC", 229: "MPC", 272: "MPC",
    386: "MPC", 398: "MPC", 447: "MPC", 489: "MPC", 596: "MPC", 463: "MPC",
    40: "MAC", 87: "MAC", 304: "MAC", 244: "MAC", 211: "MAC", 236: "MAC", 342: "MAC",
    391: "MAC", 402: "MAC", 408: "MAC", 112: "MAC", 130: "MAC", 140: "MAC", 94: "MAC",
    52: "MAC", 664: "MAC", 669: "MAC", 670: "MAC", 678: "MAC", 105: "MAC", 679: "MAC",
    17: "AEAD", 39: "AEAD", 45: "AEAD", 54: "AEAD", 58: "AEAD", 66: "AEAD", 79: "AEAD",
    92: "AEAD", 96: "AEAD", 107: "AEAD", 113: "AEAD", 119: "AEAD", 123: "AEAD",
    124: "AEAD", 125: "AEAD", 129: "AEAD", 131: "AEAD", 137: "AEAD", 201: "AEAD",
    207: "AEAD", 213: "AEAD", 225: "AEAD", 227: "AEAD", 249: "AEAD", 266: "AEAD",
    268: "AEAD", 306: "AEAD", 308: "AEAD", 319: "AEAD", 335: "AEAD", 339: "AEAD",
    356: "AEAD", 361: "AEAD", 368: "AEAD", 379: "AEAD", 396: "AEAD", 417: "AEAD",
    419: "AEAD", 495: "AEAD", 521: "AEAD", 528: "AEAD", 553: "AEAD", 662: "AEAD",
    665: "AEAD", 673: "AEAD", 674: "AEAD", 675: "AEAD", 680: "AEAD",
    21: "STR", 148: "STR", 153: "STR", 165: "STR", 181: "STR", 478: "STR",
    614: "STR", 900: "STR", 147: "STR", 217: "STR", 479: "STR", 151: "STR",
    205: "CLS", 192: "CLS", 197: "CLS", 178: "CLS", 163: "CLS", 169: "CLS",
    232: "CLS", 238: "CLS", 245: "CLS", 218: "CLS", 187: "CLS",
}
OVERRIDES.update({
    452: "SC", 355: "PROT", 498: "RET", 893: "PAIR", 801: "LAT", 517: "SC",
    651: "RET", 985: "ECC", 616: "HW", 743: "RET",
})
for _n in range(631, 651):
    OVERRIDES[_n] = "CHN"

TEXT_EXT = {".py", ".md", ".tex", ".json", ".toml", ".html", ".cu", ".lean",
            ".yml", ".yaml", ".cff", ".cpp", ".h", ".rs", ".txt", ".sage"}
SKIP_PATHS = {"RESULTS.md", "RESULTS.json", "CHANGELOG.md",
              "renumber-map.csv", "renumber-rename.tsv"}



# --------------------------------------------------------------------------
# 2. Tiers inside each block: easy, medium, hard, advanced, extra.
#    Judgement, from a stated rule (see the plan text):
#      easy      a model asserting a parameter or conformance invariant, no search
#      medium    a model that runs a search or needs a library, or an attack whose
#                recovery is closed form on one fixed instance
#      hard      an attack that searches: key ranking, seed sweep, success curve,
#                or a recovery that depends on a measured boundary
#      advanced  needs Sage, fpylll/BKZ, CUDA, a simulated device or fault campaign,
#                or runs over 2 s, or exploits a real implementation
#      extra     the exploit chains and the named items that reproduce a published
#                break end to end at research scale
# --------------------------------------------------------------------------
TIER_NAMES = {1: "easy", 2: "medium", 3: "hard", 4: "advanced", 5: "extra"}

NAMED_EXTRA = {5, 7, 11, 24, 26, 262, 289, 494, 654, 742, 1011, 1012}


def _runtime_ms():
    out = {}
    p = ROOT / "RESULTS.md"
    if not p.exists():
        return out
    for line in p.read_text(errors="replace").splitlines():
        mo = re.match(r"\|\s*`challenges/([^`]+)`\s*\|.*?\(([\d.]+)\s*ms\)", line)
        if mo:
            out[mo.group(1)] = max(out.get(mo.group(1), 0.0), float(mo.group(2)))
    return out


def tier_for(r, loc, runtime):
    name = r["script"].lower()
    if r["block"] == "CHN" or r["old"] in NAMED_EXTRA:
        return 5
    heavy = (r["runner"] == "sage" or "fpylll" in name or "bkz" in name
             or any(k in name for k in ("fault", "glitch", "laser", "dfa", "emfi",
                                        "probing", "second_order", "piret"))
             or (runtime or 0) > 2000)
    if heavy:
        return 4
    if r["kind"] == "model":
        return 1 if (loc <= 45 and r["strength"] != "library") else 2
    if loc <= 60 and (runtime or 0) < 50:
        return 2
    return 3


def block_for(num: int, name: str) -> str:
    if num in OVERRIDES:
        return OVERRIDES[num]
    for b, rx in STRONG:
        if re.search(rx, name):
            return b
    for rx in RET_RULES:
        if re.search(rx, name):
            return "RET"
    for b, rx in WEAK:
        if re.search(rx, name):
            return b
    return "RET"


def entries():
    out = []
    for e in discover_challenges(ROOT / "challenges"):
        stem = Path(e.script).name
        nm = re.sub(r"^c\d+[a-z]?_", "", stem).rsplit(".", 1)[0].lower()
        try:
            loc = len((ROOT / e.script).read_text(errors="replace").splitlines())
        except OSError:
            loc = 0
        r = {"old": e.number, "suffix": e.suffix, "script": e.script,
             "kind": e.kind, "strength": e.strength, "runner": e.runner,
             "block": block_for(e.number, nm), "loc": loc,
             "runtime": _runtime_ms().get(stem)}
        r["tier"] = tier_for(r, loc, r["runtime"])
        out.append(r)
    return out


def build_map():
    """old number -> new number, blocks in ORDER, existing first, slots after."""
    rows = entries()
    by_block = {b: [] for b in ORDER}
    for r in rows:
        by_block[r["block"]].append(r)
    mapping, table, cursor = {}, [], 1
    for b in ORDER:
        members = sorted(by_block[b], key=lambda r: (r["tier"], r["old"], r["suffix"]))
        start = cursor
        for r in members:
            mapping[r["old"]] = cursor
            r["new"] = cursor
            cursor += 1
        ex_end = cursor - 1
        n_new = NEW_SLOTS.get(b, 0)
        slot_start = cursor
        cursor += n_new
        table.append({
            "block": b, "vol": VOL[b], "label": LABEL[b], "existing": len(members),
            "new_items": n_new, "ex_start": start, "ex_end": ex_end,
            "slot_start": slot_start if n_new else 0,
            "slot_end": slot_start + n_new - 1 if n_new else 0,
            "tiers": {k: (min(r["new"] for r in members if r["tier"] == k),
                          max(r["new"] for r in members if r["tier"] == k))
                      for k in sorted({r["tier"] for r in members})},
        })
    # old path -> new path, worked out once here so apply and revert cannot disagree
    renames = []
    for r in sorted(rows, key=lambda r: -r["old"]):
        old_rel = r["script"]
        new_name = re.sub(r"^c(\d+)[a-z]?",
                          lambda mo: f"c{mapping[int(mo.group(1))]}",
                          Path(old_rel).name, count=1)
        renames.append({"old_num": r["old"], "new_num": r["new"],
                        "old": old_rel, "new": str(Path(old_rel).parent / new_name)})
    return rows, mapping, table, cursor - 1, renames


def _write_csvs(rows, mapping, renames):
    with open(ROOT / "renumber-map.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["old_id", "new_id", "block", "tier", "script"])
        for r in sorted(rows, key=lambda r: r["new"]):
            # the old side keeps a letter suffix where the suite has one (C2B);
            # the new side never carries one, so the renumber closes that hole.
            w.writerow([f"C{r['old']}{r['suffix'].upper()}", f"C{r['new']}",
                        r["block"], TIER_NAMES[r["tier"]], r["script"]])
    with open(ROOT / "renumber-rename.tsv", "w") as fh:
        for r in sorted(renames, key=lambda r: r["new_num"]):
            fh.write(f"{r['old']}\t{r['new']}\n")


def cmd_plan():
    rows, mapping, table, total, renames = build_map()
    print(f"blocks: {len(ORDER)}   existing items: {len(rows)}   reserved slots: "
          f"{sum(NEW_SLOTS.values())}   total: {total}")
    print(f"{'blk':5s} {'vol':4s} {'exist':>5s}  {'range':<18s} tier sub-ranges")
    for t in table:
        ex = f"C{t['ex_start']}-C{t['ex_end']}"
        tl = "  ".join(f"{TIER_NAMES[k][:4]}:C{v[0]}-C{v[1]}" for k, v in t["tiers"].items())
        print(f"{t['block']:5s} {t['vol']:4s} {t['existing']:5d}  {ex:<18s} {tl}")
    _write_csvs(rows, mapping, renames)
    print("\nwrote renumber-map.csv and renumber-rename.tsv")


def cmd_verify():
    rows, mapping, table, total, renames = build_map()
    olds = sorted(r["old"] for r in rows)
    assert olds == list(range(1, 1061)), "old numbers are not 1..1060"
    news = sorted(mapping.values())
    assert news == list(range(1, len(news) + 1)), "new numbers are not contiguous"
    assert len(set(news)) == len(news), "duplicate new numbers"
    assert total == 1060, f"total is {total}, expected 1060"
    cursor = 1
    for t in table:
        assert t["ex_start"] == cursor, f"gap before block {t['block']}"
        cursor = t["ex_end"] + 1
        assert t["existing"] == t["ex_end"] - t["ex_start"] + 1
    assert cursor == 1061, f"blocks end at {cursor - 1}, expected 1060"
    assert sum(t["existing"] for t in table) == 1060
    targets = [r["new"] for r in renames]
    assert len(set(targets)) == len(targets), "two items rename to the same path"
    gone = [r["old"] for r in renames
            if not (ROOT / r["old"]).exists() and not (ROOT / r["new"]).exists()]
    assert not gone, f"neither old nor new path exists for: {gone[:5]}"
    assert all(re.fullmatch(r"c\d+_.*\.py", Path(r["new"]).name) for r in renames
               if Path(r["new"]).suffix == ".py"), "a new filename keeps a letter suffix"
    print(f"verify OK: {len(rows)} items, 1..{total} contiguous across {len(ORDER)} blocks, "
          f"no gaps, no duplicates, {len(renames)} renames with unique targets")


def _tracked_text_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                         check=True).stdout.split()
    for rel in out:
        if rel in SKIP_PATHS or rel.startswith("assets/") or rel.startswith("data/"):
            continue
        if Path(rel).suffix.lower() in TEXT_EXT:
            yield ROOT / rel


def _rewrite(text: str, mapping: dict[int, int], suffixed: dict[int, str],
             invert: bool = False) -> str:
    """Swap challenge id tokens.

    The swap is keyed on the literal token, not on the number, so a letter suffix
    stays attached to the one item that has one (C2B) and a bare C2 in prose is left
    alone. That matters twice: C2 is not an item, and lines like "P1 ^ P2 = C1 ^ C2"
    are ciphertext labels rather than references.
    """
    # never touch a range expression like C601-C630, C1-C1060 or `C1`-`C2B`: those are
    # prose claims about grouping that a number swap would silently corrupt.
    held = {}

    def hold(mo):
        key = f"\x00RANGE{len(held)}\x00"
        held[key] = mo.group(0)
        return key
    text = re.sub(r"C\d+[A-Z]?`?(?:[\u2013\u2014-]{1,2})`?C\d+[A-Z]?", hold, text)

    tok_up, tok_lo = {}, {}
    for old, new in mapping.items():
        if invert:
            tok_up[f"C{old}"] = f"C{new}{suffixed.get(new, '')}"
            tok_lo[f"c{old}_"] = f"c{new}{suffixed.get(new, '').lower()}_"
        else:
            tok_up[f"C{old}{suffixed.get(old, '')}"] = f"C{new}"
            tok_lo[f"c{old}{suffixed.get(old, '').lower()}_"] = f"c{new}_"

    # A token inside a bitwise or concatenation expression is a ciphertext label, not
    # a reference: "P1 ^ P2 = C1 ^ C2", "C1 || C2 || C3". Those are skipped in both
    # directions, so the round trip stays exact and the prose keeps its meaning.
    expr_before = re.compile(r"(\^|\|\||=|\+)\s*$")
    expr_after = re.compile(r"^\s*(\^|\|\||=|\+)")

    def skip(mo):
        t = mo.string
        before = t[max(0, mo.start() - 3):mo.start()]
        after = t[mo.end():mo.end() + 3]
        if expr_before.search(before) or expr_after.match(after):
            return True
        # a token inside a tuple or list is a variable: "(C1, C2, T)", "(P1, C1)"
        if before and before[-1] in "([{":
            return True
        return bool(after and after[0] in ",)]}")

    def up(mo):
        if skip(mo):
            return mo.group(0)
        return tok_up.get(mo.group(0), mo.group(0))

    def lo(mo):
        if skip(mo):
            return mo.group(0)
        return tok_lo.get(mo.group(0), mo.group(0))

    text = re.sub(r"\bC\d+[A-Z]?\b", up, text)
    text = re.sub(r"(?<=challenges/)c\d+[a-z]?_", lo, text)
    text = re.sub(r"(?<=`)c\d+[a-z]?_", lo, text)
    for key, val in held.items():
        text = text.replace(key, val)
    return text


CODE_EXT = {".py", ".cu", ".cpp", ".h", ".rs", ".lean", ".sage"}
C_COMMENT_EXT = {".cu", ".cpp", ".h"}


def _py_spans(text: str):
    """(start, end) offsets of every string and comment token, or None if it will not parse."""
    import io
    import tokenize
    offs, pos = [0], 0
    for line in text.splitlines(keepends=True):
        pos += len(line)
        offs.append(pos)
    spans = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type in (tokenize.STRING, tokenize.COMMENT):
                (r1, c1), (r2, c2) = tok.start, tok.end
                spans.append((offs[r1 - 1] + c1, offs[r2 - 1] + c2))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None
    return spans


def _c_spans(text: str):
    return [(m.start(), m.end()) for m in re.finditer(r"//[^\n]*|/\*.*?\*/", text, re.S)]


def rewrite_file(path, mapping, suffixed, invert: bool = False) -> bool:
    """Rewrite id tokens only where a reader can see them: strings, comments, prose.

    Code identifiers named C1 or C2 (ciphertext blocks, tuple unpacks) are left alone,
    which is the difference between a renumber and a find-and-replace that quietly
    breaks a dozen challenge bodies.
    """
    src = path.read_text(encoding="utf-8", errors="surrogateescape")
    ext = path.suffix.lower()
    if ext in C_COMMENT_EXT:
        spans = _c_spans(src)
    elif ext == ".py":
        spans = _py_spans(src)
        if spans is None:
            print(f"  skipped (will not parse, edit by hand): {path.relative_to(ROOT)}")
            return False
    else:
        spans = None
    if spans is None:
        out = _rewrite(src, mapping, suffixed, invert)
    else:
        parts, last = [], 0
        for a, b in spans:
            parts.append(src[last:a])
            parts.append(_rewrite(src[a:b], mapping, suffixed, invert))
            last = b
        parts.append(src[last:])
        out = "".join(parts)
    if path.name == "registry.py":
        out = _rewrite_prefixes(out, mapping)
    if out == src:
        return False
    path.write_text(out, encoding="utf-8", errors="surrogateescape")
    return True


PREFIX_LINES = ("FAST_FLAG_PREFIXES", "TIMING_SENSITIVE_PREFIXES", "META_GATE_PREFIXES")


def _rewrite_prefixes(text: str, mapping: dict[int, int]) -> str:
    def line_repl(line):
        if line.startswith(PREFIX_LINES):
            return re.sub(r'"c(\d+)_"',
                          lambda mo: f'"c{mapping[int(mo.group(1))]}_"'
                          if int(mo.group(1)) in mapping else mo.group(0), line)
        return line
    return "\n".join(line_repl(l) for l in text.split("\n"))


def cmd_apply():
    rows, mapping, table, total, renames = build_map()
    suffixed = {r["old"]: r["suffix"].upper() for r in rows if r["suffix"]}
    _write_csvs(rows, mapping, renames)
    dirty = [l for l in subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                                       capture_output=True, text=True).stdout.splitlines()
             if l[:2].strip() and not l.startswith("??")]
    if dirty:
        sys.exit("refusing to run: tracked files are modified. Commit or stash first.")
    top = [int(re.match(r"c(\d+)", p.name).group(1))
           for p in (ROOT / "challenges").glob("c[0-9]*_*")
           if re.match(r"c(\d+)", p.name)]
    if top and max(top) > 1060:
        sys.exit(f"refusing to run: challenge number {max(top)} is above 1060, looks already applied.")
    # 1. work out every move first, abort if any target is occupied by a different file
    moves = []
    for r in renames:
        old, new = ROOT / r["old"], ROOT / r["new"]
        if new == old:
            continue
        if not old.exists():
            sys.exit(f"refusing to run: expected file is missing: {r['old']}")
        moves.append((old, new))
    for old, new in moves:
        if new.exists() and new != old:
            sys.exit(f"refusing to run: target already exists: {new.relative_to(ROOT)}")
    for old, new in moves:
        subprocess.run(["git", "mv", str(old), str(new)], cwd=ROOT, check=True)
    # 2. rename top-level c<N>_*.cu / *.cpp helpers the same way
    for p in list(ROOT.glob("c[0-9]*_*")):
        if p.is_file() and p.suffix in {".cu", ".cpp"}:
            mo = re.match(r"c(\d+)", p.name)
            if mo and int(mo.group(1)) in mapping:
                new = p.parent / re.sub(r"^c(\d+)[a-z]?",
                                        lambda m2: f"c{mapping[int(m2.group(1))]}", p.name, count=1)
                if new != p:
                    subprocess.run(["git", "mv", str(p), str(new)], cwd=ROOT, check=True)
    # 3. rewrite ID tokens in every tracked text file
    for path in _tracked_text_files():
        if path.exists():
            rewrite_file(path, mapping, suffixed)
    # 5. the chain regex in infer_category
    reg = ROOT / "challenges/registry.py"
    src = reg.read_text()
    chn = next(t for t in table if t["block"] == "CHN")
    old_rule = 'if re.match(r"c6[3-5]\\d_chain_", n):'
    new_rule = (f'if re.match(r"c\\d+_chain_", n) and '
                f'{chn["ex_start"]} <= int(re.match(r"c(\\d+)_chain_", n).group(1)) <= {chn["ex_end"]}:')
    if old_rule in src:
        reg.write_text(src.replace(old_rule, new_rule))
    print("applied. now run:")
    print("  python3 scripts/renumber.py verify")
    print("  python3 challenges/run_all.py --fast --json --jobs 6")
    print("  python3 scripts/generate_weaknesses_doc.py")
    print("  python3 crymeariver_cli.py build-dashboard")
    print("  python3 crymeariver_cli.py verify-all")


def cmd_revert():
    csv_path = ROOT / "renumber-map.csv"
    tsv_path = ROOT / "renumber-rename.tsv"
    if not csv_path.exists():
        sys.exit("no renumber-map.csv; cannot revert")
    with open(csv_path) as fh:
        rows_csv = list(csv.DictReader(fh))
    still_there = sum(1 for row in rows_csv if (ROOT / row["script"]).exists())
    if still_there > len(rows_csv) // 2:
        sys.exit(f"refusing to revert: {still_there} of {len(rows_csv)} old paths still exist, "
                 "the tree does not look renumbered.")
    mapping = {int(re.sub(r"\D", "", row["new_id"])): int(re.sub(r"\D", "", row["old_id"]))
               for row in rows_csv}

    def _id_parts(id_str: str):
        mo = re.fullmatch(r"C(\d+)([A-Z]?)", id_str.strip())
        return (int(mo.group(1)), mo.group(2)) if mo else (0, "")

    # only a trailing letter counts as a suffix: every id starts with C
    suffixed = {n: sfx for n, sfx in (_id_parts(row["old_id"]) for row in rows_csv) if sfx}
    # the tsv is the authority on names when it is there; the csv can rebuild it
    if tsv_path.exists():
        pairs = [tuple(l.split("\t")) for l in tsv_path.read_text().splitlines() if "\t" in l]
    else:
        pairs = []
        for row in rows_csv:
            old_name = Path(row["script"]).name
            new_num = int(re.sub(r"\D", "", row["new_id"]))
            pairs.append((row["script"],
                          str(Path(row["script"]).parent /
                              re.sub(r"^c(\d+)[a-z]?", f"c{new_num}", old_name, count=1))))
    order = sorted(pairs, key=lambda pr: -int(re.match(r"c(\d+)", Path(pr[1]).name).group(1)))
    for old_rel, new_rel in order:
        cur, back = ROOT / new_rel, ROOT / old_rel
        if cur.exists() and cur != back:
            subprocess.run(["git", "mv", str(cur), str(back)], cwd=ROOT, check=True)
    for p in list(ROOT.glob("c[0-9]*_*")):
        if p.is_file() and p.suffix in {".cu", ".cpp"}:
            mo = re.match(r"c(\d+)", p.name)
            if mo and int(mo.group(1)) in mapping:
                new = p.parent / re.sub(r"^c(\d+)", lambda m2: f"c{mapping[int(m2.group(1))]}",
                                        p.name, count=1)
                if new != p:
                    subprocess.run(["git", "mv", str(p), str(new)], cwd=ROOT, check=True)
    for path in _tracked_text_files():
        if path.exists():
            rewrite_file(path, mapping, suffixed, invert=True)
    # the chain rule is code, not a string, so put it back explicitly
    reg = ROOT / "challenges/registry.py"
    src = reg.read_text()
    marker = 'if re.match(r"c\\d+_chain_", n) and '
    if marker in src:
        table = build_map()[2]
        chn = next(t for t in table if t["block"] == "CHN")
        cur = (marker + f'{chn["ex_start"]} <= int(re.match(r"c(\\d+)_chain_", n).group(1)) '
               f'<= {chn["ex_end"]}:')
        reg.write_text(src.replace(cur, 'if re.match(r"c6[3-5]\\d_chain_", n):'))
    # generated artifacts cannot be un-generated, only restored from the commit
    subprocess.run(["git", "checkout", "--", "dashboard.html", "RESULTS.md",
                    "CHALLENGE_WEAKNESSES.md"], cwd=ROOT, check=False)
    left = subprocess.run(["git", "diff", "--name-only"], cwd=ROOT,
                          capture_output=True, text=True).stdout.split()
    if left:
        print(f"reverted, but {len(left)} tracked file(s) still differ:")
        for f in left:
            print(f"  {f}")
        print("A C2 in prose can be either a ciphertext label or an id; the script cannot")
        print("tell them apart on the way back. Check each one, then:")
        print("  git checkout -- <file>")
    else:
        print("reverted from renumber-map.csv: tree matches the commit exactly")


def cmd_review():
    """List every C-token the rewrite deliberately left alone, for hand checking."""
    rows, mapping, table, total, renames = build_map()
    expr_before = re.compile(r"(\^|\|\||=|\+)\s*$")
    expr_after = re.compile(r"^\s*(\^|\|\||=|\+)")
    pat = re.compile(r"\bC\d+[A-Z]?\b")
    out, expr, unknown = [], 0, 0
    for path in _tracked_text_files():
        rel = path.relative_to(ROOT)
        try:
            lines = path.read_text(errors="replace").splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            for mo in pat.finditer(line):
                tok = mo.group(0)
                if re.fullmatch(r"C\d+[A-Z]?", tok) is None:
                    continue
                num = int(re.sub(r"\D", "", tok))
                after = line[mo.end():mo.end() + 3]
                before = line[max(0, mo.start() - 3):mo.start()]
                if expr_before.search(before) or expr_after.match(after):
                    expr += 1
                    out.append(f"{rel}:{i}: EXPRESSION {tok}  |  {line.strip()[:110]}")
                elif num not in mapping:
                    unknown += 1
                    out.append(f"{rel}:{i}: NOT AN ID {tok}  |  {line.strip()[:110]}")
    (ROOT / "renumber-review.txt").write_text("\n".join(out) + "\n")
    print(f"wrote renumber-review.txt: {len(out)} tokens left alone "
          f"({expr} inside an expression, {unknown} not a current id)")


def cmd_explain(arg: str):
    rows, mapping, table, total, renames = build_map()
    n = int(re.sub(r"\D", "", arg))
    hit = next((r for r in rows if r["old"] == n), None)
    if hit:
        print(f"C{n} -> C{hit['new']}  block {hit['block']}  {hit['script']}")
        return
    hit = next((r for r in rows if r["new"] == n), None)
    if hit:
        print(f"C{n} is new C{hit['new']} <- old C{hit['old']}  block {hit['block']}  {hit['script']}")
        return
    for t in table:
        if t["slot_start"] and t["slot_start"] <= n <= t["slot_end"]:
            print(f"C{n} is a reserved expansion slot in block {t['block']}")
            return
    print(f"C{n} is not in the map")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    {"plan": cmd_plan, "verify": cmd_verify, "apply": cmd_apply,
     "revert": cmd_revert, "review": cmd_review}.get(mode, lambda: cmd_explain(mode))()


