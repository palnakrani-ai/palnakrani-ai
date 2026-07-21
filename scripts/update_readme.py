"""Rebuild the 'Recent activity' block in README.md from the GitHub API.

Runs in CI daily. Deliberately dependency-free (urllib only) and
fail-soft: if the API is unavailable or returns nothing useful, the
existing README block is left untouched rather than being replaced
with an empty or broken section.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GH_USER", "palnakrani-ai")
README = "README.md"
START = "<!-- recent starts -->"
END = "<!-- recent ends -->"
MAX_ROWS = 6
MAX_MSG = 72

# Commits that say nothing worth showing on a profile.
NOISE = re.compile(
    r"^(merge |wip\b|fixup|squash|update readme$|readme$|\.$|test$|tmp$)", re.I
)


def api(path: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{USER}-profile-readme",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def humanize(iso: str) -> str:
    when = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    days = (datetime.now(timezone.utc) - when).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days}d ago"
    if days < 365:
        return f"{days // 30}mo ago"
    return f"{days // 365}y ago"


def collect() -> list[str]:
    """Latest meaningful commit per repository, newest first."""
    try:
        events = api(f"/users/{USER}/events/public?per_page=100")
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
        print(f"API unavailable ({e}); leaving README untouched.", file=sys.stderr)
        return []

    seen: dict[str, str] = {}
    for ev in events:
        if ev.get("type") != "PushEvent":
            continue
        repo = ev["repo"]["name"]
        if repo in seen:
            continue  # events are newest-first, so keep the first hit
        for commit in reversed(ev["payload"].get("commits", [])):
            msg = commit["message"].split("\n")[0].strip()
            if not msg or NOISE.match(msg):
                continue
            if len(msg) > MAX_MSG:
                msg = msg[: MAX_MSG - 1].rstrip() + "…"
            short = repo.split("/", 1)[-1]
            seen[repo] = (
                f"- **[{short}](https://github.com/{repo})** — {msg} "
                f"· _{humanize(ev['created_at'])}_"
            )
            break
        if len(seen) >= MAX_ROWS:
            break

    return list(seen.values())


def main() -> int:
    rows = collect()
    if not rows:
        return 0  # fail-soft: keep whatever is already there

    with open(README, encoding="utf-8") as f:
        content = f.read()

    if START not in content or END not in content:
        print(f"Markers {START} / {END} not found in {README}.", file=sys.stderr)
        return 1

    block = "\n".join(rows)
    updated = re.sub(
        f"{re.escape(START)}.*?{re.escape(END)}",
        f"{START}\n{block}\n{END}",
        content,
        flags=re.S,
    )

    if updated == content:
        print("No change.")
        return 0

    with open(README, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"Updated with {len(rows)} entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
