#!/usr/bin/env python3
"""
Main entry point for Docker and Kubernetes skills
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

def load_skills_config():
    """Load skills configuration from JSON file"""
    config_path = Path(".claude/skills/docker_kubernetes_skills.json")
    if not config_path.exists():
        # Fallback to original location for compatibility
        config_path = Path("skills/docker_kubernetes_skills.json")
        if not config_path.exists():
            raise FileNotFoundError(f"Skills configuration not found at {config_path}")

    with open(config_path, 'r') as f:
        return json.load(f)

def execute_skill(skill_name, params):
    """Execute a specific skill with given parameters"""
    script_path = Path(f".claude/skills/{skill_name}.py")

    # Check if script exists in new location, fallback to old location
    if not script_path.exists():
        script_path = Path(f"skills/{skill_name}.py")
        if not script_path.exists():
            raise FileNotFoundError(f"Skill script not found at {script_path}")

    # Build command with parameters
    cmd = [sys.executable, str(script_path)]

    # Add parameters as command line arguments
    for key, value in params.items():
        if isinstance(value, bool):
            if value:
                cmd.append(f"--{key}")
        elif isinstance(value, list):
            cmd.append(f"--{key}")
            for item in value:
                cmd.append(str(item))
        elif isinstance(value, dict):
            # For dictionaries, convert to JSON string
            cmd.extend([f"--{key}", json.dumps(value)])
        else:
            cmd.extend([f"--{key}", str(value)])

    # Execute the skill
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error executing skill {skill_name}: {result.stderr}")
        return {"success": False, "error": result.stderr}

    # Parse and return the result
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"success": True, "output": result.stdout}

def list_skills():
    """List all available skills"""
    skills = load_skills_config()
    print("Available Docker and Kubernetes Skills:")
    print("-" * 50)
    for skill in skills:
        print(f"Name: {skill['name']}")
        print(f"Description: {skill['description']}")
        print(f"Parameters: {list(skill['parameters']['properties'].keys())}")
        print("-" * 50)

def main():
    parser = argparse.ArgumentParser(description="Docker and Kubernetes Skills Executor")
    parser.add_argument("action", choices=["list", "execute"],
                       help="Action to perform: list available skills or execute a skill")
    parser.add_argument("--skill", help="Skill name to execute (required for execute action)")
    parser.add_argument("--params", help="JSON string of parameters for the skill")

    args = parser.parse_args()

    if args.action == "list":
        list_skills()
    elif args.action == "execute":
        if not args.skill:
            print("Error: --skill is required for execute action")
            sys.exit(1)

        params = {}
        if args.params:
            try:
                params = json.loads(args.params)
            except json.JSONDecodeError:
                print("Error: Invalid JSON in --params")
                sys.exit(1)

        result = execute_skill(args.skill, params)
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()