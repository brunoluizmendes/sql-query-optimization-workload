provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_storage_bucket" "artifacts" {
  name          = "${var.project_id}-${var.environment}-sql-opt-artifacts"
  location      = var.region
  force_destroy = true
}

resource "google_bigquery_dataset" "ops" {
  dataset_id = "sql_tuning_ops_${var.environment}"
  location   = var.region
}

resource "google_bigquery_dataset" "analytics" {
  dataset_id = "sql_tuning_${var.environment}"
  location   = var.region
}

resource "google_cloud_scheduler_job" "daily" {
  name        = "sql-workload-${var.environment}"
  description = "Daily SQL workload telemetry refresh"
  schedule    = "0 6 * * *"
  time_zone   = "UTC"
  pubsub_target {
    topic_name = "projects/${var.project_id}/topics/sql-workload"
    data       = base64encode("{\"job\": \"sql-workload\"}")
  }
}
