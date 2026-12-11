# Wisecow on Amazon EKS — DevOps Assessment

This repository packages the Wisecow shell application into a Docker image and deploys it to Amazon EKS using Terraform, Kubernetes manifests, and GitHub Actions.

## Architecture

- **Infrastructure:** Terraform provisions a VPC across two Availability Zones, public and private subnets, an Internet Gateway, a NAT Gateway, an Amazon EKS control plane, and a managed worker node group.
- **Application:** Docker builds the Wisecow image and pushes versioned (`<git-sha>`) and `latest` tags to Docker Hub.
- **Deployment:** Kubernetes Deployment (two replicas) and ClusterIP Service run the application on port 4499.
- **Ingress:** AWS Load Balancer Controller provisions an internet-facing Application Load Balancer from the Kubernetes Ingress.
- **TLS:** The Ingress requests HTTP-to-HTTPS redirection. For HTTPS to become active, an ISSUED ACM certificate in the same AWS Region must cover `goutham.shop` and `www.goutham.shop`. The controller can discover a matching certificate from the Ingress host names; DNS records must point both names to the ALB.

## Repository layout

```text
.
├── .github/workflows/
│   ├── terraform.yml
│   └── docker-k8s-cicd.yml
├── app/wisecow.sh
├── k8s/
│   ├── Deployment.yml
│   ├── service.yml
│   └── ingress.yml
├── terraform/
│   ├── main.tf
│   ├── provider.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── aws-load-balancer-controller-iam-policy.json
├── Dockerfile
└── README.md
```

## GitHub Actions secrets

Configure these repository Actions secrets (never commit their values):

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

The workflows use the configured AWS access keys. GitHub OIDC is not used.

## Workflow order

1. Run **Terraform Infrastructure** manually with the `plan` action and inspect the plan.
2. Apply infrastructure only when the Terraform state is correctly configured and the plan is confirmed to update the intended environment rather than recreate existing resources.
3. Run **Wisecow Docker and Kubernetes CI/CD**. The workflow builds, tests, and pushes the image, then deploys the SHA-tagged image to EKS.
4. Verify the AWS Load Balancer Controller is healthy, the Ingress has an ALB address, the target group is healthy, and HTTPS works before configuring DNS.

## Important Terraform state note

The Terraform workflow currently runs on GitHub-hosted runners. Local state on an ephemeral runner is not durable between workflow runs. Do not run `apply` or `destroy` until a durable remote backend or another verified state-recovery process is configured. Never apply an empty-state plan against an environment that already contains these resources.

## Application

The Wisecow server listens on TCP port 4499. The Kubernetes Service exposes port 80 internally and forwards traffic to container port 4499.
