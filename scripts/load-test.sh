#!/usr/bin/env bash
# Light synthetic load against the sample app (default: 60 requests).
set -euo pipefail
COUNT="${1:-60}"
for _ in $(seq 1 "$COUNT"); do
  curl -s -o /dev/null http://localhost:8000/ || true
done
echo "Sent $COUNT requests."
