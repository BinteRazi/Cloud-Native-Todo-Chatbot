# Data Model: Local Kubernetes Deployment with Helm Charts

## Overview
This data model defines the Kubernetes resources and configuration entities for the Todo Chatbot application deployment to Minikube.

## Kubernetes Resource Entities

### 1. Frontend Deployment
- **Name**: todo-frontend
- **Replicas**: 1 (configurable via Helm values)
- **Container Image**: todo-frontend:latest (to be built)
- **Ports**: 3000 (Next.js default)
- **Environment Variables**:
  - BACKEND_URL: http://todo-backend:8000 (internal service communication)
  - COHERE_API_KEY: Mount from Kubernetes Secret
  - NEXT_PUBLIC_API_BASE_URL: http://todo-backend:8000 (for client-side API calls)
- **Resources**: CPU/Memory limits and requests (configurable)
- **Health Checks**: Liveness and readiness probes

### 2. Backend Deployment
- **Name**: todo-backend
- **Replicas**: 1 (configurable via Helm values)
- **Container Image**: todo-backend:latest (to be built)
- **Ports**: 8000 (FastAPI default)
- **Environment Variables**:
  - DATABASE_URL: Connection string for Neon PostgreSQL
  - BETTER_AUTH_SECRET: Mount from Kubernetes Secret
  - COHERE_API_KEY: Mount from Kubernetes Secret
  - BASE_URL: http://todo-backend:8000
- **Resources**: CPU/Memory limits and requests (configurable)
- **Health Checks**: Liveness and readiness probes

### 3. Frontend Service
- **Name**: todo-frontend
- **Type**: LoadBalancer (for external access)
- **Port**: 80 -> 3000 (targetPort)
- **Selector**: app=todo-frontend

### 4. Backend Service
- **Name**: todo-backend
- **Type**: ClusterIP (internal communication)
- **Port**: 80 -> 8000 (targetPort)
- **Selector**: app=todo-backend

### 5. Kubernetes Secret
- **Name**: todo-app-secrets
- **Data**:
  - COHERE_API_KEY: Base64 encoded API key
  - BETTER_AUTH_SECRET: Base64 encoded auth secret
  - DATABASE_URL: Base64 encoded Neon PostgreSQL connection string

### 6. Helm Values Configuration
- **frontend.image.repository**: todo-frontend
- **frontend.image.tag**: latest
- **frontend.replicaCount**: 1
- **frontend.resources.limits.cpu**: 500m
- **frontend.resources.limits.memory**: 512Mi
- **backend.image.repository**: todo-backend
- **backend.image.tag**: latest
- **backend.replicaCount**: 1
- **backend.resources.limits.cpu**: 500m
- **backend.resources.limits.memory**: 512Mi
- **secrets.cohereApiKey**: ""
- **secrets.betterAuthSecret**: ""
- **secrets.databaseUrl**: ""

## Configuration Relationships

### Service Communication
- Frontend Service connects to Backend Service via internal DNS name `todo-backend`
- Both deployments access shared secrets for API key configuration
- External users access Frontend Service via LoadBalancer external IP

### Environment Dependencies
- Frontend requires Backend Service to be available
- Both services require Secret for authentication and API keys
- Backend requires Neon PostgreSQL connection (external to cluster)

## Validation Rules
- All Kubernetes resource names must follow DNS-1123 label convention
- Image repositories must be accessible to Minikube cluster
- Secret values must be properly encoded in Base64
- Resource limits must be appropriate for Minikube environment
- Service ports must not conflict with system services

## State Transitions
- During deployment: Pending → Running
- During scaling: Running with N replicas → Running with M replicas
- During updates: Old pods terminating → New pods starting
- During failure: Running → CrashLoopBackOff (temporary state to resolve)