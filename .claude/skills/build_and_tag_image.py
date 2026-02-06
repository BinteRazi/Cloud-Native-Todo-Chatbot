#!/usr/bin/env python3
"""
Docker image build aur local tag karta hai (Gordon ya standard docker build use karke).
"""

import argparse
import json
import subprocess
import sys

def build_and_tag_image(dockerfile_path="./Dockerfile", context_path=".", image_name=None, use_gordon=True):
    """
    Build Docker image and tag it locally
    """
    if not image_name:
        raise ValueError("image_name is required")

    print(f"Building Docker image with name: {image_name}")

    # Prepare docker build command
    cmd = ["docker", "build"]

    # Add Dockerfile path if specified
    if dockerfile_path != "./Dockerfile":
        cmd.extend(["-f", dockerfile_path])

    # Add image name
    cmd.extend(["-t", image_name])

    # Add context path
    cmd.append(context_path)

    print(f"Executing command: {' '.join(cmd)}")

    try:
        # Run docker build command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        print("Build successful!")
        print("STDOUT:", result.stdout)

        if result.stderr:
            print("STDERR:", result.stderr)

        return {
            "success": True,
            "image_name": image_name,
            "dockerfile_path": dockerfile_path,
            "context_path": context_path,
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    except subprocess.CalledProcessError as e:
        error_msg = f"Docker build failed: {e.stderr}"
        print(error_msg)

        return {
            "success": False,
            "error": error_msg,
            "stdout": e.stdout,
            "stderr": e.stderr
        }
    except FileNotFoundError:
        error_msg = "Docker command not found. Please ensure Docker is installed and in PATH."
        print(error_msg)

        return {
            "success": False,
            "error": error_msg
        }

def main():
    parser = argparse.ArgumentParser(description="Build and tag Docker image")
    parser.add_argument("--dockerfile_path", default="./Dockerfile",
                       help="Path to Dockerfile (default: ./Dockerfile)")
    parser.add_argument("--context_path", default=".",
                       help="Build context directory (default: .)")
    parser.add_argument("--image_name", required=True,
                       help="Final image name:tag (e.g. todo-frontend:local)")
    parser.add_argument("--use_gordon", action="store_true", default=True,
                       help="Use Gordon for build (default: True)")

    args = parser.parse_args()

    try:
        result = build_and_tag_image(
            args.dockerfile_path,
            args.context_path,
            args.image_name,
            args.use_gordon
        )
        print(json.dumps(result, indent=2))
    except Exception as e:
        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()