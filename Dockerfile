FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    g++ make libfplll-dev libmpfr-dev libgmp-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt requirements-extras.txt ./
RUN pip install --no-cache-dir -r requirements.txt -r requirements-extras.txt && pip check

COPY . .
RUN make all

CMD ["python3", "challenges/run_all.py", "--fast", "--json"]
