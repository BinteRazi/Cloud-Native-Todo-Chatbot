#!/usr/bin/env python3
"""
Minikube cluster start karta hai agar already nahi chal raha. Driver aur resources suggest karta hai.
"""

import argparse
import json
import subprocess
import sys

def check_minikube_status():
    """Check if minikube cluster is running"""
    try:
        result = subprocess.run(
            ["minikube", "status"],
            capture_output=True,
            text=True,
            check=False  # Don't raise exception on non-zero exit
        )

        # Check if minikube is running
        if "Running" in result.stdout:
            return True
        else:
            return False
    except FileNotFoundError:
        print("Minikube is not installed or not in PATH")
        return False

def start_minikube_cluster(driver="docker", cpus=4, memory="8g"):
    """Start minikube cluster with specified configuration"""

    print(f"Starting Minikube cluster with driver={driver}, cpus={cpus}, memory={memory}")

    # Check if cluster is already running
    if check_minikube_status():
        print("Minikube cluster is already running")
        return {
            "success": True,
            "message": "Minikube cluster is already running",
            "driver": driver,
            "cpus": cpus,
            "memory": memory
        }

    # Prepare minikube start command
    cmd = ["minikube", "start"]

    # Add driver if specified
    if driver:
        cmd.extend(["--driver", driver])

    # Add CPU and memory settings
    cmd.extend([f"--cpus={cpus}", f"--memory={memory}"])

    print(f"Executing command: {' '.join(cmd)}")

    try:
        # Start minikube cluster
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        print("Minikube cluster started successfully!")
        print("STDOUT:", result.stdout)

        if result.stderr:
            print("STDERR:", result.stderr)

        return {
            "success": True,
            "message": "Minikube cluster started successfully",
            "driver": driver,
            "cpus": cpus,
            "memory": memory,
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    except subprocess.CalledProcessError as e:
        error_msg = f"Failed to start minikube cluster: {e.stderr}"
        print(error_msg)

        return {
            "success": False,
            "error": error_msg,
            "stdout": e.stdout,
            "stderr": e.stderr
        }

def main():
    parser = argparse.ArgumentParser(description="Start Minikube cluster")
    parser.add_argument("--driver", choices=["docker", "hyperv", "virtualbox"], default="docker",
                       help="Minikube driver (default: docker)")
    parser.add_argument("--cpus", type=int, default=4,
                       help="CPU cores (default: 4)")
    parser.add_argument("--memory", default="8g",
                       help="Memory (default: 8g)")

    args = parser.parse_args()

    try:
        result = start_minikube_cluster(args.driver, args.cpus, args.memory)
        print(json.dumps(result, indent=2))
    except Exception as e:
        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()