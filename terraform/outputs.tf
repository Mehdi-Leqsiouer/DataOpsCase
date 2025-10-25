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
