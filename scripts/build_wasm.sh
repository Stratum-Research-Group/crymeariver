#!/usr/bin/env bash
set -euo pipefail
# Compile Crymeariver C++20 scalar CT kernels to WebAssembly (requires Emscripten `emcc`).
mkdir -p wasm
emcc -O3 -std=c++20 crypto_kernels.cpp \
  -s WASM=1 \
  -s EXPORTED_FUNCTIONS='["_c_select_u64_ct","_c_ct_eq_u64","_c_ct_lt_u64","_c_ct_barrett_reduce_q3329","_c_ct_gf256_mul"]' \
  -s EXPORTED_RUNTIME_METHODS='["ccall","cwrap"]' \
  -o wasm/crypto_kernels.js
echo "[OK] Built wasm/crypto_kernels.js + wasm/crypto_kernels.wasm"
