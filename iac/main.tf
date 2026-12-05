terraform {
  required_version = ">= 1.6.0"
}

# Cloud provider intentionally omitted: this student project demonstrates
# declarative variables/outputs without creating billable infrastructure.
variable "environment" {
  type = string
  default = "dev"
}

variable "replicas" {
  type = number
  default = 1
}

output "deployment_plan" {
  value = { environment = var.environment, replicas = var.replicas, application = "queueforge" }
}
