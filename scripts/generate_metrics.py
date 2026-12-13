#!/usr/bin/env python3
"""Generate Obsidian-themed GitHub telemetry and top-languages SVGs."""

from __future__ import annotations

import html
import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "Harshbhadoria1")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = Path(os.environ.get("METRICS_OUT_DIR", "dist"))

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers {
      totalCount
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""


def fetch_github_metrics() -> dict:
    if TOKEN:
        payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json",
                "User-Agent": "profile-metrics-generator",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if "data" in data and data["data"].get("user"):
            return data["data"]["user"]

    # Fallback to public REST API if GraphQL token is unavailable
    headers = {"User-Agent": "profile-metrics-generator"}
    with urllib.request.urlopen(
        urllib.request.Request(f"https://api.github.com/users/{USERNAME}", headers=headers),
        timeout=20,
    ) as r:
        user_json = json.loads(r.read().decode("utf-8"))
    with urllib.request.urlopen(
        urllib.request.Request(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=100", headers=headers
        ),
        timeout=20,
    ) as r:
        repos_json = json.loads(r.read().decode("utf-8"))

    nodes = []
    for repo in repos_json:
        if repo.get("fork"):
            continue
        lang = repo.get("language")
        edges = (
            [{"size": max(int(repo.get("size", 1)), 1), "node": {"name": lang, "color": "#22D3EE"}}]
            if lang
            else []
        )
        nodes.append(
            {
                "stargazerCount": repo.get("stargazers_count", 0),
                "forkCount": repo.get("forks_count", 0),
                "languages": {"edges": edges},
            }
        )
    return {
        "followers": {"totalCount": user_json.get("followers", 0)},
        "contributionsCollection": {
            "totalCommitContributions": 0,
            "totalPullRequestContributions": 0,
            "totalIssueContributions": 0,
            "restrictedContributionsCount": 0,
        },
        "repositories": {"totalCount": len(nodes), "nodes": nodes},
    }


def render_stats_svg(user: dict) -> str:
    cc = user["contributionsCollection"]
    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    prs = cc["totalPullRequestContributions"]
    issues = cc["totalIssueContributions"]
    followers = user["followers"]["totalCount"]
    repos = user["repositories"]["totalCount"]
    stars = sum(n["stargazerCount"] for n in user["repositories"]["nodes"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 195" width="460" height="195">
  <defs>
    <linearGradient id="st-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05070E" />
      <stop offset="100%" stop-color="#0B1120" />
    </linearGradient>
    <linearGradient id="st-brd" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E293B" />
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.7" />
      <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0.7" />
    </linearGradient>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', 'JetBrains Mono', Consolas, monospace; }}
  </style>
  <rect x="1" y="1" width="458" height="193" rx="14" fill="url(#st-bg)" stroke="url(#st-brd)" stroke-width="1.2" />
  <text x="20" y="28" class="mono" font-size="10.5" font-weight="700" fill="#22D3EE" letter-spacing="1">{html.escape(USERNAME.upper())} // GITHUB TELEMETRY</text>
  <circle cx="436" cy="24" r="3.5" fill="#34D399">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" />
  </circle>
  <line x1="20" y1="40" x2="440" y2="40" stroke="#1E293B" stroke-width="1" />

  <!-- Stat Row 1 -->
  <g transform="translate(20, 54)">
    <rect width="202" height="54" rx="9" fill="#0F172A" stroke="#1E293B" stroke-width="1" />
    <text x="14" y="23" class="sans" font-size="19" font-weight="800" fill="#22D3EE">{commits:,}</text>
    <text x="14" y="42" class="mono" font-size="9.5" fill="#94A3B8">COMMITS (LAST 12M)</text>
  </g>
  <g transform="translate(238, 54)">
    <rect width="202" height="54" rx="9" fill="#0F172A" stroke="#1E293B" stroke-width="1" />
    <text x="14" y="23" class="sans" font-size="19" font-weight="800" fill="#A78BFA">{repos}</text>
    <text x="14" y="42" class="mono" font-size="9.5" fill="#94A3B8">PUBLIC REPOSITORIES</text>
  </g>

  <!-- Stat Row 2 -->
  <g transform="translate(20, 118)">
    <rect width="130" height="54" rx="9" fill="#0F172A" stroke="#1E293B" stroke-width="1" />
    <text x="14" y="23" class="sans" font-size="18" font-weight="800" fill="#FBBF24">{stars}</text>
    <text x="14" y="42" class="mono" font-size="9.5" fill="#94A3B8">STARS EARNED</text>
  </g>
  <g transform="translate(162, 118)">
    <rect width="136" height="54" rx="9" fill="#0F172A" stroke="#1E293B" stroke-width="1" />
    <text x="14" y="23" class="sans" font-size="18" font-weight="800" fill="#34D399">{prs + issues}</text>
    <text x="14" y="42" class="mono" font-size="9.5" fill="#94A3B8">PRs &amp; ISSUES</text>
  </g>
  <g transform="translate(310, 118)">
    <rect width="130" height="54" rx="9" fill="#0F172A" stroke="#1E293B" stroke-width="1" />
    <text x="14" y="23" class="sans" font-size="18" font-weight="800" fill="#F8FAFC">{followers}</text>
    <text x="14" y="42" class="mono" font-size="9.5" fill="#94A3B8">FOLLOWERS</text>
  </g>
</svg>
"""


def render_langs_svg(user: dict) -> str:
    totals: dict[str, int] = {}
    colors: dict[str, str] = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            totals[name] = totals.get(name, 0) + edge["size"]
            if edge["node"].get("color"):
                colors[name] = edge["node"]["color"]

    total_bytes = sum(totals.values()) or 1
    top = sorted(totals.items(), key=lambda x: x[1], reverse=True)[:6]

    fallback_palette = ["#22D3EE", "#8B5CF6", "#34D399", "#FBBF24", "#38BDF8", "#F472B6"]
    bar_width = 420.0
    x_cursor = 20.0
    bar_rects = []
    legend_items = []

    for idx, (name, size) in enumerate(top):
        pct = (size / total_bytes) * 100.0
        seg_w = max((size / total_bytes) * bar_width, 3.0)
        color = colors.get(name) or fallback_palette[idx % len(fallback_palette)]
        bar_rects.append(
            f'<rect x="{x_cursor:.1f}" y="58" width="{seg_w:.1f}" height="10" fill="{color}" />'
        )
        x_cursor += seg_w

        col = idx % 2
        row = idx // 2
        lx = 20 + col * 215
        ly = 96 + row * 28
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}" />'
            f'<text x="{lx + 16}" y="{ly}" class="sans" font-size="11.5" font-weight="600" fill="#F8FAFC">{html.escape(name)}</text>'
            f'<text x="{lx + 195}" y="{ly}" text-anchor="end" class="mono" font-size="10.5" fill="#94A3B8">{pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 195" width="460" height="195">
  <defs>
    <linearGradient id="lg-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05070E" />
      <stop offset="100%" stop-color="#0B1120" />
    </linearGradient>
    <linearGradient id="lg-brd" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.7" />
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.7" />
      <stop offset="100%" stop-color="#1E293B" />
    </linearGradient>
    <clipPath id="bar-clip">
      <rect x="20" y="58" width="420" height="10" rx="5" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', 'JetBrains Mono', Consolas, monospace; }}
  </style>
  <rect x="1" y="1" width="458" height="193" rx="14" fill="url(#lg-bg)" stroke="url(#lg-brd)" stroke-width="1.2" />
  <text x="20" y="28" class="mono" font-size="10.5" font-weight="700" fill="#A78BFA" letter-spacing="1">MOST USED LANGUAGES // LIVE REPO MIX</text>
  <line x1="20" y1="40" x2="440" y2="40" stroke="#1E293B" stroke-width="1" />

  <rect x="20" y="58" width="420" height="10" rx="5" fill="#0F172A" />
  <g clip-path="url(#bar-clip)">
    {"".join(bar_rects)}
  </g>

  {"".join(legend_items)}
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    user = fetch_github_metrics()
    (OUT_DIR / "github-stats.svg").write_text(render_stats_svg(user), encoding="utf-8")
    (OUT_DIR / "top-langs.svg").write_text(render_langs_svg(user), encoding="utf-8")
    print(f"Generated metrics SVGs in {OUT_DIR} for {USERNAME}")


if __name__ == "__main__":
    main()
