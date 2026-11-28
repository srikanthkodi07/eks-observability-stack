#!/usr/bin/env bash
# Simulate an incident: turn the sample app's failure mode on, generate
# traffic, and let the HighErrorRate alert fire (about 1-2 minutes).
# Recover with: curl -X POST http://localhost:8000/recover
set -euo pipefail

echo "Turning failure mode ON..."
curl -s -X POST http://localhost:8000/fail
echo
echo "Generating traffic for 90 seconds (watch Grafana / Prometheus)..."
for _ in $(seq 1 90); do
  curl -s -o /dev/null http://localhost:8000/ || true
  sleep 1
done
echo "Done. Check Prometheus alerts: http://localhost:9090/alerts"
echo "Recover with: curl -X POST http://localhost:8000/recover"
