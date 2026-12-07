#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cuda_runtime.h>
#include <iostream>
#include <vector>

#define CUDA_CHECK(call) do { \
    cudaError_t err__ = (call); \
    if (err__ != cudaSuccess) { \
        fprintf(stderr, "CUDA error at %s:%d: %s\n", __FILE__, __LINE__, cudaGetErrorString(err__)); \
        exit(1); \
    } \
} while (0)

// CUDA Batch 64-bit Constant-Time Modular Exponentiation Kernel
extern "C" __global__ void batch_pow_mod64_ct(const uint64_t* bases, const uint64_t* exps,
                                              const uint64_t* mods, uint64_t* out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx >= n) return;
    uint64_t base = bases[idx];
    uint64_t exp = exps[idx];
    uint64_t mod = mods[idx];
    uint64_t r0 = 1, r1 = base % mod;
    for (int i = 63; i >= 0; --i) {
        uint64_t bit = (exp >> i) & 1ULL;
        uint64_t mask = -bit;
        uint64_t t = mask & (r0 ^ r1);
        r0 ^= t; r1 ^= t;
        r1 = static_cast<uint64_t>((static_cast<unsigned __int128>(r0) * r1) % mod);
        r0 = static_cast<uint64_t>((static_cast<unsigned __int128>(r0) * r0) % mod);
        t = mask & (r0 ^ r1);
        r0 ^= t; r1 ^= t;
    }
    out[idx] = r0;
}

int main() {
    constexpr int N = 1 << 20;  // 1,048,576 parallel modexps
    std::vector<uint64_t> h_b(N), h_e(N, 65537ULL), h_m(N, 0xFFFFFFFFFFFFFFC5ULL), h_o(N);
    for (int i = 0; i < N; ++i) h_b[i] = 0x123456789ABCDEF0ULL + i;

    uint64_t *d_b, *d_e, *d_m, *d_o;
    CUDA_CHECK(cudaMalloc(&d_b, N * sizeof(uint64_t)));
    CUDA_CHECK(cudaMalloc(&d_e, N * sizeof(uint64_t)));
    CUDA_CHECK(cudaMalloc(&d_m, N * sizeof(uint64_t)));
    CUDA_CHECK(cudaMalloc(&d_o, N * sizeof(uint64_t)));
    CUDA_CHECK(cudaMemcpy(d_b, h_b.data(), N * sizeof(uint64_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_e, h_e.data(), N * sizeof(uint64_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_m, h_m.data(), N * sizeof(uint64_t), cudaMemcpyHostToDevice));

    cudaEvent_t ev0, ev1;
    CUDA_CHECK(cudaEventCreate(&ev0));
    CUDA_CHECK(cudaEventCreate(&ev1));
    CUDA_CHECK(cudaEventRecord(ev0));
    batch_pow_mod64_ct<<<(N + 255) / 256, 256>>>(d_b, d_e, d_m, d_o, N);
    CUDA_CHECK(cudaEventRecord(ev1));
    CUDA_CHECK(cudaEventSynchronize(ev1));
    float ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&ms, ev0, ev1));

    CUDA_CHECK(cudaMemcpy(h_o.data(), d_o, N * sizeof(uint64_t), cudaMemcpyDeviceToHost));
    std::cout << "CUDA Batch ModExp: " << N << " x 64-bit CT modexp in " << ms
              << " ms (cudaEvent GPU-only, out[0]=" << h_o[0] << ")\n";

    CUDA_CHECK(cudaEventDestroy(ev0));
    CUDA_CHECK(cudaEventDestroy(ev1));
    CUDA_CHECK(cudaFree(d_b)); CUDA_CHECK(cudaFree(d_e)); CUDA_CHECK(cudaFree(d_m)); CUDA_CHECK(cudaFree(d_o));
    return 0;
}
