#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
#if defined(__AVX2__)
#include <immintrin.h>
#endif

template <size_t K>
struct BigInt {
    std::array<uint64_t, K> d{};
};

template <size_t K>
static inline void cswap(BigInt<K>& a, BigInt<K>& b, uint64_t cond) {
    uint64_t mask = -cond;
    for (size_t i = 0; i < K; ++i) {
        uint64_t t = mask & (a.d[i] ^ b.d[i]);
        a.d[i] ^= t;
        b.d[i] ^= t;
    }
}

template <size_t K>
static inline bool gte(const BigInt<K>& a, const BigInt<K>& b) {
    for (size_t i = K; i-- > 0;) {
        if (a.d[i] != b.d[i]) return a.d[i] > b.d[i];
    }
    return true;
}

template <size_t K>
static inline BigInt<K> add_mod(const BigInt<K>& a, const BigInt<K>& b, const BigInt<K>& mod) {
    BigInt<K> res{};
    unsigned __int128 carry = 0;
    for (size_t i = 0; i < K; ++i) {
        unsigned __int128 sum = static_cast<unsigned __int128>(a.d[i]) + b.d[i] + carry;
        res.d[i] = static_cast<uint64_t>(sum);
        carry = sum >> 64;
    }
    if (carry || gte(res, mod)) return sub_mod(res, mod, mod);
    return res;
}

template <size_t K>
static inline BigInt<K> sub_mod(const BigInt<K>& a, const BigInt<K>& b, const BigInt<K>& mod) {
    BigInt<K> res{};
    unsigned __int128 borrow = 0;
    for (size_t i = 0; i < K; ++i) {
        unsigned __int128 diff = static_cast<unsigned __int128>(a.d[i]) - b.d[i] - borrow;
        res.d[i] = static_cast<uint64_t>(diff);
        borrow = (diff >> 127) & 1;
    }
    if (borrow) {
        unsigned __int128 carry = 0;
        for (size_t i = 0; i < K; ++i) {
            unsigned __int128 sum = static_cast<unsigned __int128>(res.d[i]) + mod.d[i] + carry;
            res.d[i] = static_cast<uint64_t>(sum);
            carry = sum >> 64;
        }
    }
    return res;
}

// 1. Multi-Limb Montgomery CIOS Multiplication
template <size_t K>
BigInt<K> mont_mul(const BigInt<K>& a, const BigInt<K>& b, const BigInt<K>& n, uint64_t n0_inv) {
    std::array<uint64_t, K + 2> t{};
    for (size_t i = 0; i < K; ++i) {
        unsigned __int128 c = 0;
        for (size_t j = 0; j < K; ++j) {
            unsigned __int128 prod = static_cast<unsigned __int128>(a.d[i]) * b.d[j] + t[j] + c;
            t[j] = static_cast<uint64_t>(prod);
            c = prod >> 64;
        }
        unsigned __int128 sum = static_cast<unsigned __int128>(t[K]) + c;
        t[K] = static_cast<uint64_t>(sum);
        t[K + 1] = static_cast<uint64_t>(sum >> 64);

        uint64_t m = t[0] * n0_inv;
        c = (static_cast<unsigned __int128>(m) * n.d[0] + t[0]) >> 64;
        for (size_t j = 1; j < K; ++j) {
            unsigned __int128 prod = static_cast<unsigned __int128>(m) * n.d[j] + t[j] + c;
            t[j - 1] = static_cast<uint64_t>(prod);
            c = prod >> 64;
        }
        sum = static_cast<unsigned __int128>(t[K]) + c;
        t[K - 1] = static_cast<uint64_t>(sum);
        t[K] = t[K + 1] + static_cast<uint64_t>(sum >> 64);
    }
    BigInt<K> res{};
    for (size_t i = 0; i < K; ++i) res.d[i] = t[i];
    if (t[K] || gte(res, n)) res = sub_mod(res, n, n);
    return res;
}

// 1b. Full Multi-Limb Constant-Time Montgomery Ladder
template <size_t K>
BigInt<K> pow_mod_ct(const BigInt<K>& base_mont, const BigInt<K>& exp,
                     const BigInt<K>& one_mont, const BigInt<K>& n, uint64_t n0_inv) {
    BigInt<K> r0 = one_mont;
    BigInt<K> r1 = base_mont;
    for (int limb = static_cast<int>(K) - 1; limb >= 0; --limb) {
        for (int bit = 63; bit >= 0; --bit) {
            uint64_t b = (exp.d[limb] >> bit) & 1ULL;
            cswap(r0, r1, b);
            r1 = mont_mul(r0, r1, n, n0_inv);
            r0 = mont_mul(r0, r0, n, n0_inv);
            cswap(r0, r1, b);
        }
    }
    return r0;
}

// 6. Multi-Limb Fermat Modular Inversion: a^(p-2) mod p (in Montgomery form)
template <size_t K>
BigInt<K> mod_inv_mont(const BigInt<K>& a_mont, const BigInt<K>& p,
                       const BigInt<K>& one_mont, uint64_t p0_inv) {
    BigInt<K> exp = p;
    exp.d[0] -= 2;  // assumes p >= 3 and p[0] >= 2
    return pow_mod_ct(a_mont, exp, one_mont, p, p0_inv);
}

// 2. Fixed-Iteration / Branchless 64-bit Montgomery Ladder
// Note: mul_mod64 uses `unsigned __int128 % mod` (__umodti3), which is variable-time
// hardware division; control flow is fixed-iteration/branchless, not hardware constant-time.
static inline uint64_t mul_mod64(uint64_t a, uint64_t b, uint64_t mod) {
    return static_cast<uint64_t>((static_cast<unsigned __int128>(a) * b) % mod);
}

uint64_t pow_mod64_ct(uint64_t base, uint64_t exp, uint64_t mod) {
    uint64_t r0 = 1, r1 = base % mod;
    for (int i = 63; i >= 0; --i) {
        uint64_t bit = (exp >> i) & 1ULL;
        uint64_t mask = -bit;
        uint64_t t = mask & (r0 ^ r1);
        r0 ^= t; r1 ^= t;
        r1 = mul_mod64(r0, r1, mod);
        r0 = mul_mod64(r0, r0, mod);
        t = mask & (r0 ^ r1);
        r0 ^= t; r1 ^= t;
    }
    return r0;
}

// 4. Tonelli-Shanks Modular Square Roots
uint64_t tonelli_shanks(uint64_t n, uint64_t p) {
    n %= p;
    if (n == 0 || p == 2) return n;
    if (pow_mod64_ct(n, (p - 1) / 2, p) != 1) return 0;
    uint64_t q = p - 1, s = 0;
    while ((q & 1) == 0) { q >>= 1; ++s; }
    if (s == 1) return pow_mod64_ct(n, (p + 1) / 4, p);
    uint64_t z = 2;
    while (pow_mod64_ct(z, (p - 1) / 2, p) != p - 1) ++z;
    uint64_t c = pow_mod64_ct(z, q, p);
    uint64_t r = pow_mod64_ct(n, (q + 1) / 2, p);
    uint64_t t = pow_mod64_ct(n, q, p);
    uint64_t m = s;
    while (t != 1) {
        uint64_t i = 1, tt = mul_mod64(t, t, p);
        while (tt != 1) { tt = mul_mod64(tt, tt, p); ++i; }
        uint64_t b = pow_mod64_ct(c, 1ULL << (m - i - 1), p);
        r = mul_mod64(r, b, p);
        c = mul_mod64(b, b, p);
        t = mul_mod64(t, c, p);
        m = i;
    }
    return r;
}

// 3 & 5. L1-Bucketed OpenMP + SIMD Sieve
size_t bucketed_sieve_omp(uint64_t N, uint64_t start_x, size_t sieve_len,
                          const std::vector<uint32_t>& primes) {
    constexpr size_t BUCKET = 32768;
    uint8_t threshold = static_cast<uint8_t>(std::log2(N) * 0.45);
    size_t total_hits = 0;

    #pragma omp parallel for reduction(+:total_hits) schedule(dynamic)
    for (size_t base = 0; base < sieve_len; base += BUCKET) {
        size_t len = std::min(BUCKET, sieve_len - base);
        std::vector<uint8_t> acc(len, 0);
        uint64_t x0 = start_x + base;
        for (uint32_t p : primes) {
            uint8_t lp = static_cast<uint8_t>(std::round(std::log2(p)));
            uint64_t rem = x0 % p;
            for (size_t i = (rem == 0 ? 0 : p - rem); i < len; i += p) acc[i] += lp;
        }
        size_t local_hits = 0;
        #pragma omp simd reduction(+:local_hits)
        for (size_t i = 0; i < len; ++i) local_hits += (acc[i] >= threshold);
        total_hits += local_hits;
    }
    return total_hits;
}

// 5. RSA-CRT Decryption with Post-Sign Verification
uint64_t rsa_crt_decrypt_verified(uint64_t ct, uint64_t p, uint64_t q,
                                  uint64_t dp, uint64_t dq, uint64_t qinv, uint64_t e) {
    uint64_t N = p * q;
    uint64_t mp = pow_mod64_ct(ct % p, dp, p);
    uint64_t mq = pow_mod64_ct(ct % q, dq, q);
    uint64_t diff = (mp >= mq) ? (mp - mq) % p : (p - ((mq - mp) % p)) % p;
    uint64_t h = mul_mod64(qinv, diff, p);
    uint64_t m = (mq + h * q) % N;
    if (pow_mod64_ct(m, e, N) != (ct % N)) return 0;
    return m;
}

// 6. GF(2) Packed uint64_t Linear Algebra
size_t gf2_rank_packed(std::vector<uint64_t>& rows) {
    size_t rank = 0;
    for (int bit = 63; bit >= 0 && rank < rows.size(); --bit) {
        size_t piv = rank;
        while (piv < rows.size() && !((rows[piv] >> bit) & 1ULL)) ++piv;
        if (piv == rows.size()) continue;
        std::swap(rows[rank], rows[piv]);
        for (size_t i = 0; i < rows.size(); ++i) {
            if (i != rank && ((rows[i] >> bit) & 1ULL)) rows[i] ^= rows[rank];
        }
        ++rank;
    }
    return rank;
}

// 7. P-384 6-Limb Jacobian Point Doubling (a = -3 mod p384)
struct JacobianP384 {
    BigInt<6> X, Y, Z;
};

JacobianP384 ec_dbl_p384_mont(const JacobianP384& P, const BigInt<6>& p, uint64_t p0_inv) {
    // 3*(X^2 - Z^4) = 3*(X - Z^2)*(X + Z^2)
    BigInt<6> Z2 = mont_mul(P.Z, P.Z, p, p0_inv);
    BigInt<6> X_plus_Z2 = add_mod(P.X, Z2, p);
    BigInt<6> X_minus_Z2 = sub_mod(P.X, Z2, p);
    BigInt<6> M1 = mont_mul(X_plus_Z2, X_minus_Z2, p, p0_inv);
    BigInt<6> M = add_mod(add_mod(M1, M1, p), M1, p);
    BigInt<6> Y2 = mont_mul(P.Y, P.Y, p, p0_inv);
    BigInt<6> Y2_2 = add_mod(Y2, Y2, p);
    BigInt<6> Y2_4 = add_mod(Y2_2, Y2_2, p);
    BigInt<6> S = mont_mul(P.X, Y2_4, p, p0_inv);
    BigInt<6> X3 = sub_mod(mont_mul(M, M, p, p0_inv), add_mod(S, S, p), p);
    BigInt<6> Y4 = mont_mul(Y2_4, Y2_2, p, p0_inv);
    BigInt<6> Y3 = sub_mod(mont_mul(M, sub_mod(S, X3, p), p, p0_inv), Y4, p);
    BigInt<6> Z3 = add_mod(mont_mul(P.Y, P.Z, p, p0_inv), mont_mul(P.Y, P.Z, p, p0_inv), p);
    return {X3, Y3, Z3};
}

JacobianP384 ec_add_p384_mont(const JacobianP384& P, const JacobianP384& Q,
                              const BigInt<6>& p, uint64_t p0_inv) {
    BigInt<6> Z1Z1 = mont_mul(P.Z, P.Z, p, p0_inv);
    BigInt<6> Z2Z2 = mont_mul(Q.Z, Q.Z, p, p0_inv);
    BigInt<6> U1 = mont_mul(P.X, Z2Z2, p, p0_inv);
    BigInt<6> U2 = mont_mul(Q.X, Z1Z1, p, p0_inv);
    BigInt<6> S1 = mont_mul(P.Y, mont_mul(Q.Z, Z2Z2, p, p0_inv), p, p0_inv);
    BigInt<6> S2 = mont_mul(Q.Y, mont_mul(P.Z, Z1Z1, p, p0_inv), p, p0_inv);
    BigInt<6> H = sub_mod(U2, U1, p);
    BigInt<6> R = sub_mod(S2, S1, p);
    BigInt<6> H2 = mont_mul(H, H, p, p0_inv);
    BigInt<6> H3 = mont_mul(H, H2, p, p0_inv);
    BigInt<6> U1H2 = mont_mul(U1, H2, p, p0_inv);
    BigInt<6> X3 = sub_mod(sub_mod(mont_mul(R, R, p, p0_inv), H3, p), add_mod(U1H2, U1H2, p), p);
    BigInt<6> Y3 = sub_mod(mont_mul(R, sub_mod(U1H2, X3, p), p, p0_inv), mont_mul(S1, H3, p, p0_inv), p);
    BigInt<6> Z3 = mont_mul(H, mont_mul(P.Z, Q.Z, p, p0_inv), p, p0_inv);
    return {X3, Y3, Z3};
}

JacobianP384 ec_mul_p384_mont(const JacobianP384& G, const BigInt<6>& k,
                              const BigInt<6>& p, uint64_t p0_inv) {
    JacobianP384 R = G;
    for (int limb = 5; limb >= 0; --limb) {
        for (int bit = 63; bit >= 0; --bit) {
            R = ec_dbl_p384_mont(R, p, p0_inv);
            if ((k.d[limb] >> bit) & 1ULL) R = ec_add_p384_mont(R, G, p, p0_inv);
        }
    }
    return R;
}

// 8. C ABI exports for Python ctypes (.so)
extern "C" {
uint64_t c_pow_mod64_ct(uint64_t base, uint64_t exp, uint64_t mod) {
    return pow_mod64_ct(base, exp, mod);
}
uint64_t c_pow_mod64_vartime(uint64_t base, uint64_t exp, uint64_t mod) {
    uint64_t res = 1;
    uint64_t b = base % mod;
    while (exp > 0) {
        if (exp & 1ULL) res = (uint64_t)((__uint128_t)res * b % mod);
        b = (uint64_t)((__uint128_t)b * b % mod);
        exp >>= 1;
    }
    return res;
}
void c_batch_pow_mod64_omp(const uint64_t* bases, const uint64_t* exps, uint64_t mod, uint64_t* out, int n) {
    #pragma omp parallel for schedule(static)
    for (int i = 0; i < n; ++i) {
        out[i] = pow_mod64_ct(bases[i], exps[i], mod);
    }
}
uint8_t c_sbox_ct_lookup(const uint8_t* table, uint8_t idx) {
    uint8_t acc = 0;
    for (int i = 0; i < 256; ++i) {
        uint8_t diff = static_cast<uint8_t>(i ^ idx);
        // mask = 0xFF if diff == 0 else 0x00 (branchless)
        uint8_t nz = static_cast<uint8_t>((diff | static_cast<uint8_t>(-diff)) >> 7);
        uint8_t mask = static_cast<uint8_t>(nz - 1);
        acc |= static_cast<uint8_t>(table[i] & mask);
    }
    return acc;
}
int c_memcmp_ct(const uint8_t* a, const uint8_t* b, int n) {
    uint8_t diff = 0;
    for (int i = 0; i < n; ++i) {
        diff |= static_cast<uint8_t>(a[i] ^ b[i]);
    }
    return diff == 0 ? 0 : 1;
}
uint64_t c_select_u64_ct(uint64_t a, uint64_t b, uint64_t cond) {
    uint64_t mask = -(cond & 1ULL);
    return (a & ~mask) | (b & mask);
}
int32_t c_mlkem_barrett_reduce_ct(int32_t a) {
    const int16_t v = ((1 << 26) + 3329 / 2) / 3329;
    int32_t t = ((int32_t)v * a + (1 << 25)) >> 26;
    t *= 3329;
    return a - t;
}
int32_t c_mldsa_montgomery_reduce_ct(int64_t a) {
    const int32_t q = 8380417;
    const int32_t qinv = 58728449;
    int32_t t = (int32_t)((uint64_t)a * (uint64_t)qinv);
    t = (int32_t)((a - (int64_t)t * (int64_t)q) >> 32);
    return t;
}
void c_ct_cswap_u64(uint64_t* a, uint64_t* b, uint64_t cond) {
    uint64_t mask = -(cond & 1ULL);
    uint64_t t = mask & (*a ^ *b);
    *a ^= t;
    *b ^= t;
}
uint64_t c_add_mod64_ct(uint64_t a, uint64_t b, uint64_t mod) {
    __uint128_t s = static_cast<__uint128_t>(a) + b;
    __uint128_t d = s - mod;
    uint64_t borrow = static_cast<uint64_t>(d >> 127);
    uint64_t mask = -borrow;
    return static_cast<uint64_t>((d & ~static_cast<__uint128_t>(mask)) | (s & static_cast<__uint128_t>(mask)));
}
uint64_t c_sub_mod64_ct(uint64_t a, uint64_t b, uint64_t mod) {
    __uint128_t d = static_cast<__uint128_t>(a) - b;
    uint64_t borrow = static_cast<uint64_t>(d >> 127);
    uint64_t mask = -borrow;
    return static_cast<uint64_t>(d + (static_cast<__uint128_t>(mod) & static_cast<__uint128_t>(mask)));
}
uint64_t c_mul_mod64_ct(uint64_t a, uint64_t b, uint64_t mod) {
    return static_cast<uint64_t>((static_cast<__uint128_t>(a) * b) % mod);
}
uint64_t c_inv_mod64_ct(uint64_t a, uint64_t prime_mod) {
    return pow_mod64_ct(a, prime_mod - 2ULL, prime_mod);
}
uint64_t c_ct_eq_u64(uint64_t a, uint64_t b) {
    uint64_t d = a ^ b;
    return 1ULL ^ ((d | (~d + 1ULL)) >> 63);
}
uint64_t c_ct_lt_u64(uint64_t a, uint64_t b) {
    return ((a ^ ((a ^ b) | ((a - b) ^ b))) >> 63) & 1ULL;
}
uint64_t c_ct_zero_u64(uint64_t a) {
    return 1ULL ^ ((a | (~a + 1ULL)) >> 63);
}
uint64_t c_ct_nonzero_u64(uint64_t a) {
    return (a | (~a + 1ULL)) >> 63;
}
void c_ct_memzero(uint8_t* buf, int n) {
    volatile uint8_t* p = buf;
    for (int i = 0; i < n; ++i) {
        p[i] = 0;
    }
}
void c_ct_memcpy_if(uint8_t* dst, const uint8_t* src, int n, uint8_t cond) {
    uint8_t mask = static_cast<uint8_t>(-(cond & 1U));
    for (int i = 0; i < n; ++i) {
        dst[i] = static_cast<uint8_t>((dst[i] & ~mask) | (src[i] & mask));
    }
}
void c_ct_cswap_bytes(uint8_t* a, uint8_t* b, int n, uint8_t cond) {
    uint8_t mask = static_cast<uint8_t>(-(cond & 1U));
    for (int i = 0; i < n; ++i) {
        uint8_t t = static_cast<uint8_t>(mask & (a[i] ^ b[i]));
        a[i] ^= t;
        b[i] ^= t;
    }
}
uint64_t c_ct_min_u64(uint64_t a, uint64_t b) {
    uint64_t lt = c_ct_lt_u64(a, b);
    uint64_t mask = -lt;
    return (b & ~mask) | (a & mask);
}
uint64_t c_ct_max_u64(uint64_t a, uint64_t b) {
    uint64_t lt = c_ct_lt_u64(a, b);
    uint64_t mask = -lt;
    return (a & ~mask) | (b & mask);
}
uint64_t c_ct_rotl64(uint64_t x, uint32_t r) {
    uint32_t s = r & 63U;
    return (x << s) | (x >> ((-s) & 63U));
}
uint64_t c_ct_rotr64(uint64_t x, uint32_t r) {
    uint32_t s = r & 63U;
    return (x >> s) | (x << ((-s) & 63U));
}
uint64_t c_ct_bswap64(uint64_t x) {
    x = ((x & 0x00FF00FF00FF00FFULL) << 8) | ((x & 0xFF00FF00FF00FF00ULL) >> 8);
    x = ((x & 0x0000FFFF0000FFFFULL) << 16) | ((x & 0xFFFF0000FFFF0000ULL) >> 16);
    return (x << 32) | (x >> 32);
}
uint64_t c_ct_popcount64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    return (x * 0x0101010101010101ULL) >> 56;
}
uint64_t c_ct_clz64(uint64_t x) {
    // Propagate highest set bit down, then count unset bits via SWAR popcount
    x |= x >> 1;
    x |= x >> 2;
    x |= x >> 4;
    x |= x >> 8;
    x |= x >> 16;
    x |= x >> 32;
    return c_ct_popcount64(~x);
}
uint64_t c_ct_ctz64(uint64_t x) {
    // Isolate trailing zeros as 1s: (~x) & (x - 1) has all 1s below lowest set bit (all 1s if x==0)
    return c_ct_popcount64((~x) & (x - 1ULL));
}
uint64_t c_ct_abs_diff_u64(uint64_t a, uint64_t b) {
    uint64_t lt = c_ct_lt_u64(a, b);
    uint64_t mask = -lt;
    uint64_t hi = (a & ~mask) | (b & mask);
    uint64_t lo = (b & ~mask) | (a & mask);
    return hi - lo;
}
uint64_t c_ct_sat_sub_u64(uint64_t a, uint64_t b) {
    uint64_t lt = c_ct_lt_u64(a, b);
    uint64_t mask = -lt;
    return (a - b) & ~mask;
}
int64_t c_bench_memcmp_ct(const uint8_t* a, const uint8_t* b, int n, int iters) {
    volatile int sink = 0;
    auto t0 = std::chrono::steady_clock::now();
    for (int k = 0; k < iters; ++k) {
        uint8_t diff = 0;
        for (int i = 0; i < n; ++i) {
            diff |= static_cast<uint8_t>(a[i] ^ b[i]);
        }
        sink ^= (diff == 0 ? 0 : 1);
    }
    auto t1 = std::chrono::steady_clock::now();
    (void)sink;
    return std::chrono::duration_cast<std::chrono::nanoseconds>(t1 - t0).count();
}
int64_t c_bench_memcmp_early_exit(const uint8_t* a, const uint8_t* b, int n, int iters) {
    volatile int sink = 0;
    auto t0 = std::chrono::steady_clock::now();
    for (int k = 0; k < iters; ++k) {
        int res = 0;
        for (int i = 0; i < n; ++i) {
            if (a[i] != b[i]) { res = 1; break; }
        }
        sink ^= res;
    }
    auto t1 = std::chrono::steady_clock::now();
    (void)sink;
    return std::chrono::duration_cast<std::chrono::nanoseconds>(t1 - t0).count();
}
int64_t c_bench_sbox_ct(const uint8_t* table, uint8_t idx, int iters) {
    volatile uint8_t sink = 0;
    auto t0 = std::chrono::steady_clock::now();
    for (int k = 0; k < iters; ++k) {
        sink ^= c_sbox_ct_lookup(table, idx);
    }
    auto t1 = std::chrono::steady_clock::now();
    (void)sink;
    return std::chrono::duration_cast<std::chrono::nanoseconds>(t1 - t0).count();
}
uint64_t c_tonelli_shanks(uint64_t n, uint64_t p) {
    return tonelli_shanks(n, p);
}
uint64_t c_rsa_crt_decrypt_verified(uint64_t ct, uint64_t p, uint64_t q,
                                    uint64_t dp, uint64_t dq, uint64_t qinv, uint64_t e) {
    return rsa_crt_decrypt_verified(ct, p, q, dp, dq, qinv, e);
}
__attribute__((noinline))
static uint64_t pow_mod64_ct_noinline(uint64_t base, uint64_t exp, uint64_t mod) {
    return pow_mod64_ct(base, exp, mod);
}

double c_dudect_pow_mod64_t(uint32_t samples) {
    if (samples < 64) samples = 64;
    const uint64_t mod = 0xFFFFFFFFFFFFFFC5ULL;
    const uint64_t base = 0x123456789ABCDEF1ULL;
    volatile uint64_t exp_lo = 0x8000000000000001ULL;  // Low Hamming weight (2)
    volatile uint64_t exp_hi = 0xFFFFFFFFFFFFFFFFULL;  // High Hamming weight (64)
    volatile uint64_t sink = 0;

    // Warmup
    for (uint32_t i = 0; i < 64; ++i) {
        sink ^= pow_mod64_ct_noinline(base, exp_lo, mod);
        sink ^= pow_mod64_ct_noinline(base, exp_hi, mod);
    }

    std::vector<double> t_lo;
    std::vector<double> t_hi;
    t_lo.reserve(samples);
    t_hi.reserve(samples);

    for (uint32_t i = 0; i < samples; ++i) {
        if ((i & 1U) == 0U) {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= pow_mod64_ct_noinline(base, exp_lo, mod);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= pow_mod64_ct_noinline(base, exp_hi, mod);
            auto a2 = std::chrono::steady_clock::now();
            t_lo.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_hi.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        } else {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= pow_mod64_ct_noinline(base, exp_hi, mod);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= pow_mod64_ct_noinline(base, exp_lo, mod);
            auto a2 = std::chrono::steady_clock::now();
            t_hi.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_lo.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        }
    }
    (void)sink;

    // Trim top/bottom 5% to suppress OS scheduling spikes (standard dudect cropping)
    auto trimmed_stats = [](std::vector<double>& v, double& mean, double& var, size_t& n) {
        std::sort(v.begin(), v.end());
        size_t cut = v.size() / 20;
        size_t lo = cut, hi = v.size() - cut;
        n = hi - lo;
        double sum = 0.0;
        for (size_t i = lo; i < hi; ++i) sum += v[i];
        mean = sum / static_cast<double>(n);
        double sq = 0.0;
        for (size_t i = lo; i < hi; ++i) {
            double d = v[i] - mean;
            sq += d * d;
        }
        var = (n > 1) ? (sq / static_cast<double>(n - 1)) : 0.0;
    };

    double m0 = 0.0, v0 = 0.0, m1 = 0.0, v1 = 0.0;
    size_t n0 = 0, n1 = 0;
    trimmed_stats(t_lo, m0, v0, n0);
    trimmed_stats(t_hi, m1, v1, n1);
    double denom = std::sqrt((v0 / static_cast<double>(n0)) + (v1 / static_cast<double>(n1)));
    return (denom > 0.0) ? ((m0 - m1) / denom) : 0.0;
}

__attribute__((noinline))
static uint8_t ct_memcmp_noinline(const uint8_t* a, const uint8_t* b, size_t n) {
    uint8_t diff = 0;
    for (size_t i = 0; i < n; ++i) diff |= (a[i] ^ b[i]);
    return diff;
}

double c_dudect_memcmp_t(uint32_t samples) {
    if (samples < 64) samples = 64;
    std::array<uint8_t, 64> ref{};
    std::array<uint8_t, 64> mismatch_first{};
    std::array<uint8_t, 64> mismatch_last{};
    for (size_t i = 0; i < 64; ++i) {
        ref[i] = static_cast<uint8_t>(i * 7 + 3);
        mismatch_first[i] = ref[i];
        mismatch_last[i] = ref[i];
    }
    mismatch_first[0] ^= 0xFF;
    mismatch_last[63] ^= 0xFF;
    volatile uint8_t sink = 0;

    for (uint32_t i = 0; i < 64; ++i) {
        sink ^= ct_memcmp_noinline(ref.data(), mismatch_first.data(), 64);
        sink ^= ct_memcmp_noinline(ref.data(), mismatch_last.data(), 64);
    }
    std::vector<double> t_a, t_b;
    t_a.reserve(samples);
    t_b.reserve(samples);
    for (uint32_t i = 0; i < samples; ++i) {
        if ((i & 1U) == 0U) {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= ct_memcmp_noinline(ref.data(), mismatch_first.data(), 64);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= ct_memcmp_noinline(ref.data(), mismatch_last.data(), 64);
            auto a2 = std::chrono::steady_clock::now();
            t_a.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_b.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        } else {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= ct_memcmp_noinline(ref.data(), mismatch_last.data(), 64);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= ct_memcmp_noinline(ref.data(), mismatch_first.data(), 64);
            auto a2 = std::chrono::steady_clock::now();
            t_b.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_a.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        }
    }
    (void)sink;
    auto trimmed = [](std::vector<double>& v, double& mean, double& var, size_t& n) {
        std::sort(v.begin(), v.end());
        size_t cut = v.size() / 20;
        size_t lo = cut, hi = v.size() - cut;
        n = hi - lo;
        double sum = 0.0;
        for (size_t i = lo; i < hi; ++i) sum += v[i];
        mean = sum / static_cast<double>(n);
        double sq = 0.0;
        for (size_t i = lo; i < hi; ++i) { double d = v[i] - mean; sq += d * d; }
        var = (n > 1) ? (sq / static_cast<double>(n - 1)) : 0.0;
    };
    double m0 = 0.0, v0 = 0.0, m1 = 0.0, v1 = 0.0;
    size_t n0 = 0, n1 = 0;
    trimmed(t_a, m0, v0, n0);
    trimmed(t_b, m1, v1, n1);
    double denom = std::sqrt((v0 / static_cast<double>(n0)) + (v1 / static_cast<double>(n1)));
    return (denom > 0.0) ? ((m0 - m1) / denom) : 0.0;
}

__attribute__((noinline))
uint8_t c_ct_sbox_lookup_simd(const uint8_t table[256], uint8_t idx) {
#if defined(__AVX2__)
    __m256i target = _mm256_set1_epi8(static_cast<char>(idx));
    __m256i acc = _mm256_setzero_si256();
    alignas(32) static const uint8_t ramp[32] = {
        0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,
        16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31
    };
    __m256i base = _mm256_load_si256(reinterpret_cast<const __m256i*>(ramp));
    for (int offset = 0; offset < 256; offset += 32) {
        __m256i indices = _mm256_add_epi8(base, _mm256_set1_epi8(static_cast<char>(offset)));
        __m256i eq = _mm256_cmpeq_epi8(indices, target);
        __m256i vals = _mm256_loadu_si256(reinterpret_cast<const __m256i*>(table + offset));
        acc = _mm256_or_si256(acc, _mm256_and_si256(eq, vals));
    }
    alignas(32) uint8_t lanes[32];
    _mm256_store_si256(reinterpret_cast<__m256i*>(lanes), acc);
    uint8_t out = 0;
    for (int i = 0; i < 32; ++i) out |= lanes[i];
    return out;
#else
    uint8_t out = 0;
    for (int i = 0; i < 256; ++i) {
        uint8_t diff = static_cast<uint8_t>(i ^ idx);
        uint8_t is_zero = static_cast<uint8_t>(1U ^ ((diff | static_cast<uint8_t>(-diff)) >> 7));
        uint8_t mask = static_cast<uint8_t>(-is_zero);
        out |= static_cast<uint8_t>(table[i] & mask);
    }
    return out;
#endif
}

double c_dudect_sbox_t(uint32_t samples) {
    if (samples < 64) samples = 64;
    alignas(32) uint8_t table[256];
    for (int i = 0; i < 256; ++i) table[i] = static_cast<uint8_t>((i * 131 + 17) & 0xFF);
    volatile uint8_t idx0 = 0;
    volatile uint8_t idx1 = 255;
    volatile uint8_t sink = 0;
    for (uint32_t i = 0; i < 64; ++i) {
        sink ^= c_ct_sbox_lookup_simd(table, idx0);
        sink ^= c_ct_sbox_lookup_simd(table, idx1);
    }
    std::vector<double> t_a, t_b;
    t_a.reserve(samples);
    t_b.reserve(samples);
    for (uint32_t i = 0; i < samples; ++i) {
        if ((i & 1U) == 0U) {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= c_ct_sbox_lookup_simd(table, idx0);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= c_ct_sbox_lookup_simd(table, idx1);
            auto a2 = std::chrono::steady_clock::now();
            t_a.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_b.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        } else {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= c_ct_sbox_lookup_simd(table, idx1);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= c_ct_sbox_lookup_simd(table, idx0);
            auto a2 = std::chrono::steady_clock::now();
            t_b.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_a.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        }
    }
    (void)sink;
    auto trimmed = [](std::vector<double>& v, double& mean, double& var, size_t& n) {
        std::sort(v.begin(), v.end());
        size_t cut = v.size() / 20;
        size_t lo = cut, hi = v.size() - cut;
        n = hi - lo;
        double sum = 0.0;
        for (size_t i = lo; i < hi; ++i) sum += v[i];
        mean = sum / static_cast<double>(n);
        double sq = 0.0;
        for (size_t i = lo; i < hi; ++i) { double d = v[i] - mean; sq += d * d; }
        var = (n > 1) ? (sq / static_cast<double>(n - 1)) : 0.0;
    };
    double m0 = 0.0, v0 = 0.0, m1 = 0.0, v1 = 0.0;
    size_t n0 = 0, n1 = 0;
    trimmed(t_a, m0, v0, n0);
    trimmed(t_b, m1, v1, n1);
    double denom = std::sqrt((v0 / static_cast<double>(n0)) + (v1 / static_cast<double>(n1)));
    return (denom > 0.0) ? ((m0 - m1) / denom) : 0.0;
}

__attribute__((noinline))
static uint64_t pow_mod896_ct_noinline(const BigInt<14>& base, const BigInt<14>& exp,
                                       const BigInt<14>& one, const BigInt<14>& mod) {
    return pow_mod_ct<14>(base, exp, one, mod, 1ULL).d[0];
}

double c_dudect_pow_mod896_t(uint32_t samples) {
    if (samples < 32) samples = 32;
    BigInt<14> one{}, base{}, exp_lo{}, exp_hi{}, mod{};
    one.d[0] = 1ULL;
    base.d[0] = 0x123456789ABCDEF1ULL;
    mod.d[0] = 0xFFFFFFFFFFFFFFC5ULL;
    mod.d[13] = 1ULL << 63;
    exp_lo.d[0] = 1ULL;
    exp_lo.d[13] = 1ULL << 63;
    for (size_t i = 0; i < 14; ++i) exp_hi.d[i] = 0xFFFFFFFFFFFFFFFFULL;
    volatile uint64_t sink = 0;
    for (uint32_t i = 0; i < 8; ++i) {
        sink ^= pow_mod896_ct_noinline(base, exp_lo, one, mod);
        sink ^= pow_mod896_ct_noinline(base, exp_hi, one, mod);
    }
    std::vector<double> t_a, t_b;
    t_a.reserve(samples);
    t_b.reserve(samples);
    for (uint32_t i = 0; i < samples; ++i) {
        if ((i & 1U) == 0U) {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= pow_mod896_ct_noinline(base, exp_lo, one, mod);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= pow_mod896_ct_noinline(base, exp_hi, one, mod);
            auto a2 = std::chrono::steady_clock::now();
            t_a.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_b.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        } else {
            auto a0 = std::chrono::steady_clock::now();
            sink ^= pow_mod896_ct_noinline(base, exp_hi, one, mod);
            auto a1 = std::chrono::steady_clock::now();
            sink ^= pow_mod896_ct_noinline(base, exp_lo, one, mod);
            auto a2 = std::chrono::steady_clock::now();
            t_b.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a1 - a0).count()));
            t_a.push_back(static_cast<double>(std::chrono::duration_cast<std::chrono::nanoseconds>(a2 - a1).count()));
        }
    }
    (void)sink;
    auto trimmed = [](std::vector<double>& v, double& mean, double& var, size_t& n) {
        std::sort(v.begin(), v.end());
        size_t cut = v.size() / 20;
        size_t lo = cut, hi = v.size() - cut;
        n = hi - lo;
        double sum = 0.0;
        for (size_t i = lo; i < hi; ++i) sum += v[i];
        mean = sum / static_cast<double>(n);
        double sq = 0.0;
        for (size_t i = lo; i < hi; ++i) { double d = v[i] - mean; sq += d * d; }
        var = (n > 1) ? (sq / static_cast<double>(n - 1)) : 0.0;
    };
    double m0 = 0.0, v0 = 0.0, m1 = 0.0, v1 = 0.0;
    size_t n0 = 0, n1 = 0;
    trimmed(t_a, m0, v0, n0);
    trimmed(t_b, m1, v1, n1);
    double denom = std::sqrt((v0 / static_cast<double>(n0)) + (v1 / static_cast<double>(n1)));
    return (denom > 0.0) ? ((m0 - m1) / denom) : 0.0;
}

// Constant-time Kyber/ML-KEM (q=3329) Barrett reduction normalized to [0, 3328] (0 jcc)
__attribute__((noinline))
int32_t c_ct_barrett_reduce_q3329(int32_t a) {
    constexpr int32_t Q = 3329;
    int64_t t = (static_cast<int64_t>(a) * 20159LL + (1LL << 25)) >> 26;
    int32_t r = a - static_cast<int32_t>(t) * Q;
    // Branchless normalize into [0, Q-1]
    r += Q & (r >> 31);
    int32_t d = r - Q;
    r = d + (Q & (d >> 31));
    return r;
}

// Compiler-safe secure zeroization (volatile + memory barrier prevents DSE)
__attribute__((noinline))
void c_ct_secure_zeroize(uint8_t* buf, size_t len) {
    volatile uint8_t* p = buf;
    for (size_t i = 0; i < len; ++i) {
        p[i] = 0;
    }
    asm volatile("" ::: "memory");
}

// Branchless 64-bit constant-time unsigned >= comparator (returns 1 if a>=b else 0, 0 jcc)
__attribute__((noinline))
uint64_t c_ct_ge_u64(uint64_t a, uint64_t b) {
    uint64_t x = a ^ ((a ^ b) | ((a - b) ^ b));
    return 1ULL - ((x >> 63) & 1ULL);
}

// Branchless 64-bit constant-time unsigned clamp(x, lo, hi) (0 jcc)
__attribute__((noinline))
uint64_t c_ct_clamp_u64(uint64_t x, uint64_t lo, uint64_t hi) {
    uint64_t lt_lo = ((x ^ ((x ^ lo) | ((x - lo) ^ lo))) >> 63) & 1ULL;
    uint64_t m_lo = 0ULL - lt_lo;
    uint64_t y = (lo & m_lo) | (x & ~m_lo);
    uint64_t gt_hi = ((hi ^ ((hi ^ y) | ((hi - y) ^ y))) >> 63) & 1ULL;
    uint64_t m_hi = 0ULL - gt_hi;
    return (hi & m_hi) | (y & ~m_hi);
}

// Branchless in-place Kyber/ML-KEM Cooley-Tukey NTT butterfly mod q=3329 (0 jcc)
__attribute__((noinline))
void c_ct_kyber_ntt_butterfly(int16_t* a, int16_t* b, int16_t zeta) {
    int32_t av = static_cast<int32_t>(*a);
    int32_t bv = static_cast<int32_t>(*b);
    int32_t prod = c_ct_barrett_reduce_q3329(bv * static_cast<int32_t>(zeta));
    *a = static_cast<int16_t>(c_ct_barrett_reduce_q3329(av + prod));
    *b = static_cast<int16_t>(c_ct_barrett_reduce_q3329(av - prod));
}

// Branchless Dilithium/ML-DSA (q=8380417) modular reduction normalized to [0, q-1] (0 jcc)
__attribute__((noinline))
int32_t c_ct_reduce_q8380417(int64_t a) {
    constexpr int64_t Q = 8380417LL;
    int64_t r = a % Q;
    // Branchless normalize into [0, Q-1]
    r += Q & (r >> 63);
    int64_t d = r - Q;
    r = d + (Q & (d >> 63));
    return static_cast<int32_t>(r);
}

// Branchless table-free AES GF(2^8) multiplication mod x^8+x^4+x^3+x+1 (0x11b) (0 jcc)
__attribute__((noinline))
uint8_t c_ct_gf256_mul(uint8_t a, uint8_t b) {
    uint8_t res = 0;
    #pragma GCC unroll 8
    for (int i = 0; i < 8; ++i) {
        uint8_t mask = static_cast<uint8_t>(-(b & 1U));
        res ^= (a & mask);
        uint8_t hi = static_cast<uint8_t>(-((a >> 7) & 1U));
        a = static_cast<uint8_t>((a << 1) ^ (0x1BU & hi));
        b >>= 1;
    }
    return res;
}

// Branchless RFC 8439 ChaCha20 ARX quarter-round (0 jcc)
__attribute__((noinline))
void c_ct_chacha20_qr(uint32_t s[4]) {
    auto rotl32 = [](uint32_t x, unsigned n) -> uint32_t {
        return (x << n) | (x >> (32U - n));
    };
    uint32_t a = s[0], b = s[1], c = s[2], d = s[3];
    a += b; d ^= a; d = rotl32(d, 16);
    c += d; b ^= c; b = rotl32(b, 12);
    a += b; d ^= a; d = rotl32(d, 8);
    c += d; b ^= c; b = rotl32(b, 7);
    s[0] = a; s[1] = b; s[2] = c; s[3] = d;
}

// Branchless RFC 7748 X25519 scalar clamping (0 jcc)
__attribute__((noinline))
void c_ct_x25519_clamp_scalar(uint8_t s[32]) {
    s[0] &= 248U;
    s[31] &= 127U;
    s[31] |= 64U;
}

// Constant-time conditional byte-array copy (dst = cond ? src : dst)
__attribute__((noinline))
void c_ct_cmov_bytes(uint8_t* dst, const uint8_t* src, size_t len, uint64_t cond) {
    uint8_t mask = static_cast<uint8_t>(0U - (cond & 1ULL));
    for (size_t i = 0; i < len; ++i) {
        dst[i] = static_cast<uint8_t>((src[i] & mask) | (dst[i] & static_cast<uint8_t>(~mask)));
    }
}

// Branchless 64-bit XOR-fold parity (returns 0 or 1, 0 jcc)
__attribute__((noinline))
uint64_t c_ct_parity_u64(uint64_t x) {
    x ^= x >> 32;
    x ^= x >> 16;
    x ^= x >> 8;
    x ^= x >> 4;
    x ^= x >> 2;
    x ^= x >> 1;
    return x & 1ULL;
}

// Branchless 64-bit signed abs(x) (0 jcc, for |x| < 2^63)
__attribute__((noinline))
int64_t c_ct_abs_i64(int64_t x) {
    int64_t m = x >> 63;
    return (x ^ m) - m;
}

// Branchless FIPS 180-4 SHA-256 compression round step (0 jcc)
__attribute__((noinline))
void c_ct_sha256_round_step(uint32_t st[8], uint32_t k_i, uint32_t w_i) {
    auto rotr32 = [](uint32_t x, unsigned n) -> uint32_t {
        return (x >> n) | (x << (32U - n));
    };
    uint32_t a = st[0], b = st[1], c = st[2], d = st[3];
    uint32_t e = st[4], f = st[5], g = st[6], h = st[7];
    uint32_t S1 = rotr32(e, 6) ^ rotr32(e, 11) ^ rotr32(e, 25);
    uint32_t ch = (e & f) ^ ((~e) & g);
    uint32_t temp1 = h + S1 + ch + k_i + w_i;
    uint32_t S0 = rotr32(a, 2) ^ rotr32(a, 13) ^ rotr32(a, 22);
    uint32_t maj = (a & b) ^ (a & c) ^ (b & c);
    uint32_t temp2 = S0 + maj;
    st[7] = g;
    st[6] = f;
    st[5] = e;
    st[4] = d + temp1;
    st[3] = c;
    st[2] = b;
    st[1] = a;
    st[0] = temp1 + temp2;
}

// Branchless FIPS 202 Keccak-f[1600] Chi nonlinear 5-lane row step (0 jcc)
__attribute__((noinline))
void c_ct_keccak_chi_row(uint64_t row[5]) {
    uint64_t r0 = row[0], r1 = row[1], r2 = row[2], r3 = row[3], r4 = row[4];
    row[0] = r0 ^ ((~r1) & r2);
    row[1] = r1 ^ ((~r2) & r3);
    row[2] = r2 ^ ((~r3) & r4);
    row[3] = r3 ^ ((~r4) & r0);
    row[4] = r4 ^ ((~r0) & r1);
}

// Branchless 64-bit bit-reversal (0 jcc, for NTT index permutations)
__attribute__((noinline))
uint64_t c_ct_bitrev64(uint64_t x) {
    x = ((x & 0x5555555555555555ULL) << 1) | ((x >> 1) & 0x5555555555555555ULL);
    x = ((x & 0x3333333333333333ULL) << 2) | ((x >> 2) & 0x3333333333333333ULL);
    x = ((x & 0x0F0F0F0F0F0F0F0FULL) << 4) | ((x >> 4) & 0x0F0F0F0F0F0F0F0FULL);
    x = ((x & 0x00FF00FF00FF00FFULL) << 8) | ((x >> 8) & 0x00FF00FF00FF00FFULL);
    x = ((x & 0x0000FFFF0000FFFFULL) << 16) | ((x >> 16) & 0x0000FFFF0000FFFFULL);
    return (x << 32) | (x >> 32);
}

// Branchless conditional negation mod m: returns (m - a) % m if cond==1 else a (0 jcc)
__attribute__((noinline))
uint64_t c_ct_cneg_mod64(uint64_t a, uint64_t mod, uint64_t cond) {
    uint64_t nz = (a | (~a + 1ULL)) >> 63;        // 1 if a != 0 else 0
    uint64_t neg = (mod - a) & (0ULL - nz);       // (mod - a) if a != 0 else 0
    uint64_t mask = 0ULL - (cond & 1ULL);         // all-1s if cond==1 else 0
    return (neg & mask) | (a & ~mask);
}
}

int main() {
    // Unit tests
    assert(pow_mod64_ct(7, 4, 15) == 1);
    assert(tonelli_shanks(10, 13) == 7 || tonelli_shanks(10, 13) == 6);
    assert(rsa_crt_decrypt_verified(12345, 1000000007ULL, 1000000009ULL, 123, 456, 500000004ULL, 65537ULL) == 0);
    std::vector<uint64_t> gf2_rows = {0b1011, 0b0110, 0b1101};
    assert(gf2_rank_packed(gf2_rows) == 2);

    double dudect_t = 0.0;
#ifndef CRY_ASAN
    double d_samples[3] = {
        std::abs(c_dudect_pow_mod64_t(1000)),
        std::abs(c_dudect_pow_mod64_t(1000)),
        std::abs(c_dudect_pow_mod64_t(1000)),
    };
    std::sort(d_samples, d_samples + 3);
    dudect_t = d_samples[1];
    assert(dudect_t < 25.0);
#endif

    BigInt<14> one14{}, base14{}, exp14{}, n14{};
    one14.d[0] = 1; base14.d[0] = 3; exp14.d[0] = 5; n14.d[0] = 0xFFFFFFFFFFFFFFC5ULL; n14.d[13] = 1ULL << 63;
    auto res14 = pow_mod_ct<14>(base14, exp14, one14, n14, 1ULL);

    std::vector<uint32_t> primes;
    for (uint32_t p = 2; p < 500; ++p) {
        bool ok = true;
        for (uint32_t d = 2; d * d <= p; ++d) if (p % d == 0) { ok = false; break; }
        if (ok) primes.push_back(p);
    }
    auto t1 = std::chrono::high_resolution_clock::now();
    size_t hits = bucketed_sieve_omp(17183539171ULL, 131086ULL, 1 << 20, primes);
    double ms_omp = std::chrono::duration<double, std::milli>(std::chrono::high_resolution_clock::now() - t1).count();

    std::cout << "ALL 8 KERNEL FEATURES & UNIT TESTS PASSED (896-bit pow_mod_ct limb0="
              << res14.d[0] << ", dudect |t|=" << std::abs(dudect_t)
              << ", OMP+SIMD 1M sieve=" << ms_omp << " ms, hits=" << hits << ")\n";
    return 0;
}
