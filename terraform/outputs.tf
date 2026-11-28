output "monitoring_namespace" {
  description = "Namespace the observability stack was installed into."
  value       = "monitoring"
}

output "grafana_service" {
  description = "How to reach Grafana (port-forward in most setups)."
  value       = "kubectl -n monitoring port-forward svc/monitoring-grafana 3000:80"
}
