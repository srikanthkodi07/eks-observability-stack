# EKS Observability Stack

Prometheus + Grafana + Loki observability for Kubernetes, deployable to
an EKS cluster with Terraform + Helm — plus a **docker-compose local
demo** so the whole stack runs on a laptop with no AWS account, no
cluster, and no cost.

## What it demonstrates (mapped to my resume)

| Resume skill / experience | Where it shows up here |
|---|---|
| Prometheus / Grafana, Node Exporter, dashboards, alerting | `prometheus/`, `grafana/`, `helm-values/` |
| Simulated incident detection (resume project) | `scripts/simulate-incident.sh` + alert rules in `alerts/` |
| EKS clusters with Terraform (Wells Fargo) | `terraform/` — EKS-ready Helm releases via the Helm provider |
| CloudWatch / Azure Monitor / Cloud Monitoring dashboards | SLI/SLO thinking in `docs/sli-slo.md`, Grafana dashboards |
| Incident response, RCA | Alert runbook links in each alert; `docs/incident-simulation.md` |
| Docker, Kubernetes, Helm | `docker-compose.yml`, `helm-values/*.yaml` |

## Architecture

```
Local demo (docker-compose):
  sample-app (Flask, /metrics) -> Prometheus (scrape)
  node-exporter -> Prometheus
  Prometheus -> Grafana (dashboards) + Alertmanager (alerts)
  promtail -> Loki (logs) -> Grafana

EKS (Terraform + Helm):
  kube-prometheus-stack (Prometheus, Grafana, Alertmanager)
  + Loki stack, with the same dashboards and alert rules
```

## Prerequisites

Local demo: Docker + Docker Compose only.
EKS deploy: Terraform >= 1.5, `kubectl`, Helm, an existing EKS cluster
(or extend `terraform/` with a cluster module), AWS credentials.

## Quickstart — local demo (no AWS)

```bash
docker compose up -d
# Grafana:   http://localhost:3000  (admin / admin — change on first login)
# Prometheus: http://localhost:9090
# Sample app: http://localhost:8000/health
docker compose ps
./scripts/simulate-incident.sh   # spike the app's error rate, watch alerts fire
docker compose down
```

## Quickstart — EKS

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars   # cluster name, region
terraform init
terraform apply
kubectl -n monitoring get pods
```

The Helm values in `helm-values/` are the same ones used locally where
possible, so a dashboard you build locally behaves the same in EKS.

## Project structure

```
docker-compose.yml        Local Prometheus / Grafana / Loki / Node Exporter / sample app
prometheus/prometheus.yml Local scrape config
prometheus/rules/         Recording + alerting rules (YAML)
grafana/provisioning/     Datasources + dashboard provisioning
grafana/dashboards/       Dashboard JSON (service health, node, SLO)
helm-values/              kube-prometheus-stack + Loki values for EKS
terraform/                Helm releases onto an existing EKS cluster
scripts/simulate-incident.sh   Drives the sample app into a failure state
scripts/load-test.sh           Light synthetic load (curl loop)
docs/sli-slo.md           How the SLIs / SLOs were chosen
docs/incident-simulation.md    What to observe, step by step
sample-app/               Tiny Flask app exposing /metrics and a /fail switch
```

## SLI / SLO summary

See `docs/sli-slo.md` for the full reasoning. In short:

- **Availability SLI:** successful requests / total requests, 5-min window.
  SLO 99.9% over 30 days (demo alert fires much faster — see below).
- **Latency SLI:** proportion of requests < 300 ms. SLO 95%.
- **Alerting:** fast-burn alerts (page) for a 5-min error-rate spike,
  slow-burn alerts (ticket) for sustained degradation — the same
  multi-window pattern used in production SRE practice.

Demo alerts use short windows (1–5 min) on purpose, so you can see
them fire during the simulation instead of waiting hours.

## Scope note

This is a **portfolio demo**, built from scratch for learning and
demonstration. It is **not** production code from any former employer
(BNY Mellon, Wells Fargo, or Accenture), and it contains no employer
code, internal data, credentials, or secrets. Resource names, numbers,
and thresholds are illustrative defaults — tune them before any real use.

