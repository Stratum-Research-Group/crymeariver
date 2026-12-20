CXX = g++
CXXFLAGS = -O3 -march=native -std=c++20 -fopenmp -Wall -Wextra
SO_CXXFLAGS = -O3 -march=x86-64-v2 -std=c++20 -fopenmp -Wall -Wextra
NVCC ?= $(shell command -v nvcc || echo /usr/local/cuda/bin/nvcc)

.PHONY: all cuda test test-ci test-timing test-cuda full bench-gpu lint typecheck ci-local check-results verify-ct-asm test-sanitizers test-corpora fuzz-smoke bench-ct lean-check install-dev dashboard doctor clean

all: crypto_kernels libcrypto_kernels.so

crypto_kernels: crypto_kernels.cpp
	$(CXX) $(CXXFLAGS) $< -o $@

libcrypto_kernels.so: crypto_kernels.cpp
	$(CXX) $(SO_CXXFLAGS) -shared -fPIC $< -o $@

cuda: batch_modexp.cu c29_cayley_tensor_qubit.cu
	$(NVCC) -O3 batch_modexp.cu -o batch_modexp
	$(NVCC) -O3 c29_cayley_tensor_qubit.cu -o c29_cayley_tensor_qubit
	$(NVCC) -O3 -DC29_SHARED_LIB -Xcompiler -fPIC -shared c29_cayley_tensor_qubit.cu -o lib_c29_cuda.so

test: all
	./crypto_kernels
	python3 kernels_ctypes.py
	pytest -q tests/ --ignore=tests/test_registry_smoke.py -k "not hnp"
	python3 -c 'import importlib.util, subprocess, sys; par = ["-n", "4"] if importlib.util.find_spec("xdist") else []; rc1 = subprocess.call([sys.executable, "-m", "pytest", "-q", *par, "-m", "not timing_sensitive", "tests/test_registry_smoke.py"]); rc2 = subprocess.call([sys.executable, "-m", "pytest", "-q", "-m", "timing_sensitive", "tests/test_registry_smoke.py"]); raise SystemExit(rc1 or rc2)'

test-ci: all
	mkdir -p reports
	./crypto_kernels
	python3 kernels_ctypes.py
	python3 -m pytest -q tests/ --ignore=tests/test_registry_smoke.py -k "not hnp" --junitxml=reports/pytest-tests.xml
	python3 -c 'import importlib.util, subprocess, sys; par = ["-n", "4"] if importlib.util.find_spec("xdist") else []; raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", *par, "-m", "not timing_sensitive", "tests/test_registry_smoke.py", "--junitxml=reports/pytest-smoke.xml"]))'

test-timing: all
	mkdir -p reports
	python3 -m pytest -q -m "timing_sensitive" tests/test_registry_smoke.py --junitxml=reports/pytest-timing.xml

full: test
	python3 p384_hnp_challenge.py

bench-gpu: cuda
	./batch_modexp
	./c29_cayley_tensor_qubit
	python3 challenges/c683_cayley_tensor_qubit.py

test-cuda: cuda all
	./batch_modexp
	./c29_cayley_tensor_qubit
	python3 challenges/c683_cayley_tensor_qubit.py
	@echo "CUDA PARITY & THROUGHPUT GATE PASS"

lint:
	ruff check .

typecheck:
	mypy

ci-local: clean all test
	python3 challenges/run_all.py --fast --json --summary

check-results:
	python3 -c 'from pathlib import Path; from challenges._common import verify_results_freshness; rows = verify_results_freshness(Path("."), min_rows=1060); commits = sorted({str(r.get("commit")) for r in rows}); print(f"RESULTS.json OK ({len(rows)} rows, 0 FAIL, commits={commits})")'

verify-ct-asm: libcrypto_kernels.so
	python3 crymeariver_cli.py verify-ct-asm

dashboard:
	python3 crymeariver_cli.py build-dashboard

test-sanitizers: crypto_kernels.cpp
	$(CXX) -O1 -g -std=c++20 -DCRY_ASAN -fopenmp -fsanitize=address,undefined -fno-omit-frame-pointer -Wall -Wextra $< -o crypto_kernels_san
	./crypto_kernels_san
	rm -f crypto_kernels_san

fuzz-smoke: libcrypto_kernels.so tests/fuzz_kernels.cpp
	$(CXX) -O1 -g -std=c++20 -DFUZZ_STANDALONE -fsanitize=address,undefined -fno-omit-frame-pointer tests/fuzz_kernels.cpp libcrypto_kernels.so -Wl,-rpath,. -o fuzz_kernels_smoke
	./fuzz_kernels_smoke
	rm -f fuzz_kernels_smoke

test-corpora:
	python3 scripts/run_corpora.py --self-test

bench-ct: libcrypto_kernels.so
	python3 scripts/bench_ct_kernels.py

install-dev:
	pip install -e .

doctor:
	@echo "=== Crymeariver Environment ==="
	@python3 --version
	@$(CXX) --version | head -n 1
	@command -v sage >/dev/null && sage --version || echo "sage: not installed"
	@command -v nvcc >/dev/null && nvcc --version | tail -n 1 || echo "nvcc: not installed"

clean:
	rm -f crypto_kernels libcrypto_kernels.so batch_modexp c29_cayley_tensor_qubit lib_c29_cuda.so \
	      crymeariver_turbo_challenges crymeariver_turbo_sha1 nist_seed_bench nist_seed_bench_gpu

lean-check:
	! grep -rnE '\b(sorry|admit)\b|^\s*axiom\s' pqc_and_formal/*.lean
	@for f in pqc_and_formal/*.lean; do \
		if grep -qE '^import Mathlib' "$$f"; then \
			echo "Skipping Mathlib-dependent $$f"; \
		else \
			echo "Checking $$f..."; \
			lean "$$f" || exit 1; \
		fi; \
	done
