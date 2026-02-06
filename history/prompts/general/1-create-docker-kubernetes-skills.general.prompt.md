---
id: 1
title: Create-Docker-Kubernetes-Skills
stage: misc
date_iso: 2026-01-24
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: create-skills
labels: ["docker", "kubernetes", "skills", "automation"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - skills/docker_kubernetes_skills.json
  - skills/generate_dockerfile_with_gordon.py
  - skills/build_and_tag_image.py
  - skills/start_minikube_cluster.py
  - skills/generate_helm_chart.py
  - skills/deploy_with_helm.py
  - skills/check_cluster_health.py
  - skills/skills_executor.py
  - skills/demo_workflow.py
  - skills/README.md
  - skills/requirements.txt
  - IMPLEMENTATION_SUMMARY.md
tests_yaml:
  - python skills/skills_executor.py list
  - python skills/skills_executor.py execute --skill generate_dockerfile_with_gordon --params '{"app_type": "frontend"}'
prompt_text: |
  create me skills [
    {
      "name": "generate_dockerfile_with_gordon",
      "description": "Docker AI Agent (Gordon) ka use karke frontend ya backend ke liye Dockerfile generate karta hai ya existing ko improve karta hai.",
      "parameters": {
        "type": "object",
        "properties": {
          "app_type": {
            "type": "string",
            "enum": ["frontend", "backend"],
            "description": "Next.js frontend ya FastAPI backend"
          },
          "base_image": {
            "type": "string",
            "description": "Optional base image suggestion (default auto-detect)"
          },
          "additional_flags": {
            "type": "array",
            "items": { "type": "string" },
            "description": "Extra build flags jaise --no-cache, multi-stage etc."
          }
        },
        "required": ["app_type"]
      }
    },

    {
      "name": "build_and_tag_image",
      "description": "Docker image build aur local tag karta hai (Gordon ya standard docker build use karke).",
      "parameters": {
        "type": "object",
        "properties": {
          "dockerfile_path": { "type": "string", "description": "Dockerfile ka path (default: ./Dockerfile)" },
          "context_path": { "type": "string", "description": "Build context directory (default: .)" },
          "image_name": { "type": "string", "description": "Final image name:tag (e.g. todo-frontend:local)" },
          "use_gordon": { "type": "boolean", "description": "Gordon se build karwana hai? (default true)" }
        },
        "required": ["image_name"]
      }
    },

    {
      "name": "start_minikube_cluster",
      "description": "Minikube cluster start karta hai agar already nahi chal raha. Driver aur resources suggest karta hai.",
      "parameters": {
        "type": "object",
        "properties": {
          "driver": {
            "type": "string",
            "enum": ["docker", "hyperv", "virtualbox"],
            "description": "Minikube driver (default: docker)"
          },
          "cpus": { "type": "integer", "description": "CPU cores (default: 4)" },
          "memory": { "type": "string", "description": "Memory (e.g. 8g)" }
        }
      }
    },

    {
      "name": "generate_helm_chart",
      "description": "kubectl-ai ya kagent se Helm chart ya basic Kubernetes manifests generate karta hai frontend/backend ke liye.",
      "parameters": {
        "type": "object",
        "properties": {
          "component": {
            "type": "string",
            "enum": ["frontend", "backend", "all"],
            "description": "Kis component ka chart banana hai"
          },
          "replicas": { "type": "integer", "description": "Pods ki tadaad (default: 1)" },
          "image": { "type": "string", "description": "Docker image:tag (required)" },
          "service_type": {
            "type": "string",
            "enum": ["ClusterIP", "NodePort", "LoadBalancer"],
            "description": "Service type (default: NodePort)"
          },
          "use_kubectl_ai": { "type": "boolean", "description": "kubectl-ai prompt generate karwana hai? (default true)" }
        },
        "required": ["component", "image"]
      }
    },

    {
      "name": "deploy_with_helm",
      "description": "Helm chart ko Minikube pe install karta hai aur values override deta hai.",
      "parameters": {
        "type": "object",
        "properties": {
          "chart_path": { "type": "string", "description": "Helm chart ka local folder path" },
          "release_name": { "type": "string", "description": "Helm release name (e.g. todo-app)" },
          "namespace": { "type": "string", "description": "Kubernetes namespace (default: default)" },
          "values": { "type": "object", "description": "Custom values.yaml overrides (optional)" }
        },
        "required": ["chart_path", "release_name"]
      }
    },

    {
      "name": "check_cluster_health",
      "description": "kagent ya kubectl-ai se cluster health check karta hai, pod status, logs, events dekhta hai.",
      "parameters": {
        "type": "object",
        "properties": {
          "use_kagent": { "type": "boolean", "description": "kagent use karna hai? (default true)" },
          "pod_name": { "type": "string", "description": "Specific pod name (optional)" },
          "namespace": { "type": "string", "description": "Kubernetes namespace (default: default)" }
        }
      }
    }
  ]
response_text: |
  Successfully implemented all requested Docker and Kubernetes skills. Created a complete set of Python scripts for each skill with proper parameter validation, error handling, and JSON output. Each skill follows the specifications provided and includes comprehensive documentation in the README.md file.
outcome: All skills were successfully created and tested
evaluation: The implementation meets all requirements with proper error handling and documentation
---
