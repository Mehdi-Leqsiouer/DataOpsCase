variable "project_id" {
  description = "GCP Project ID"
  type        = string
}

variable "region" {
  description = "GCP Region"
  type        = string
  default     = "europe-west1"
}

variable "subnet_cidr" {
  description = "Primary subnet CIDR range"
  type        = string
  default     = "10.0.0.0/16"
}

variable "pods_cidr" {
  description = "CIDR range for Pods"
  type        = string
  default     = "10.1.0.0/16"
}

variable "services_cidr" {
  description = "CIDR range for Services"
  type        = string
  default     = "10.2.0.0/20"
}

variable "zones" {
  description = "List of zones in the region"
  type        = list(string)
  default     = ["europe-west1-b", "europe-west1-c", "europe-west1-d"]
}

variable "node_machine_type" {
  description = "Node machine type"
  type        = string
  default     = "e2-micro"
}

variable "allowed_ip" {
  description = "IP allowed to access the service"
  type        = string
  default     = "104.28.42.25"
}

variable "image" {
  description = "Docker image for FastAPI service"
  type        = string
}
