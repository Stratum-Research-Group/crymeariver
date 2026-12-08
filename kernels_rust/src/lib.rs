#![no_std]
//! Crymeariver Rust `no_std` branchless constant-time kernels (parity with `crypto_kernels.cpp`).
//! Build shared library: `cargo build --release` -> `target/release/libcrymeariver_ct_kernels.so`
//! Verify 0 conditional jumps: `objdump -d --disassemble=c_select_u64_ct target/release/libcrymeariver_ct_kernels.so`

use core::hint::black_box;

#[inline(never)]
#[no_mangle]
pub extern "C" fn c_select_u64_ct(a: u64, b: u64, cond: u8) -> u64 {
    let m = 0u64.wrapping_sub((black_box(cond) & 1) as u64);
    (a & !m) | (b & m)
}

#[inline(never)]
#[no_mangle]
pub extern "C" fn c_ct_eq_u64(a: u64, b: u64) -> u64 {
    let x = black_box(a ^ b);
    let nz = (x | x.wrapping_neg()) >> 63;
    nz ^ 1
}

#[inline(never)]
#[no_mangle]
pub extern "C" fn c_ct_lt_u64(a: u64, b: u64) -> u64 {
    let a = black_box(a);
    let b = black_box(b);
    let diff = a.wrapping_sub(b);
    ((a ^ b) & (b ^ diff) ^ diff) >> 63
}

#[inline(never)]
#[no_mangle]
pub extern "C" fn c_ct_ge_u64(a: u64, b: u64) -> u64 {
    c_ct_lt_u64(a, b) ^ 1
}

#[inline(never)]
#[no_mangle]
pub extern "C" fn c_ct_barrett_reduce_q3329(a: i16) -> i16 {
    let a = black_box(a) as i32;
    let v: i32 = 20159; // round(2^26 / 3329)
    let t = (v.wrapping_mul(a).wrapping_add(1 << 25)) >> 26;
    (a - t * 3329) as i16
}

#[inline(never)]
#[no_mangle]
pub extern "C" fn c_ct_gf256_mul(mut a: u8, mut b: u8) -> u8 {
    let mut p: u8 = 0;
    let mut i = 0;
    while i < 8 {
        let mask = 0u8.wrapping_sub(black_box(b) & 1);
        p ^= a & mask;
        let hi = 0u8.wrapping_sub(a >> 7);
        a = (a << 1) ^ (0x1b & hi);
        b >>= 1;
        i += 1;
    }
    p
}
