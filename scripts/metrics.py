"""Aggregate public, non-fork repositories owned by Saneel7440."""
import json
import os
from datetime import datetime, timezone
from urllib.request import Request, urlopen


def fetch(page):
    url = f"https://api.github.com/users/Saneel7440/repos?type=owner&per_page=100&page={page}"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio-dashboard"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=20) as response:
        return json.load(response)


def collect(reader=fetch):
    repos = {}
    page = 1
    while True:
        batch = reader(page)
        if not isinstance(batch, list):
            raise ValueError("Expected a GitHub repository list")
        for repo in batch:
            if not repo["fork"] and not repo["private"]:
                repos[repo["id"]] = repo
        if len(batch) < 100:
            break
        page += 1
    if not repos:
        raise ValueError("Empty snapshot, retaining previous dashboard")
    return {
        "date": datetime.now(timezone.utc).date().isoformat(),
        "repositories": len(repos),
        "languages": len({r["language"] for r in repos.values() if r["language"]}),
        "stars": sum(r["stargazers_count"] for r in repos.values()),
        "forks": sum(r["forks_count"] for r in repos.values()),
    }


if __name__ == "__main__":
    print(json.dumps(collect(), indent=2))
