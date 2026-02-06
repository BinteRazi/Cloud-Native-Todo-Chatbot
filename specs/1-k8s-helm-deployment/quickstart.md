# Quickstart Guide: Local Kubernetes Deployment

## Prerequisites
- Docker Desktop (with Kubernetes disabled or kubectl configured to Minikube)
- Minikube installed
- kubectl installed
- Helm installed
- Gordon (docker ai) installed and configured
- kubectl-ai installed and configured
- kagent installed and configured
- Valid Cohere API key

## Setup Instructions

### 1. Start Minikube
```bash
# Start Minikube with Docker driver (as per constitutional requirements)
minikube start --driver=docker

# Verify cluster is running
kubectl cluster-info
minikube status
```

### 2. Generate Dockerfiles (using Gordon)
```bash
# Navigate to project root
cd D:\Nimra all Assignment\Hackathon Projects 2026\Phase_4_Hackathon_2

# Generate Dockerfile for frontend using Gordon
cd frontend
docker ai "create optimized Dockerfile for Next.js application"
mv Dockerfile ../Dockerfile.frontend
cd ..

# Generate Dockerfile for backend using Gordon
cd backend
docker ai "create optimized Dockerfile for FastAPI application"
mv Dockerfile ../Dockerfile.backend
cd ..
```

### 3. Build and Load Images
```bash
# Build frontend image
docker build -t todo-frontend:latest -f Dockerfile.frontend .

# Build backend image
docker build -t todo-backend:latest -f Dockerfile.backend .

# Load images into Minikube's Docker environment
minikube image load todo-frontend:latest
minikube image load todo-backend:latest

# Verify images are loaded
minikube ssh docker images | grep todo
```

### 4. Generate Helm Chart (using kubectl-ai/kagent)
```bash
# Use kubectl-ai to generate Helm chart structure
kubectl-ai "create helm chart structure for todo application with frontend and backend deployments and services"

# Or use kagent for comprehensive chart generation
kagent --generate-helm-chart todo-chatbot
```

### 5. Configure Secrets
```bash
# Create Kubernetes Secret for API keys (replace with actual values)
kubectl create secret generic todo-app-secrets \
  --from-literal=COHERE_API_KEY='your-cohere-api-key-here' \
  --from-literal=BETTER_AUTH_SECRET='your-better-auth-secret-here' \
  --from-literal=DATABASE_URL='your-neon-db-url-here'
```

### 6. Deploy with Helm
```bash
# Install the Helm chart
helm install todo-chatbot ./helm/todo-chatbot/ --values ./helm/todo-chatbot/values.yaml

# Wait for all pods to be ready
kubectl wait --for=condition=ready pod -l app=todo-frontend --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-backend --timeout=300s
```

### 7. Access the Application
```bash
# Get the frontend service URL
minikube service todo-chatbot-frontend --url

# Or get all service URLs
minikube service list
```

## Verification Commands
```bash
# Check all pods are running
kubectl get pods

# Check all services are available
kubectl get services

# Check deployments
kubectl get deployments

# View logs for frontend
kubectl logs deployment/todo-frontend

# View logs for backend
kubectl logs deployment/todo-backend

# Port forward to test locally (alternative to LoadBalancer)
kubectl port-forward service/todo-chatbot-frontend 3000:80
```

## Troubleshooting
```bash
# If pods are crashlooping
kubectl-ai "why is my pod in CrashLoopBackOff?"

# Check cluster health
kagent --health

# Get detailed pod information
kubectl describe pod <pod-name>

# Check pod logs
kubectl logs <pod-name> -f

# Get Helm release status
helm status todo-chatbot
```

## Cleanup
```bash
# Uninstall the Helm release
helm uninstall todo-chatbot

# Delete the secret
kubectl delete secret todo-app-secrets

# Stop Minikube
minikube stop

# Delete Minikube cluster (if needed)
minikube delete
```

## Demo Script
For judges or demonstrations, use this complete script:
```bash
# Terminal 1: Start Minikube
minikube start --driver=docker

# Terminal 2: Build and load images (in project root)
docker build -t todo-frontend:latest -f Dockerfile.frontend .
docker build -t todo-backend:latest -f Dockerfile.backend .
minikube image load todo-frontend:latest
minikube image load todo-backend:latest

# Terminal 1: Deploy application
kubectl create secret generic todo-app-secrets \
  --from-literal=COHERE_API_KEY='dummy-value-for-demo' \
  --from-literal=BETTER_AUTH_SECRET='dummy-secret-for-demo' \
  --from-literal=DATABASE_URL='dummy-db-url-for-demo'
helm install todo-chatbot ./helm/todo-chatbot/

# Terminal 1: Get access URL and open in browser
minikube service todo-chatbot-frontend --url
```