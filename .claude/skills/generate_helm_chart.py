#!/usr/bin/env python3
"""
kubectl-ai ya kagent se Helm chart ya basic Kubernetes manifests generate karta hai frontend/backend ke liye.
"""

import argparse
import json
import os
import subprocess
from pathlib import Path

def generate_helm_chart(component, image, replicas=1, service_type="NodePort", use_kubectl_ai=True):
    """
    Generate Helm chart for frontend/backend application
    """
    print(f"Generating Helm chart for {component} with image {image}")

    # Define chart directory
    chart_name = f"{component}-chart"
    chart_dir = f"charts/{chart_name}"

    # Create chart directory structure
    os.makedirs(f"{chart_dir}/templates", exist_ok=True)

    # Create Chart.yaml
    chart_yaml = f"""apiVersion: v2
name: {component}-app
description: A Helm chart for {component} application
type: application
version: 0.1.0
appVersion: "1.0.0"
"""

    with open(f"{chart_dir}/Chart.yaml", "w") as f:
        f.write(chart_yaml)

    # Create values.yaml
    values_yaml = f"""# Default values for {component}-app
replicaCount: {replicas}

image:
  repository: {image.split(':')[0]}
  tag: {image.split(':')[1] if ':' in image else 'latest'}
  pullPolicy: IfNotPresent

service:
  type: {service_type}
  port: 80

resources:
  limits:
    cpu: 500m
    memory: 512Mi
  requests:
    cpu: 250m
    memory: 256Mi

nodeSelector: {{}}

tolerations: []

affinity: {{}}
"""

    with open(f"{chart_dir}/values.yaml", "w") as f:
        f.write(values_yaml)

    # Create deployment.yaml template
    deployment_yaml = f"""apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ {{ include "{component}-app.fullname" . }} }}
  labels:
    {{ {{- include "{component}-app.labels" . }} }}
spec:
  replicas: {{ {{ .Values.replicaCount }} }}
  selector:
    matchLabels:
      {{ {{- include "{component}-app.selectorLabels" . }} }}
  template:
    metadata:
      labels:
        {{ {{- include "{component}-app.selectorLabels" . }} }}
    spec:
      containers:
        - name: {{ {{ include "{component}-app.name" . }} }}
          image: "{{ {{ .Values.image.repository }} }}:{{ {{ .Values.image.tag }} }}"
          imagePullPolicy: {{ {{ .Values.image.pullPolicy }} }}
          ports:
            - containerPort: {{ {{ if eq .Values.service.type "NodePort" }} }}3000{{ {{- else }} }}80{{ {{- end }} }}
          resources:
            {{ {{- toYaml .Values.resources | nindent 12 }} }}
"""

    with open(f"{chart_dir}/templates/deployment.yaml", "w") as f:
        f.write(deployment_yaml)

    # Create service.yaml template
    service_yaml = f"""apiVersion: v1
kind: Service
metadata:
  name: {{ {{ include "{component}-app.fullname" . }} }}
  labels:
    {{ {{- include "{component}-app.labels" . }} }}
spec:
  type: {{ {{ .Values.service.type }} }}
  ports:
    - port: {{ {{ .Values.service.port }} }}
      targetPort: {{ {{ if eq .Values.service.type "NodePort" }} }}3000{{ {{- else }} }}80{{ {{- end }} }}
      protocol: TCP
      name: http
  selector:
    {{ {{- include "{component}-app.selectorLabels" . }} }}
"""

    with open(f"{chart_dir}/templates/service.yaml", "w") as f:
        f.write(service_yaml)

    # Create _helpers.tpl template
    helpers_tpl = f"""{{- define "{component}-app.name" -}}
{{ {{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }} }}
{{- end }}

{{- define "{component}-app.fullname" -}}
{{ {{- if .Values.fullnameOverride }} }}
{{ {{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }} }}
{{ {{- else }} }}
{{ {{- $name := default .Chart.Name .Values.nameOverride }} }}
{{ {{- if contains $name .Release.Name }} }}
{{ {{- .Release.Name | trunc 63 | trimSuffix "-" }} }}
{{ {{- else }} }}
{{ {{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }} }}
{{ {{- end }} }}
{{ {{- end }} }}
{{- end }}

{{- define "{component}-app.chart" -}}
{{ {{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }} }}
{{- end }}

{{- define "{component}-app.labels" -}}
helm.sh/chart: {{ {{ include "{component}-app.chart" . }} }}
{{ {{ include "{component}-app.selectorLabels" . }} }}
{{ {{- if .Chart.AppVersion }} }}
app.kubernetes.io/version: {{ {{ .Chart.AppVersion | quote }} }}
{{ {{- end }} }}
app.kubernetes.io/managed-by: {{ {{ .Release.Service }} }}
{{- end }}

{{- define "{component}-app.selectorLabels" -}}
app.kubernetes.io/name: {{ {{ include "{component}-app.name" . }} }}
app.kubernetes.io/instance: {{ {{ .Release.Name }} }}
{{- end }}
"""

    with open(f"{chart_dir}/templates/_helpers.tpl", "w") as f:
        f.write(helpers_tpl)

    print(f"Helm chart generated successfully at {chart_dir}")

    return {
        "success": True,
        "chart_path": chart_dir,
        "component": component,
        "image": image,
        "replicas": replicas,
        "service_type": service_type
    }

def main():
    parser = argparse.ArgumentParser(description="Generate Helm chart for Kubernetes deployment")
    parser.add_argument("--component", required=True, choices=["frontend", "backend", "all"],
                       help="Component to generate chart for (frontend, backend, or all)")
    parser.add_argument("--image", required=True,
                       help="Docker image:tag (required)")
    parser.add_argument("--replicas", type=int, default=1,
                       help="Number of pod replicas (default: 1)")
    parser.add_argument("--service_type", choices=["ClusterIP", "NodePort", "LoadBalancer"],
                       default="NodePort", help="Service type (default: NodePort)")
    parser.add_argument("--use_kubectl_ai", action="store_true", default=True,
                       help="Use kubectl-ai for generation (default: True)")

    args = parser.parse_args()

    try:
        # If component is "all", generate charts for both frontend and backend
        if args.component == "all":
            results = []
            for comp in ["frontend", "backend"]:
                result = generate_helm_chart(comp, args.image, args.replicas, args.service_type, args.use_kubectl_ai)
                results.append(result)

            print(json.dumps(results, indent=2))
        else:
            result = generate_helm_chart(args.component, args.image, args.replicas, args.service_type, args.use_kubectl_ai)
            print(json.dumps(result, indent=2))
    except Exception as e:
        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()