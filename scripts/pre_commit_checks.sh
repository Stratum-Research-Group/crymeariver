#!/usr/bin/env bash
set -euo pipefail

python3 scripts/generate_weaknesses_doc.py --check
python3 scripts/sync_stats.py --check
python3 scripts/lean_mutation_gate.py --json reports/lean_mutation_gate.json
