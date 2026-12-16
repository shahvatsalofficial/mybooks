import json
import subprocess
import sys
import time
import urllib.request


def run_cmd(args: list[str]) -> str:
    res = subprocess.run(args, capture_output=True, text=True, check=True)
    return res.stdout.strip()


def smoke_check(base_url: str) -> None:
    with urllib.request.urlopen(f"{base_url}/health/ready", timeout=5) as resp:
        if resp.status != 200:
            raise RuntimeError(f"Readiness check returned {resp.status}")
        payload = json.loads(resp.read().decode("utf-8"))
        if payload.get("db") != "ok" or payload.get("redis") != "ok":
            raise RuntimeError(f"Dependency unhealthy: {payload}")


def rollback(rollout_name: str, namespace: str) -> None:
    subprocess.run(["kubectl", "argo", "rollouts", "abort", rollout_name, "-n", namespace], check=False)
    subprocess.run(["kubectl", "argo", "rollouts", "undo", rollout_name, "-n", namespace], check=False)


def main() -> int:
    rollout, ns, base_url = sys.argv[1], sys.argv[2], sys.argv[3]
    deadline = time.monotonic() + 300
    try:
        while time.monotonic() < deadline:
            phase = run_cmd([
                "kubectl", "get", "rollout", rollout, "-n", ns, "-o", "jsonpath={.status.phase}"
            ])
            if phase == "Degraded":
                raise RuntimeError(f"Rollout {rollout} entered Degraded phase")
            if phase == "Healthy":
                smoke_check(base_url)
                print(f"Deployment {rollout} verified Healthy and smoke-checked.")
                return 0
            time.sleep(10)
        raise TimeoutError(f"Rollout {rollout} timed out after 300s")
    except Exception as exc:
        print(f"ROLLBACK TRIGGERED: {exc}", file=sys.stderr)
        rollback(rollout, ns)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
