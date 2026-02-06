#!/usr/bin/env python3
"""
Example workflow demonstrating the use of Docker and Kubernetes skills
"""

import json
import subprocess
import sys
from pathlib import Path

def run_skill(skill_name, params):
    """Helper function to run a skill and return the result"""
    cmd = [
        sys.executable,
        ".claude/skills/skills_executor.py",
        "execute",
        "--skill", skill_name,
        "--params", json.dumps(params)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error running skill {skill_name}: {result.stderr}")
        return None

    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        print(f"Could not parse result from skill {skill_name}")
        return None

def demo_workflow():
    """Demonstrate a complete Docker to Kubernetes deployment workflow"""
    print("🚀 Starting Docker to Kubernetes Deployment Workflow Demo")
    print("=" * 60)

    # Step 1: Generate Dockerfile for frontend
    print("\n📝 Step 1: Generating Dockerfile for frontend application...")
    dockerfile_result = run_skill("generate_dockerfile_with_gordon", {
        "app_type": "frontend"
    })

    if dockerfile_result and dockerfile_result.get("success"):
        print(f"✅ Dockerfile generated successfully: {dockerfile_result['dockerfile_path']}")
    else:
        print("❌ Failed to generate Dockerfile")
        return

    # Step 2: Build Docker image
    print("\n📦 Step 2: Building Docker image...")
    build_result = run_skill("build_and_tag_image", {
        "image_name": "todo-frontend:demo",
        "use_gordon": True
    })

    if build_result and build_result.get("success"):
        print(f"✅ Image built successfully: {build_result['image_name']}")
    else:
        print("❌ Failed to build Docker image")
        return

    # Step 3: Start Minikube cluster
    print("\n☸️  Step 3: Starting Minikube cluster...")
    cluster_result = run_skill("start_minikube_cluster", {
        "driver": "docker",
        "cpus": 2,
        "memory": "4g"
    })

    if cluster_result and cluster_result.get("success"):
        print("✅ Minikube cluster started successfully")
    else:
        print("⚠️  Could not start Minikube cluster (may already be running)")

    # Step 4: Generate Helm chart
    print("\n📊 Step 4: Generating Helm chart...")
    helm_result = run_skill("generate_helm_chart", {
        "component": "frontend",
        "image": "todo-frontend:demo",
        "replicas": 1,
        "service_type": "NodePort"
    })

    if helm_result and helm_result.get("success"):
        print(f"✅ Helm chart generated: {helm_result['chart_path']}")
    else:
        print("❌ Failed to generate Helm chart")
        return

    # Step 5: Deploy with Helm
    print("\n🚀 Step 5: Deploying with Helm...")
    deploy_result = run_skill("deploy_with_helm", {
        "chart_path": "charts/frontend-chart",
        "release_name": "todo-frontend-demo",
        "namespace": "default"
    })

    if deploy_result and deploy_result.get("success"):
        print(f"✅ Application deployed successfully as release: {deploy_result['release_name']}")
    else:
        print("❌ Failed to deploy application")
        return

    # Step 6: Check cluster health
    print("\n🔍 Step 6: Checking cluster health...")
    health_result = run_skill("check_cluster_health", {})

    if health_result and health_result.get("success"):
        health_status = health_result.get("overall_health", {})
        if health_status.get("healthy", False):
            print("✅ Cluster is healthy")
        else:
            print(f"⚠️  Cluster has issues: {health_status}")
    else:
        print("❌ Could not check cluster health")

    print("\n🎉 Deployment workflow completed!")
    print("=" * 60)
    print("\n💡 Next steps:")
    print("   - Access your application using: minikube service todo-frontend-demo")
    print("   - Check pod status: kubectl get pods")
    print("   - View application logs: kubectl logs -l app=todo-frontend-demo")

if __name__ == "__main__":
    demo_workflow()