
# ==========================================
# AWS CONFIGURATION
# ==========================================

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "ap-southeast-2"
}


# ==========================================
# VPC CONFIGURATION
# ==========================================

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}


# ==========================================
# AVAILABILITY ZONES
# ==========================================

variable "az_1" {
  description = "First availability zone"
  type        = string
  default     = "ap-southeast-2a"
}

variable "az_2" {
  description = "Second availability zone"
  type        = string
  default     = "ap-southeast-2b"
}


# ==========================================
# PUBLIC SUBNETS
# ==========================================

variable "public_subnet_1_cidr" {
  description = "CIDR for public subnet 1"
  type        = string
  default     = "10.0.1.0/24"
}

variable "public_subnet_2_cidr" {
  description = "CIDR for public subnet 2"
  type        = string
  default     = "10.0.2.0/24"
}


# ==========================================
# PRIVATE SUBNETS
# ==========================================

variable "private_subnet_1_cidr" {
  description = "CIDR for private subnet 1"
  type        = string
  default     = "10.0.11.0/24"
}

variable "private_subnet_2_cidr" {
  description = "CIDR for private subnet 2"
  type        = string
  default     = "10.0.12.0/24"
}


# ==========================================
# EKS CONFIGURATION
# ==========================================

variable "eks_cluster_name" {
  description = "Name of the EKS cluster"
  type        = string
  default     = "wisecow-eks"
}

variable "node_instance_type" {
  description = "EC2 instance type for EKS workers"
  type        = string
  default     = "c7i-flex.large"
}

variable "node_desired_size" {
  description = "Desired number of worker nodes"
  type        = number
  default     = 3
}

variable "node_min_size" {
  description = "Minimum number of worker nodes"
  type        = number
  default     = 2
}

variable "node_max_size" {
  description = "Maximum number of worker nodes"
  type        = number
  default     = 2
}
