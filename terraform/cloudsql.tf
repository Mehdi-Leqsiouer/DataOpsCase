resource "random_password" "db_password" {
  length  = 16
  special = true
}

resource "google_sql_database_instance" "postgres_instance" {
  name             = "fastapi-db"
  database_version = "POSTGRES_15"
  region           = var.region

  settings {
    tier = "db-f1-micro"
    ip_configuration {
      ipv4_enabled    = false
      private_network = google_compute_network.vpc.id
    }
  }

  deletion_protection = false
}

resource "google_sql_user" "db_user" {
  name     = "fastapi_user"
  instance = google_sql_database_instance.postgres_instance.name
  password = random_password.db_password.result
}

resource "google_sql_database" "fastapi_db" {
  name     = "fastapi_db"
  instance = google_sql_database_instance.postgres_instance.name
}
