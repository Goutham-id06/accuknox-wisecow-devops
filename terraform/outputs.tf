
# ==========================================
# VPC OUTPUTS
# ==========================================

output "vpc_id" {
  description = "ID of the Wisecow VPC"
  value       = aws_vpc.main.id
}


# ==========================================
# SUBNET OUTPUTS
# ==========================================

output "public_subnet_ids" {
  description = "IDs of public subnets"
  value = [
    aws_subnet.public_1.id,
    aws_subnet.public_2.id
  ]
}

output "private_subnet_ids" {
  description = "IDs of private subnets"
  value = [
    aws_subnet.private_1.id,
    aws_subnet.private_2.id
  ]
}


# ==========================================
# NAT GATEWAY OUTPUT
# ==========================================

output "nat_gateway_public_ip" {
  description = "Public IP address of NAT Gateway"
  value       = aws_eip.nat.public_ip
}


# ==========================================
# EKS OUTPUTS
# ==========================================

output "eks_cluster_name" {
  description = "Name of the EKS cluster"
  value       = aws_eks_cluster.main.name
}

output "eks_cluster_endpoint" {
  description = "EKS cluster API endpoint"
  value       = aws_eks_cluster.main.endpoint
}

output "eks_node_group_name" {
  description = "Name of the EKS managed node group"
  value       = aws_eks_node_group.main.node_group_name
}
