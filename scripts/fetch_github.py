import json
import os
import urllib.request

USERNAME = "EkoSuryaHadi"
OUT_PATH = "assets/github_stats.json"

def fetch_json(url: str):
    headers = {
        "User-Agent": f"{USERNAME}-profile-updater",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")

    repos = []
    page = 1
    while True:
        batch = fetch_json(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=100&page={page}&sort=updated"
        )
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    public_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    languages = {}
    for r in repos:
        lang = r.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1

    top_langs = sorted(languages.items(), key=lambda x: x[1], reverse=True)[:6]
    top_repos = sorted(
        public_repos,
        key=lambda r: (r.get("stargazers_count", 0), r.get("pushed_at", "")),
        reverse=True,
    )[:10]

    payload = {
        "username": USERNAME,
        "public_repos": user.get("public_repos", len(repos)),
        "followers": user.get("followers", 0),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "top_languages": [{"name": k, "count": v} for k, v in top_langs],
        "top_repos": [
            {
                "name": r.get("name"),
                "stars": r.get("stargazers_count", 0),
                "language": r.get("language") or "Code",
            }
            for r in top_repos
        ],
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"Fetched stats for {USERNAME} -> {OUT_PATH}")

if __name__ == "__main__":
    main()
