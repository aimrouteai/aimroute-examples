#!/usr/bin/env bash
# List model ids. The catalog is public: no API key needed.
set -euo pipefail

curl -sS https://api.aimroute.ai/v1/models \
  | python3 -c 'import json,sys; [print(m["id"]) for m in json.load(sys.stdin)["data"]]'
