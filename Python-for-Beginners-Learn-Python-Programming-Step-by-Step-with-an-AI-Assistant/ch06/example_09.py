# github_card.py
def format_github_card(data: dict) -> str:
    """Format a GitHub user JSON payload with safe None fallbacks."""
    login = data.get("login", "unknown")
    repos = data.get("public_repos", 0)
    location = data.get("location") or "Location not listed"
    bio = data.get("bio") or "No bio provided"
    return f"@{login} ({location})\nRepos: {repos}\nBio  : {bio}"


sample_user = {"login": "maya-dev", "public_repos": 14, "location": None, "bio": "Learning Python"}
print(format_github_card(sample_user))
