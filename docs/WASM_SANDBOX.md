# WebAssembly (WASM) In-Browser Sandbox & Rust `no_std` Parity

## 1. Compiling C++20 CT Kernels to WebAssembly
Install the [Emscripten SDK (`emcc`)](https://emscripten.org/) and run:

```bash
./scripts/build_wasm.sh
```

This produces `wasm/crypto_kernels.js` and `wasm/crypto_kernels.wasm`, exposing `c_select_u64_ct`, `c_ct_eq_u64`, `c_ct_lt_u64`, `c_ct_barrett_reduce_q3329`, and `c_ct_gf256_mul` directly in any browser tab.

## 2. Rust `no_std` Constant-Time Parity (`kernels_rust/`)
To build the `no_std` Rust CT shared library and verify `0` conditional jumps with Crymeariver's reusable `action.yml` or `objdump`:

```bash
cd kernels_rust && cargo build --release
objdump -d --disassemble=c_ct_gf256_mul target/release/libcrymeariver_ct_kernels.so
```
