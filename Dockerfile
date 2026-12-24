# Stage 1: Build C++20/OpenMP kernels and verify branchless CT disassembly
FROM python:3.10-slim AS builder

RUN apt-get update && apt-get install -y --no-install-recommends \
    g++ make binutils libfplll-dev libmpfr-dev libgmp-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build
COPY requirements.txt requirements-extras.txt ./
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt -r requirements-extras.txt

COPY Makefile crypto_kernels.cpp crymeariver_cli.py ./
RUN make all && python3 crymeariver_cli.py verify-ct-asm

# Stage 2: Minimal runtime image
FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    binutils libgomp1 libfplll8 libmpfr6 libgmp10 \
    && rm -rf /var/lib/apt/lists/* || \
    (apt-get update && apt-get install -y --no-install-recommends binutils libgomp1 libfplll-dev libmpfr-dev libgmp-dev && rm -rf /var/lib/apt/lists/*)

WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/* && rm -rf /wheels

COPY . .
COPY --from=builder /build/crypto_kernels /build/libcrypto_kernels.so ./

# Timing challenges are excluded from container runs because a shared runner cannot measure cycles.
CMD ["python3", "challenges/run_all.py", "--fast", "--json", "--summary", "--jobs", "4", "--seed", "1337", "--skip-timing"]
