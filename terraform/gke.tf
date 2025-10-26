locals {
  k8s_manifests = [
    for f in fileset("${path.module}/resources/k8s", "*.yaml") : {
      filename = f
      content = templatefile("${path.module}/resources/k8s/${f}", {
        allowed_ip           = var.allowed_ip
        image                = var.image
        db_host              = google_sql_database_instance.postgres_instance.private_ip_address
        db_name              = google_sql_database.fastapi_db.name
        db_user              = google_sql_user.db_user.name
        db_pass              = random_password.db_password.result
        google_cloud_project = var.project_id
        bq_dataset           = google_bigquery_dataset.api_logs.id
        bq_table             = google_bigquery_table.api_requests.id
      })
    }
  ]
}

resource "google_container_cluster" "gke" {
  depends_on = [google_compute_subnetwork.subnet]
  name       = "${var.project_id}-cluster"
  location   = var.region
  network    = google_compute_network.vpc.self_link
  subnetwork = google_compute_subnetwork.subnet.self_link

  node_locations = var.zones

  ip_allocation_policy {
    cluster_secondary_range_name  = google_compute_subnetwork.subnet.secondary_ip_range[0].range_name
    services_secondary_range_name = google_compute_subnetwork.subnet.secondary_ip_range[1].range_name
  }


  remove_default_node_pool = true
  initial_node_count       = 1

  networking_mode       = "VPC_NATIVE"
  enable_shielded_nodes = true
  release_channel {
    channel = "REGULAR"
  }

  addons_config {
    http_load_balancing {
      disabled = true
    }
    horizontal_pod_autoscaling {
      disabled = false
    }
    gcp_filestore_csi_driver_config {
      enabled = false
    }
  }
}

resource "google_container_node_pool" "nodes" {
  name     = "${var.project_id}-node-pool"
  cluster  = google_container_cluster.gke.name
  location = var.region

  node_config {
    machine_type = var.node_machine_type
    preemptible  = true
    oauth_scopes = ["https://www.googleapis.com/auth/cloud-platform"]
    tags         = ["gke-nodes"]
  }

  autoscaling {
    min_node_count = 0
    max_node_count = 2
  }

  management {
    auto_repair  = true
    auto_upgrade = true
  }
}

resource "kubernetes_manifest" "app_manifests" {
  depends_on = [google_container_cluster.gke, google_container_node_pool.nodes, google_compute_subnetwork.subnet]
  for_each = {
    for m in local.k8s_manifests : m.filename => yamldecode(m.content)
  }
  manifest = each.value
}
