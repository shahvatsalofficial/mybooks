# session_demo.py — Reusing headers and connections with requests.Session
import requests

with requests.Session() as client:
    client.headers.update({"Accept": "application/vnd.github+json", "User-Agent": "pybuddy/1.0"})
    prepared = client.prepare_request(requests.Request("GET", "https://api.github.com/users/octocat"))
    print("User-Agent header:", prepared.headers["User-Agent"])
