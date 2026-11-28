variable "aws_region" {
  description = "AWS region of the EKS cluster."
  type        = string
  default     = "us-east-1"
}

variable "cluster_name" {
  description = "Name of the existing EKS cluster."
  type        = string
}

variable "kube_prometheus_stack_version" {
  description = "kube-prometheus-stack Helm chart version."
  type        = string
  default     = "62.0.0"
}

variable "loki_stack_version" {
  description = "Loki stack Helm chart version."
  type        = string
  default     = "2.10.2"
}
