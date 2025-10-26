resource "google_bigquery_dataset" "api_logs" {
  dataset_id  = "api_logs"
  location    = var.region
  description = "API request logs for billing"

  access {
    role          = "OWNER"
    user_by_email = google_service_account.api_sa.email
  }

  access {
    role          = "OWNER"
    special_group = "projectOwners"
  }

  access {
    role          = "READER"
    special_group = "projectReaders"
  }
}

resource "google_logging_project_sink" "api_post_logs_sink" {
  name        = "api-post-logs-to-bq"
  destination = "bigquery.googleapis.com/projects/${var.project_id}/datasets/${google_bigquery_dataset.api_logs.id}"
  filter      = <<EOT
  resource.type="k8s_container"
  resource.labels.container_name="hello"
  httpRequest.requestMethod="POST"
  EOT

  bigquery_options {
    use_partitioned_tables = true
  }
}
