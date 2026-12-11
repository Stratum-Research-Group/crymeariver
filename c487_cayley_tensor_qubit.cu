// c29_cayley_tensor_qubit.cu
// CUDA kernel for 16x16 shared-memory Cayley-unitary tensor-cell contraction
// and warp-shuffle (__shfl_down_sync) device-side Grover diffusion.
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>

#define CUDA_CHECK(call) do { \
    cudaError_t err__ = (call); \
    if (err__ != cudaSuccess) { \
        fprintf(stderr, "CUDA error at %s:%d: %s\n", __FILE__, __LINE__, cudaGetErrorString(err__)); \
        exit(1); \
    } \
} while (0)

__global__ void cayley_tile16_kernel(const double* __restrict__ U_re,
                                     const double* __restrict__ U_im,
                                     const double* __restrict__ in_re,
                                     const double* __restrict__ in_im,
                                     double* __restrict__ out_re,
                                     double* __restrict__ out_im,
                                     int num_cells) {
    __shared__ double s_Ur[16][16];
    __shared__ double s_Ui[16][16];
    int cell = blockIdx.x;
    int row = threadIdx.x;
    if (cell >= num_cells || row >= 16) return;
    // Collaboratively load 16x16 Cayley unitary tile into shared memory
    for (int col = 0; col < 16; ++col) {
        s_Ur[row][col] = U_re[row * 16 + col];
        s_Ui[row][col] = U_im[row * 16 + col];
    }
    __syncthreads();

    double sr = 0.0, si = 0.0;
    const double* xr = in_re + cell * 16;
    const double* xi = in_im + cell * 16;
    for (int col = 0; col < 16; ++col) {
        double ur = s_Ur[row][col];
        double ui = s_Ui[row][col];
        sr += ur * xr[col] - ui * xi[col];
        si += ur * xi[col] + ui * xr[col];
    }
    out_re[cell * 16 + row] = sr;
    out_im[cell * 16 + row] = si;
}

__device__ __forceinline__ double warp_reduce_sum(double val) {
    for (int offset = 16; offset > 0; offset >>= 1) {
        val += __shfl_down_sync(0xffffffff, val, offset);
    }
    return val;
}

__global__ void grover_oracle_sum_kernel(double* psi, int N, int target, double* d_sum) {
    __shared__ double warp_sums[8];
    int tid = threadIdx.x;
    int idx = blockIdx.x * blockDim.x + tid;
    double v = 0.0;
    if (idx < N) {
        if (idx == target) psi[idx] = -psi[idx];
        v = psi[idx];
    }
    v = warp_reduce_sum(v);
    int lane = tid & 31;
    int warp_id = tid >> 5;
    if (lane == 0) warp_sums[warp_id] = v;
    __syncthreads();
    if (warp_id == 0) {
        double bsum = (lane < 8) ? warp_sums[lane] : 0.0;
        bsum = warp_reduce_sum(bsum);
        if (lane == 0) atomicAdd(d_sum, bsum);
    }
}

__global__ void grover_diffuse_kernel(double* psi, int N, const double* d_sum) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < N) {
        double mean = (*d_sum) / (double)N;
        psi[idx] = 2.0 * mean - psi[idx];
    }
}

extern "C" void c_grover_run(double* h_psi, int N, int target, int iters) {
    cudaStream_t stream;
    CUDA_CHECK(cudaStreamCreate(&stream));
    double *d_psi, *d_sum;
    CUDA_CHECK(cudaMalloc(&d_psi, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_sum, sizeof(double)));
    CUDA_CHECK(cudaMemcpyAsync(d_psi, h_psi, N * sizeof(double), cudaMemcpyHostToDevice, stream));
    int threads = 256;
    int blocks = (N + threads - 1) / threads;
    for (int it = 0; it < iters; ++it) {
        CUDA_CHECK(cudaMemsetAsync(d_sum, 0, sizeof(double), stream));
        grover_oracle_sum_kernel<<<blocks, threads, 0, stream>>>(d_psi, N, target, d_sum);
        grover_diffuse_kernel<<<blocks, threads, 0, stream>>>(d_psi, N, d_sum);
    }
    CUDA_CHECK(cudaMemcpyAsync(h_psi, d_psi, N * sizeof(double), cudaMemcpyDeviceToHost, stream));
    CUDA_CHECK(cudaStreamSynchronize(stream));
    CUDA_CHECK(cudaFree(d_psi));
    CUDA_CHECK(cudaFree(d_sum));
    CUDA_CHECK(cudaStreamDestroy(stream));
}

extern "C" void c_cayley_tile16(const double* U_re, const double* U_im,
                                const double* in_re, const double* in_im,
                                double* out_re, double* out_im, int num_cells) {
    cudaStream_t stream;
    CUDA_CHECK(cudaStreamCreate(&stream));
    int N = num_cells * 16;
    double *d_Ur, *d_Ui, *d_xr, *d_xi, *d_or, *d_oi;
    CUDA_CHECK(cudaMalloc(&d_Ur, 256 * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_Ui, 256 * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_xr, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_xi, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_or, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_oi, N * sizeof(double)));
    CUDA_CHECK(cudaMemcpyAsync(d_Ur, U_re, 256 * sizeof(double), cudaMemcpyHostToDevice, stream));
    CUDA_CHECK(cudaMemcpyAsync(d_Ui, U_im, 256 * sizeof(double), cudaMemcpyHostToDevice, stream));
    CUDA_CHECK(cudaMemcpyAsync(d_xr, in_re, N * sizeof(double), cudaMemcpyHostToDevice, stream));
    CUDA_CHECK(cudaMemcpyAsync(d_xi, in_im, N * sizeof(double), cudaMemcpyHostToDevice, stream));
    cayley_tile16_kernel<<<num_cells, 16, 0, stream>>>(d_Ur, d_Ui, d_xr, d_xi, d_or, d_oi, num_cells);
    CUDA_CHECK(cudaMemcpyAsync(out_re, d_or, N * sizeof(double), cudaMemcpyDeviceToHost, stream));
    CUDA_CHECK(cudaMemcpyAsync(out_im, d_oi, N * sizeof(double), cudaMemcpyDeviceToHost, stream));
    CUDA_CHECK(cudaStreamSynchronize(stream));
    CUDA_CHECK(cudaFree(d_Ur)); CUDA_CHECK(cudaFree(d_Ui));
    CUDA_CHECK(cudaFree(d_xr)); CUDA_CHECK(cudaFree(d_xi));
    CUDA_CHECK(cudaFree(d_or)); CUDA_CHECK(cudaFree(d_oi));
    CUDA_CHECK(cudaStreamDestroy(stream));
}

#ifndef C29_SHARED_LIB
int main() {
    const int num_cells = 256;
    const int N = num_cells * 16;
    double *d_Ur, *d_Ui, *d_xr, *d_xi, *d_or, *d_oi;
    CUDA_CHECK(cudaMalloc(&d_Ur, 256 * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_Ui, 256 * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_xr, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_xi, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_or, N * sizeof(double)));
    CUDA_CHECK(cudaMalloc(&d_oi, N * sizeof(double)));
    cayley_tile16_kernel<<<num_cells, 16>>>(d_Ur, d_Ui, d_xr, d_xi, d_or, d_oi, num_cells);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaFree(d_Ur)); CUDA_CHECK(cudaFree(d_Ui));
    CUDA_CHECK(cudaFree(d_xr)); CUDA_CHECK(cudaFree(d_xi));
    CUDA_CHECK(cudaFree(d_or)); CUDA_CHECK(cudaFree(d_oi));
    printf("C29 CUDA 16x16 shared-mem Cayley kernel launched (%d cells, %d amps)\n", num_cells, N);
    return 0;
}
#endif
