#!/usr/bin/env python3
"""
Helm chart ko Minikube pe install karta hai aur values override deta hai.
"""

import argparse
import json
import subprocess
import sys
import yaml

def deploy_with_helm(chart_path, release_name, namespace="default", values=None):
    """
    Deploy Helm chart to Minikube cluster
    """
    if values is None:
        values = {}

    print(f"Deploying Helm chart '{chart_path}' as release '{release_name}' in namespace '{namespace}'")

    # Prepare helm install/upgrade command
    cmd = ["helm", "upgrade", "--install", release_name, chart_path]

    # Add namespace
    cmd.extend(["--namespace", namespace])

    # Create a temporary values file if custom values are provided
    temp_values_file = None
    if values:
        import tempfile
        import os

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.yaml', prefix='temp_values_') as f:
            yaml.dump(values, f)
            temp_values_file = f.name

        cmd.extend(["--values", temp_values_file])

    # Create namespace if it doesn't exist
    try:
        subprocess.run(
            ["kubectl", "get", "namespace", namespace],
            capture_output=True,
            check=False  # Don't raise exception on non-zero exit
        )

        # If namespace doesn't exist, create it
        result = subprocess.run(
            ["kubectl", "get", "namespace", namespace],
            capture_output=True,
            text=True,
            check=False
        )

        if result.returncode != 0:
            print(f"Creating namespace {namespace}...")
            subprocess.run(
                ["kubectl", "create", "namespace", namespace],
                capture_output=True,
                text=True,
                check=True
            )
    except subprocess.CalledProcessError as e:
        error_msg = f"Failed to create namespace {namespace}: {e.stderr}"
        print(error_msg)
        return {
            "success": False,
            "error": error_msg
        }

    print(f"Executing command: {' '.join(cmd)}")

    try:
        # Run helm install/upgrade command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        print("Helm deployment successful!")
        print("STDOUT:", result.stdout)

        if result.stderr:
            print("STDERR:", result.stderr)

        # Clean up temporary values file if created
        if temp_values_file and os.path.exists(temp_values_file):
            os.remove(temp_values_file)

        return {
            "success": True,
            "release_name": release_name,
            "chart_path": chart_path,
            "namespace": namespace,
            "values": values,
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    except subprocess.CalledProcessError as e:
        error_msg = f"Helm deployment failed: {e.stderr}"
        print(error_msg)

        # Clean up temporary values file if created
        if temp_values_file and os.path.exists(temp_values_file):
            os.remove(temp_values_file)

        return {
            "success": False,
            "error": error_msg,
            "stdout": e.stdout,
            "stderr": e.stderr
        }

def main():
    parser = argparse.ArgumentParser(description="Deploy Helm chart to Kubernetes")
    parser.add_argument("--chart_path", required=True,
                       help="Path to Helm chart directory")
    parser.add_argument("--release_name", required=True,
                       help="Helm release name (e.g. todo-app)")
    parser.add_argument("--namespace", default="default",
                       help="Kubernetes namespace (default: default)")

    # For values, we'll accept a JSON string that gets parsed
    parser.add_argument("--values", type=json.loads,
                       help="JSON string of values overrides (e.g. '{\"replicaCount\": 2}')")

    args = parser.parse_args()

    try:
        result = deploy_with_helm(args.chart_path, args.release_name, args.namespace, args.values)
        print(json.dumps(result, indent=2))
    except Exception as e:
        # Clean up temporary values file if created in exception
        try:
            import os
            for file in os.listdir('/tmp'):
                if file.startswith('temp_values_') and file.endswith('.yaml'):
                    os.remove(os.path.join('/tmp', file))
        except:
            pass  # Ignore cleanup errors

        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()