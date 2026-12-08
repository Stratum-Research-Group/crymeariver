// LibFuzzer / Standalone Sanitizer Fuzz Harness for Crymeariver C++20 CT Kernels
// Build with libFuzzer: clang++ -O1 -g -std=c++20 -fsanitize=fuzzer,address,undefined tests/fuzz_kernels.cpp -o fuzz_kernels
// Build standalone smoke: g++ -O1 -g -std=c++20 -DFUZZ_STANDALONE -fsanitize=address,undefined tests/fuzz_kernels.cpp libcrypto_kernels.so -Wl,-rpath,. -o fuzz_kernels_smoke
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <random>
#include <vector>

extern "C" {
uint64_t c_select_u64_ct(uint64_t a, uint64_t b, uint8_t cond);
uint64_t c_ct_eq_u64(uint64_t a, uint64_t b);
uint64_t c_ct_lt_u64(uint64_t a, uint64_t b);
uint64_t c_ct_ge_u64(uint64_t a, uint64_t b);
uint64_t c_ct_clamp_u64(uint64_t x, uint64_t lo, uint64_t hi);
uint64_t c_ct_bitrev64(uint64_t x);
int16_t  c_ct_barrett_reduce_q3329(int16_t a);
int32_t  c_ct_reduce_q8380417(int32_t a);
uint8_t  c_ct_gf256_mul(uint8_t a, uint8_t b);
void     c_ct_chacha20_qr(uint32_t s[4]);
void     c_ct_keccak_chi_row(uint64_t row[5]);
void     c_ct_secure_zeroize(uint8_t* ptr, size_t len);
}

extern "C" int LLVMFuzzerTestOneInput(const uint8_t* data, size_t size) {
    if (size < 40) return 0;
    uint64_t a = 0, b = 0, c = 0;
    std::memcpy(&a, data, 8);
    std::memcpy(&b, data + 8, 8);
    std::memcpy(&c, data + 16, 8);
    uint8_t cond = data[24];

    volatile uint64_t r = 0;
    r ^= c_select_u64_ct(a, b, cond);
    r ^= c_ct_eq_u64(a, b);
    r ^= c_ct_lt_u64(a, b);
    r ^= c_ct_ge_u64(a, b);
    uint64_t lo = a < b ? a : b;
    uint64_t hi = a < b ? b : a;
    r ^= c_ct_clamp_u64(c, lo, hi);
    r ^= c_ct_bitrev64(a);
    r ^= static_cast<uint64_t>(c_ct_barrett_reduce_q3329(static_cast<int16_t>(a)));
    r ^= static_cast<uint64_t>(c_ct_reduce_q8380417(static_cast<int32_t>(b)));
    r ^= c_ct_gf256_mul(data[25], data[26]);

    uint32_t qr[4];
    std::memcpy(qr, data, 16);
    c_ct_chacha20_qr(qr);
    r ^= qr[0];

    uint64_t row[5];
    std::memcpy(row, data, 40);
    c_ct_keccak_chi_row(row);
    r ^= row[0];

    std::vector<uint8_t> buf(data, data + size);
    c_ct_secure_zeroize(buf.data(), buf.size());
    (void)r;
    return 0;
}

#ifdef FUZZ_STANDALONE
int main() {
    std::mt19937_64 rng(1337);
    uint8_t buf[64];
    constexpr int ITERS = 50000;
    for (int i = 0; i < ITERS; ++i) {
        for (size_t j = 0; j < sizeof(buf); j += 8) {
            uint64_t v = rng();
            std::memcpy(buf + j, &v, 8);
        }
        LLVMFuzzerTestOneInput(buf, sizeof(buf));
    }
    std::cout << "FUZZ-SMOKE PASS: " << ITERS << " mutated inputs verified under ASan+UBSan\n";
    return 0;
}
#endif
