# SLI / SLO notes

These are demo SLOs for the sample app, chosen to be observable in
minutes rather than the 30-day windows used in production.

## Availability

- **SLI:** `job:http_requests_success_ratio:5m` — successful (2xx)
  requests divided by all requests, over a 5-minute window.
- **SLO:** 99.9% over 30 days in production; the demo alert fires at
  95% over 1 minute so the simulation is visible.
- **Why:** availability is what users feel first, and it is directly
  measurable from the load balancer / app metrics.

## Latency

- **SLI:** proportion of requests served in under 300 ms (p95).
- **SLO:** 95% of requests under 300 ms.
- **Why:** a service can be "up" and still unusable. Latency is the
  second signal in the demo dashboard.

## Alerting philosophy

- **Fast burn (page):** error ratio below 95% for 1 minute, or the
  service being down. Something is wrong right now.
- **Slow burn (ticket):** p95 latency above 300 ms for 2 minutes, or
  node CPU above 80% for 5 minutes. Something is degrading.
- Multi-window burn-rate alerting is the production pattern; the demo
  compresses the windows so you can watch it work.
