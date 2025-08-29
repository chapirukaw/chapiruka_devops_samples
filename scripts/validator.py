import json
import subprocess
import sys
import os

TF_VARS_FILE = "terraform/terraform.tfvars.json"
REQUIRED_KEYS = ["region", "ami_id", "instance_type", "key_name", "private_key_path"]
SKIP_FLAG_FILE = "scripts/.skip_provisioning"

def load_tf_vars():
    if not os.path.exists(TF_VARS_FILE):
        print(f"[ERROR] Missing {TF_VARS_FILE}")
        sys.exit(1)
    with open(TF_VARS_FILE) as f:
        return json.load(f)

def validate_inputs(tf_vars):
    missing = [key for key in REQUIRED_KEYS if key not in tf_vars]
    if missing:
        print(f"[ERROR] Missing required keys: {missing}")
        sys.exit(1)
    print("[✓] Input validation passed.")

def check_existing_resources(vm_name="DevOps-EC2", region="us-east-1"):
    print(f"[INFO] Checking if VM '{vm_name}' exists in region '{region}'...")
    result = subprocess.run(
        ["aws", "ec2", "describe-instances", "--filters", f"Name=tag:Name,Values={vm_name}"],
        capture_output=True, text=True
    )
    if vm_name in result.stdout:
        print("[SKIP] VM already exists. Skipping provisioning.")
        with open(SKIP_FLAG_FILE, "w") as f:
            f.write("true")
        sys.exit(0)
    print("[✓] VM not found. Proceeding with provisioning.")

def main():
    tf_vars = load_tf_vars()
    validate_inputs(tf_vars)
    check_existing_resources()

if __name__ == "__main__":
    main()
