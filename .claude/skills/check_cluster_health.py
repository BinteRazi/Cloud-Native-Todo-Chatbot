#!/usr/bin/env python3
"""
kagent ya kubectl-ai se cluster health check karta hai, pod status, logs, events dekhta hai.
"""

import argparse
import json
import subprocess
import sys

def check_cluster_health(use_kagent=True, pod_name=None, namespace="default"):
    """
    Check cluster health, pod status, logs, and events
    """
    print(f"Checking cluster health in namespace: {namespace}")

    results = {
        "cluster_info": {},
        "nodes": [],
        "pods": [],
        "services": [],
        "events": [],
        "errors": []
    }

    try:
        # Get cluster info
        try:
            result = subprocess.run(
                ["kubectl", "cluster-info"],
                capture_output=True,
                text=True,
                check=True
            )
            results["cluster_info"]["status"] = result.stdout
        except subprocess.CalledProcessError as e:
            results["errors"].append(f"Failed to get cluster info: {e.stderr}")

        # Get node status
        try:
            result = subprocess.run(
                ["kubectl", "get", "nodes", "-o", "json"],
                capture_output=True,
                text=True,
                check=True
            )
            import json as json_module
            nodes_data = json_module.loads(result.stdout)

            for node in nodes_data.get("items", []):
                node_info = {
                    "name": node["metadata"]["name"],
                    "status": "Unknown"
                }

                # Check node conditions
                for condition in node.get("status", {}).get("conditions", []):
                    if condition["type"] == "Ready":
                        node_info["status"] = condition["status"]
                        break

                results["nodes"].append(node_info)
        except subprocess.CalledProcessError as e:
            results["errors"].append(f"Failed to get node status: {e.stderr}")
        except json_module.JSONDecodeError as e:
            results["errors"].append(f"Failed to parse node data: {str(e)}")

        # Get pod status
        pods_cmd = ["kubectl", "get", "pods", "-n", namespace, "-o", "json"]
        if pod_name:
            pods_cmd.extend(["-l", f"name={pod_name}"])

        try:
            result = subprocess.run(
                pods_cmd,
                capture_output=True,
                text=True,
                check=True
            )
            import json as json_module
            pods_data = json_module.loads(result.stdout)

            for pod in pods_data.get("items", []):
                pod_info = {
                    "name": pod["metadata"]["name"],
                    "status": pod["status"].get("phase", "Unknown"),
                    "ready": "Unknown",
                    "restarts": 0
                }

                # Get ready status and restart count
                container_statuses = pod.get("status", {}).get("containerStatuses", [])
                if container_statuses:
                    ready_count = sum(1 for cs in container_statuses if cs.get("ready", False))
                    total_containers = len(container_statuses)
                    pod_info["ready"] = f"{ready_count}/{total_containers}"

                    restarts = sum(cs.get("restartCount", 0) for cs in container_statuses)
                    pod_info["restarts"] = restarts

                results["pods"].append(pod_info)
        except subprocess.CalledProcessError as e:
            results["errors"].append(f"Failed to get pod status: {e.stderr}")
        except json_module.JSONDecodeError as e:
            results["errors"].append(f"Failed to parse pod data: {str(e)}")

        # Get services
        try:
            result = subprocess.run(
                ["kubectl", "get", "services", "-n", namespace, "-o", "json"],
                capture_output=True,
                text=True,
                check=True
            )
            import json as json_module
            services_data = json_module.loads(result.stdout)

            for service in services_data.get("items", []):
                service_info = {
                    "name": service["metadata"]["name"],
                    "type": service["spec"]["type"],
                    "cluster_ip": service["spec"].get("clusterIP", "None")
                }

                # Get ports
                ports = []
                for port in service.get("spec", {}).get("ports", []):
                    ports.append({
                        "port": port.get("port"),
                        "target_port": port.get("targetPort"),
                        "protocol": port.get("protocol", "TCP")
                    })
                service_info["ports"] = ports

                results["services"].append(service_info)
        except subprocess.CalledProcessError as e:
            results["errors"].append(f"Failed to get services: {e.stderr}")
        except json_module.JSONDecodeError as e:
            results["errors"].append(f"Failed to parse service data: {str(e)}")

        # Get recent events
        try:
            result = subprocess.run(
                ["kubectl", "get", "events", "-n", namespace, "--sort-by=.lastTimestamp", "-o", "json"],
                capture_output=True,
                text=True,
                check=True
            )
            import json as json_module
            events_data = json_module.loads(result.stdout)

            # Get last 10 events
            events = events_data.get("items", [])[-10:]
            for event in events:
                event_info = {
                    "type": event.get("type", "Normal"),
                    "reason": event.get("reason", "Unknown"),
                    "message": event.get("message", ""),
                    "timestamp": event.get("firstTimestamp", event.get("eventTime", "Unknown"))
                }
                results["events"].append(event_info)
        except subprocess.CalledProcessError as e:
            results["errors"].append(f"Failed to get events: {e.stderr}")
        except json_module.JSONDecodeError as e:
            results["errors"].append(f"Failed to parse events data: {str(e)}")

        # If a specific pod is requested, get its logs
        if pod_name:
            try:
                result = subprocess.run(
                    ["kubectl", "logs", pod_name, "-n", namespace],
                    capture_output=True,
                    text=True,
                    check=True
                )
                results["pod_logs"] = result.stdout[-1000:]  # Last 1000 characters of logs
            except subprocess.CalledProcessError as e:
                results["errors"].append(f"Failed to get logs for pod {pod_name}: {e.stderr}")

        # Determine overall health status
        unhealthy_nodes = [node for node in results["nodes"] if node["status"] != "True"]
        unhealthy_pods = [pod for pod in results["pods"] if pod["status"] not in ["Running", "Succeeded"]]

        results["overall_health"] = {
            "healthy": len(unhealthy_nodes) == 0 and len(unhealthy_pods) == 0 and len(results["errors"]) == 0,
            "unhealthy_nodes": len(unhealthy_nodes),
            "unhealthy_pods": len(unhealthy_pods),
            "total_errors": len(results["errors"])
        }

        return results

    except Exception as e:
        error_result = {
            "success": False,
            "error": str(e),
            "cluster_info": {},
            "nodes": [],
            "pods": [],
            "services": [],
            "events": [],
            "errors": [str(e)]
        }
        return error_result

def main():
    parser = argparse.ArgumentParser(description="Check Kubernetes cluster health")
    parser.add_argument("--use_kagent", action="store_true", default=True,
                       help="Use kagent for checking (default: True)")
    parser.add_argument("--pod_name", help="Specific pod name to check (optional)")
    parser.add_argument("--namespace", default="default",
                       help="Kubernetes namespace (default: default)")

    args = parser.parse_args()

    try:
        result = check_cluster_health(args.use_kagent, args.pod_name, args.namespace)
        result["success"] = True
        print(json.dumps(result, indent=2))
    except Exception as e:
        error_result = {"success": False, "error": str(e)}
        print(json.dumps(error_result, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()