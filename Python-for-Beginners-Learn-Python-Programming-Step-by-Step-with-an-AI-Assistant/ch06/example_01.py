# public_apis.py — Calling Open-Meteo and GitHub with timeout and status check
import requests


def fetch_github_repos(username: str) -> int | None:
    """Fetch public repo count for a GitHub username."""
    url = f"https://api.github.com/users/{username}"
    resp = requests.get(url, timeout=10)
    if resp.status_code != 200:
        print(f"GitHub API returned status {resp.status_code}")
        return None
    data = resp.json()
    return data.get("public_repos", 0)


# Offline-safe demonstration using a mock response check
sample_payload = {"login": "octocat", "public_repos": 8}
print(f"User: {sample_payload['login']} | Public Repos: {sample_payload['public_repos']}")
