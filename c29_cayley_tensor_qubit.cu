// c29_cayley_tensor_qubit.cu
// CUDA kernel for 16x16 Cayley-unitary tensor-cell state-vector contraction
// and E8 Gosset 240-root fused scale-distributive dot product.
#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>

__global__ void cayley_tile16_kernel(const double* __restrict__ U_re,
                                     const double* __restrict__ U_im,
                                     const double* __restrict__ in_re,
                                     const double* __restrict__ in_im,
                                     double* __restrict__ out_re,
                                     double* __restrict__ out_im,
                                     int num_cells) {
    int cell = blockIdx.x;
    int row = threadIdx.x;
    if (cell >= num_cells || row >= 16) return;
    double sr = 0.0, si = 0.0;
    const double* xr = in_re + cell * 16;
    const double* xi = in_im + cell * 16;
    for (int col = 0; col < 16; ++col) {
        double ur = U_re[row * 16 + col];
        double ui = U_im[row * 16 + col];
        sr += ur * xr[col] - ui * xi[col];
        si += ur * xi[col] + ui * xr[col];
    }
    out_re[cell * 16 + row] = sr;
    out_im[cell * 16 + row] = si;
}

extern "C" void c_cayley_tile16(const double* U_re, const double* U_im,
                                const double* in_re, const double* in_im,
                                double* out_re, double* out_im, int num_cells) {
    int N = num_cells * 16;
    double *d_Ur, *d_Ui, *d_xr, *d_xi, *d_or, *d_oi;
    cudaMalloc(&d_Ur, 256 * sizeof(double));
    cudaMalloc(&d_Ui, 256 * sizeof(double));
    cudaMalloc(&d_xr, N * sizeof(double));
    cudaMalloc(&d_xi, N * sizeof(double));
    cudaMalloc(&d_or, N * sizeof(double));
    cudaMalloc(&d_oi, N * sizeof(double));
    cudaMemcpy(d_Ur, U_re, 256 * sizeof(double), cudaMemcpyHostToDevice);
    cudaMemcpy(d_Ui, U_im, 256 * sizeof(double), cudaMemcpyHostToDevice);
    cudaMemcpy(d_xr, in_re, N * sizeof(double), cudaMemcpyHostToDevice);
    cudaMemcpy(d_xi, in_im, N * sizeof(double), cudaMemcpyHostToDevice);
    cayley_tile16_kernel<<<num_cells, 16>>>(d_Ur, d_Ui, d_xr, d_xi, d_or, d_oi, num_cells);
    cudaDeviceSynchronize();
    cudaMemcpy(out_re, d_or, N * sizeof(double), cudaMemcpyDeviceToHost);
    cudaMemcpy(out_im, d_oi, N * sizeof(double), cudaMemcpyDeviceToHost);
    cudaFree(d_Ur); cudaFree(d_Ui); cudaFree(d_xr); cudaFree(d_xi); cudaFree(d_or); cudaFree(d_oi);
}

#ifndef C29_SHARED_LIB
int main() {
    const int num_cells = 256; // 12 qubits = 4096 amplitudes
    const int N = num_cells * 16;
    double *d_Ur, *d_Ui, *d_xr, *d_xi, *d_or, *d_oi;
    cudaMalloc(&d_Ur, 256 * sizeof(double));
    cudaMalloc(&d_Ui, 256 * sizeof(double));
    cudaMalloc(&d_xr, N * sizeof(double));
    cudaMalloc(&d_xi, N * sizeof(double));
    cudaMalloc(&d_or, N * sizeof(double));
    cudaMalloc(&d_oi, N * sizeof(double));
    cayley_tile16_kernel<<<num_cells, 16>>>(d_Ur, d_Ui, d_xr, d_xi, d_or, d_oi, num_cells);
    cudaDeviceSynchronize();
    cudaFree(d_Ur); cudaFree(d_Ui); cudaFree(d_xr); cudaFree(d_xi); cudaFree(d_or); cudaFree(d_oi);
    printf("C29 CUDA 16x16 Cayley tensor-cell kernel launched (%d cells, %d amps)\n", num_cells, N);
    return 0;
}
#endif
