# Wisecow on AWS EKS — DevOps Assignment

A containerized Wisecow application deployed to **Amazon EKS** using **Terraform**, **Docker**, **Kubernetes**, and **GitHub Actions**, and exposed publicly through an **AWS Application Load Balancer (ALB)** with HTTPS enabled using **AWS Certificate Manager (ACM)**.

**Live application:** https://goutham.shop  
**Alternate URL:** https://www.goutham.shop

---

## Project overview

This project automates the infrastructure and application delivery lifecycle:

1. Terraform provisions the AWS networking, EKS cluster, managed worker nodes, and an administration EC2 instance.
2. GitHub Actions builds and tests the Wisecow Docker image, then pushes versioned images to Docker Hub.
3. The deployment workflow connects to EKS and applies the Kubernetes Deployment, Service, and Ingress manifests.
4. AWS Load Balancer Controller provisions an internet-facing Application Load Balancer.
5. Route 53 directs the custom domain to the ALB, while ACM provides the TLS certificate. HTTP traffic is redirected to HTTPS.

## Architecture

```mermaid
flowchart TD
    U[User Browser] -->|HTTPS| R[Route 53 DNS]
    R --> A[AWS Application Load Balancer]
    A -->|HTTPS listener / ACM certificate| I[Kubernetes Ingress]
    I --> S[ClusterIP Service : 80]
    S --> P1[Wisecow Pod : 4499]
    S --> P2[Wisecow Pod : 4499]

    subgraph AWS
      subgraph VPC
        A
        subgraph Amazon EKS
          I
          S
          P1
          P2
        end
        N[Private worker subnets]
      end
    end

    G[GitHub Actions] -->|Build, test, push image| D[Docker Hub]
    G -->|Deploy manifests| I
    T[Terraform workflow] -->|Provision infrastructure| V[VPC and EKS]
```

## Technology stack

- **Cloud:** AWS
- **Infrastructure as Code:** Terraform
- **Containerization:** Docker
- **Container orchestration:** Amazon EKS and Kubernetes
- **Container registry:** Docker Hub
- **CI/CD:** GitHub Actions
- **Ingress and load balancing:** AWS Load Balancer Controller and Application Load Balancer
- **DNS:** Amazon Route 53
- **TLS:** AWS Certificate Manager (ACM)
- **Application:** Wisecow shell-based web server

## Repository structure

```text
.
├── .github/
│   └── workflows/
│       ├── terraform.yml
│       └── docker-k8s-cicd.yml
├── app/
│   └── wisecow.sh
├── k8s/
│   ├── Deployment.yml
│   ├── service.yml
│   └── ingress.yml
├── terraform/
│   ├── backend.tf
│   ├── main.tf
│   ├── outputs.tf
│   ├── provider.tf
│   └── aws-load-balancer-controller-iam-policy.json
├── ScreenShots/
├── Dockerfile
├── wisecow-test.sh
├── wisecow.sh
└── README.md
```

## Infrastructure provisioned with Terraform

The Terraform configuration provisions the following AWS resources:

- VPC with public and private subnets across two Availability Zones.
- Internet Gateway and NAT Gateway with route tables for public and private subnet routing.
- Amazon EKS cluster and managed node group (two worker nodes desired; scaling configuration supports up to three).
- EKS add-ons including VPC CNI, CoreDNS, kube-proxy, and the EKS Pod Identity Agent.
- IAM roles and policies for the EKS cluster, worker nodes, administration access, and AWS Load Balancer Controller.
- An administration EC2 instance with AWS CLI and kubectl access, using Systems Manager rather than inbound SSH.
- S3-backed Terraform state with encryption and state locking.

**AWS region:** `ap-southeast-2`  
**EKS cluster:** `wisecow-eks`

## Application deployment

The Wisecow container listens on port **4499**.

Kubernetes configuration:

- Deployment runs two application replicas.
- Pod anti-affinity spreads replicas across worker nodes.
- ClusterIP Service exposes port **80** internally and forwards traffic to container port **4499**.
- Ingress routes requests for `goutham.shop` and `www.goutham.shop` to the Service.
- The ALB uses IP target mode and redirects HTTP requests to HTTPS.

## CI/CD workflows

This repository uses two GitHub Actions workflows.

### 1. Terraform infrastructure — `.github/workflows/terraform.yml`

- Supports manual workflow dispatch for Terraform plan, apply, and destroy operations.
- Runs formatting, initialization, validation, and planning.
- Applies infrastructure when the apply action is selected.
- Uses GitHub Actions secrets for AWS credentials.

Run this workflow first when creating the infrastructure. Review the Terraform plan before applying changes. Use destroy only when you intentionally want to remove the infrastructure.

### 2. Wisecow Docker and Kubernetes CI/CD — `.github/workflows/docker-k8s-cicd.yml`

- Builds the Docker image.
- Runs a container-based application check.
- Pushes the image to Docker Hub with the commit SHA tag and `latest`.
- Configures kubectl access to the EKS cluster.
- Applies the Kubernetes Deployment, Service, and Ingress manifests.
- Waits for the deployment and ALB endpoint, then checks the HTTPS application response.

The workflow supports pushes to relevant application, Dockerfile, Kubernetes, and workflow paths, manual dispatch, and deployment after the infrastructure workflow succeeds.

## GitHub Actions secrets

Configure the following repository secrets before running the workflows. Use your own values; never commit credentials to the repository.

| Secret | Purpose |
|---|---|
| `AWS_ACCESS_KEY_ID` | AWS access key used by the workflows |
| `AWS_SECRET_ACCESS_KEY` | AWS secret access key |
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

## Run locally with Docker

Build the image from the repository root:

```bash
docker build -t wisecow:local .
```

Run the container:

```bash
docker run --rm -p 4499:4499 wisecow:local
```

Open:

```text
http://localhost:4499
```

## Access the deployed application

- https://goutham.shop
- https://www.goutham.shop

Both hostnames are configured to reach the application through the ALB. The ACM certificate covers both names, and HTTP is redirected to HTTPS.

## Evidence and screenshots

The `ScreenShots/` directory contains the implementation evidence, including local application testing, Docker image build and container execution, Docker Hub, GitHub Actions, Terraform infrastructure, EKS, worker nodes, running pods, ACM, and HTTPS browser output.

Browse the [ScreenShots folder](./ScreenShots/) to view the captured evidence.

## Cleanup

If you no longer need the environment, review the Terraform destroy plan carefully before running the destroy action. Confirm that you understand which AWS resources and associated costs will be removed. Back up anything you need first.


## Problem Statement 2 — Python automation scripts

Two objectives from the scripting task are implemented in the `scripts/` directory using Python's standard library.

### 1. Linux system health monitoring

File: `scripts/system_health.py`

Checks:
- CPU usage (sampled over a configurable interval)
- Memory usage
- Disk usage for a selected filesystem path
- Number of running processes

The script compares each metric against configurable thresholds, prints a report, and raises alerts when a threshold is exceeded. Results are also written to `system_health.log` by default.

Run on a Linux host with Python 3:

```bash
python3 scripts/system_health.py
```

Example with custom thresholds:

```bash
python3 scripts/system_health.py --cpu-threshold 75 --memory-threshold 80 --disk-threshold 85 --process-threshold 300
```

### 2. Application health checker

File: `scripts/application_health.py`

Sends an HTTP request and checks the returned status code. It reports the application as **UP** when the expected status code is returned (HTTP 200 by default), or **DOWN** when the request fails, times out, returns a different status, or optional expected response text is missing. The result is also written to `application_health.log` by default.

Check the deployed Wisecow application:

```bash
python3 scripts/application_health.py https://goutham.shop
```

Check both the HTTP status and expected response content:

```bash
python3 scripts/application_health.py https://goutham.shop --expect-text "<pre>"
```

Use `--expected-status` and `--timeout` to customize the expected HTTP status and request timeout. Both scripts return exit code `0` on success, `1` when a monitored threshold is breached or the application is down, and `2` for a system-monitoring execution error.

---

**Note:** This repository is an implementation of a DevOps deployment assignment and a hands-on AWS learning project. Review IAM permissions, network exposure, secrets handling, and operational requirements before adapting it for production workloads.
