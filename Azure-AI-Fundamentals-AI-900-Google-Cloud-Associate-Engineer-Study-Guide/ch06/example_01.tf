provider "azurerm" {
  features {}
}

provider "google" {
  project = "finsight-gcp-prod"
  region  = "us-central1"
}

resource "azurerm_virtual_network" "az_vnet" {
  name                = "vnet-finsight-eastus"
  location            = "eastus"
  resource_group_name = "rg-finsight-ai"
  address_space       = ["10.10.0.0/16"]
}

resource "google_compute_network" "gcp_vpc" {
  name                    = "vpc-finsight-global"
  auto_create_subnetworks = false
}

resource "google_compute_subnetwork" "gcp_sub_central" {
  name          = "sub-finsight-central"
  ip_cidr_range = "10.20.0.0/20"
  region        = "us-central1"
  network       = google_compute_network.gcp_vpc.id
}
