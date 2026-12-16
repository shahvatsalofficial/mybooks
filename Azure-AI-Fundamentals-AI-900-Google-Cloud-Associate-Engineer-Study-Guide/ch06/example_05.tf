output "azure_vnet_id" {
  value = azurerm_virtual_network.az_vnet.id
}
output "gcp_subnet_self_link" {
  value = google_compute_subnetwork.gcp_sub_central.self_link
}
