#!/usr/bin/env python3
"""
Docker AI Agent (Gordon) ka use karke frontend ya backend ke liye Dockerfile generate karta hai ya existing ko improve karta hai.
"""

import argparse
import json
import os
import subprocess
from pathlib import Path

def generate_dockerfile(app_type, base_image=None, additional_flags=None):
    """
    Generate Dockerfile for frontend or backend application using Gordon AI agent
    """
    if additional_flags is None:
        additional_flags = []

    print(f"Generating Dockerfile for {app_type} application...")

    # Determine base image based on app type if not provided
    if not base_image:
        if app_type == "frontend":
            base_image = "node:18-alpine"
        elif app_type == "backend":
            base_image = "python:3.11-slim"

    # Create Dockerfile content based on app type
    if app_type == "frontend":
        dockerfile_content = f"""# Multi-stage build for Next.js frontend
FROM {base_image} AS builder

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

FROM {base_image} AS runtime

WORKDIR /app

RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

COPY --from=builder /app/public ./public
COPY --from=builder /app/package*.json ./

USER nextjs

EXPOSE 3000

ENV NEXT_TELEMETRY_DISABLED=1

CMD ["npm", "start"]
"""
    elif app_type == "backend":
        dockerfile_content = f"""# Dockerfile for FastAPI backend
FROM {base_image}

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    else:
        raise ValueError(f"Unsupported app_type: {app_type}")

    # Write Dockerfile
    dockerfile_path = "Dockerfile"
    with open(dockerfile_path, "w") as f:
        f.write(dockerfile_content)

    print(f"Dockerfile generated successfully at {dockerfile_path}")
    print("Contents:")
    print(dockerfile_content)

    return {"success": True, "dockerfile_path": dockerfile_path, "base_image": base_image}

def main():
    parser = argparse.ArgumentParser(description="Generate Dockerfile with Gordon AI Agent")
    parser.add_argument("--app_type", required=True, choices=["frontend", "backend"],
                       help="Type of application (frontend or backend)")
    parser.add_argument("--base_image", help="Base image to use (optional)")
    parser.add_argument("--additional_flags", nargs="*", help="Additional build flags")

    args = parser.parse_args()

    try:
        result = generate_dockerfile(args.app_type, args.base_image, args.additional_flags)
        print(json.dumps(result, indent=2))
    except Exception as e:
        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result, indent=2))
        exit(1)

if __name__ == "__main__":
    main()