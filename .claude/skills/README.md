# Docker and Kubernetes Skills

This directory contains a collection of skills for managing Docker and Kubernetes deployments. These skills automate common tasks for containerizing applications and deploying them to Kubernetes clusters.

## Skills Overview

### 1. generate_dockerfile_with_gordon
Generates Dockerfile for frontend or backend applications using Gordon AI agent.

**Parameters:**
- `app_type`: "frontend" or "backend"
- `base_image`: Optional base image suggestion (default auto-detect)
- `additional_flags`: Extra build flags

### 2. build_and_tag_image
Builds Docker image and tags it locally.

**Parameters:**
- `dockerfile_path`: Path to Dockerfile (default: ./Dockerfile)
- `context_path`: Build context directory (default: .)
- `image_name`: Final image name:tag (e.g. todo-frontend:local)
- `use_gordon`: Use Gordon for build (default: true)

### 3. start_minikube_cluster
Starts Minikube cluster with specified configuration.

**Parameters:**
- `driver`: "docker", "hyperv", or "virtualbox" (default: docker)
- `cpus`: Number of CPU cores (default: 4)
- `memory`: Memory allocation (e.g. "8g", default: "8g")

### 4. generate_helm_chart
Generates Helm chart for Kubernetes deployments.

**Parameters:**
- `component`: "frontend", "backend", or "all"
- `replicas`: Number of pod replicas (default: 1)
- `image`: Docker image:tag (required)
- `service_type`: "ClusterIP", "NodePort", or "LoadBalancer" (default: NodePort)
- `use_kubectl_ai`: Use kubectl-ai for generation (default: true)

### 5. deploy_with_helm
Deploys Helm chart to Kubernetes cluster.

**Parameters:**
- `chart_path`: Path to Helm chart directory
- `release_name`: Helm release name (e.g. todo-app)
- `namespace`: Kubernetes namespace (default: default)
- `values`: Custom values.yaml overrides (optional)

### 6. check_cluster_health
Checks cluster health, pod status, logs, and events.

**Parameters:**
- `use_kagent`: Use kagent for checking (default: true)
- `pod_name`: Specific pod name to check (optional)
- `namespace`: Kubernetes namespace (default: default)

## Usage

### Listing Available Skills
```bash
python skills/skills_executor.py list
```

### Executing a Skill
```bash
python skills/skills_executor.py execute --skill generate_dockerfile_with_gordon --params '{"app_type": "frontend"}'
```

### Example: Complete Deployment Flow

1. Generate Dockerfile for frontend:
```bash
python skills/skills_executor.py execute --skill generate_dockerfile_with_gordon --params '{"app_type": "frontend"}'
```

2. Build the Docker image:
```bash
python skills/skills_executor.py execute --skill build_and_tag_image --params '{"image_name": "todo-frontend:local"}'
```

3. Start Minikube cluster:
```bash
python skills/skills_executor.py execute --skill start_minikube_cluster --params '{"driver": "docker", "cpus": 4, "memory": "8g"}'
```

4. Generate Helm chart:
```bash
python skills/skills_executor.py execute --skill generate_helm_chart --params '{"component": "frontend", "image": "todo-frontend:local", "replicas": 2}'
```

5. Deploy with Helm:
```bash
python skills/skills_executor.py execute --skill deploy_with_helm --params '{"chart_path": "charts/frontend-chart", "release_name": "todo-frontend-release", "namespace": "default"}'
```

6. Check cluster health:
```bash
python skills/skills_executor.py execute --skill check_cluster_health --params '{}'
```

## Prerequisites

- Docker
- Minikube
- kubectl
- Helm
- Python 3.7+

## Configuration

The skills are configured in `docker_kubernetes_skills.json` which defines the available skills, their parameters, and validation rules.