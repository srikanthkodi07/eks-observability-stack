# Incident simulation — what to observe

1. Start the stack: `docker compose up -d`
2. Open Grafana (http://localhost:3000, admin / admin) and the
   "Service Health - Sample App" dashboard. Note the success ratio
   near 100% and low p95 latency.
3. Run `./scripts/simulate-incident.sh` (or
   `curl -X POST http://localhost:8000/fail` then generate traffic).
4. Within about a minute, Prometheus (`http://localhost:9090/alerts`)
   shows `HighErrorRate` firing, and the Grafana success-ratio panel
   drops.
5. Recover: `curl -X POST http://localhost:8000/recover`
6. Watch the alert resolve and the success ratio recover.

What this validates: metrics collection, recording rules, alert
evaluation, and the dashboard all agree about the same incident —
the core of the incident-detection workflow on the resume project.
