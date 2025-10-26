output "vpc_name" {
  value = google_compute_network.vpc.name
}

output "subnet_name" {
  value = google_compute_subnetwork.subnet.name
}

output "cluster_name" {
  value = google_container_cluster.gke.name
}

output "node_pool_name" {
  value = google_container_node_pool.nodes.name
}

output "db_instance_name" {
  value = google_sql_database_instance.postgres_instance.name
}

output "db_private_ip" {
  value = google_sql_database_instance.postgres_instance.private_ip_address
}

output "db_password" {
  value     = random_password.db_password.result
  sensitive = true
}

output "bigquery_dataset" {
  value = google_bigquery_dataset.api_logs.dataset_id
}

output "bigquery_table" {
  value = google_bigquery_table.api_requests.table_id
}

output "service_account_email" {
  value = google_service_account.api_sa.email
}
