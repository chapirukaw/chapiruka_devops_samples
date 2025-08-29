# Chapiruka DevOps Samples

This repository showcases a full-stack DevOps orchestration pipeline using:

- **Terraform** for AWS EC2 provisioning
- **Ansible** for monitoring stack setup (Node Exporter, Prometheus, Grafana)
- **GitLab CI/CD** for automation
- **Python** for input validation and skip logic

## 🧱 Architecture Overview

1. **Terraform** provisions an EC2 instance with remote-exec bootstrapping.
2. **Ansible** installs monitoring tools and configures services.
3. **CI/CD** automates the flow across stages.
4. **Python** preflight script validates inputs and skips redundant provisioning.

## 📦 Folder Breakdown

- `terraform/`: Infrastructure provisioning
- `ansible/`: Configuration management
- `ci_cd/`: CI/CD pipeline logic
- `scripts/`: Preflight validation and skip logic

## 🔐 Security & Hygiene

All credentials and secrets are sanitized. Scripts are safe for public sharing and designed for educational and portfolio use.

## 🔗 How to Use

1. Clone the repo
2. Update `inventory.ini` with your EC2 public IP
3. Run the pipeline manually or via GitLab CI
