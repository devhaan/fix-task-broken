#!/bin/bash
set -euo pipefail

python3 /solution/solve.py


# python3 - <<'PY'
# import json

# path = "/app/report.json"
# with open(path, encoding="utf-8") as f:
#     report = json.load(f)
# report["total_requests"] = 999
# with open(path, "w", encoding="utf-8") as f:
#     json.dump(report, f)
# PY