resource "google_container_cluster" "finsight_autopilot" {
  name             = "gke-finsight-auto"
  location         = "us-central1"
  enable_autopilot = true
  network          = "vpc-finsight"
  subnetwork       = "sub-finsight-us-central1"

  ip_allocation_policy {
    cluster_ipv4_cidr_block  = "/17"
    services_ipv4_cidr_block = "/22"
  }
}
