CXX = g++
CXXFLAGS = -O3 -march=native -std=c++20 -fopenmp -Wall -Wextra
NVCC = /opt/cuda/bin/nvcc

.PHONY: all cuda test full bench-gpu lint ci-local check-results sync-results clean

all: crypto_kernels libcrypto_kernels.so

crypto_kernels: crypto_kernels.cpp
	$(CXX) $(CXXFLAGS) $< -o $@

libcrypto_kernels.so: crypto_kernels.cpp
	$(CXX) $(CXXFLAGS) -shared -fPIC $< -o $@

cuda: batch_modexp.cu c29_cayley_tensor_qubit.cu
	$(NVCC) -O3 batch_modexp.cu -o batch_modexp
	$(NVCC) -O3 c29_cayley_tensor_qubit.cu -o c29_cayley_tensor_qubit
	$(NVCC) -O3 -DC29_SHARED_LIB -Xcompiler -fPIC -shared c29_cayley_tensor_qubit.cu -o lib_c29_cuda.so

test: all
	./crypto_kernels
	python3 kernels_ctypes.py
	pytest -q tests/ -k "not hnp"

full: test
	python3 p384_hnp_challenge.py

bench-gpu: cuda
	./batch_modexp
	./c29_cayley_tensor_qubit
	python3 challenges/c29_cayley_tensor_qubit.py

lint:
	ruff check .

ci-local: clean all test
	python3 challenges/run_all.py --fast --json --summary

check-results:
	python3 -c 'import json; d=json.load(open("RESULTS.json")); assert all("[FAIL]" not in r["output"] for r in d), "FAIL found in RESULTS.json"; print(f"RESULTS.json OK ({len(d)} rows, 0 FAIL)")'

sync-results:
	python3 -c 'import json, pathlib, re; rows=[{"script":m.group(1),"output":m.group(2)} for l in pathlib.Path("RESULTS.md").read_text().splitlines() if (m:=re.match(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|$$", l))]; pathlib.Path("RESULTS.json").write_text(json.dumps(rows, indent=2)+"\n"); print(f"Synced {len(rows)} rows to RESULTS.json")'
	$(MAKE) check-results

clean:
	rm -f crypto_kernels libcrypto_kernels.so batch_modexp c29_cayley_tensor_qubit lib_c29_cuda.so
