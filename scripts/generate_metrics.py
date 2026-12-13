#!/usr/bin/env python3
"""Generate clean GitHub Stats and Top Languages SVGs matching the profile theme."""

from __future__ import annotations

import html
import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "Harshbhadoria1")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = Path(os.environ.get("METRICS_OUT_DIR", "assets"))

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers {
      totalCount
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
      }
    }
    repositories(
      first: 30
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: {field: PUSHED_AT, direction: DESC}
    ) {
      totalCount
      nodes {
        name
        primaryLanguage {
          name
          color
        }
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


def fetch_github_data() -> dict:
    if TOKEN:
        payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json",
                "User-Agent": "github-profile-metrics",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if "data" in data and data["data"].get("user"):
            return data["data"]["user"]

    headers = {"User-Agent": "github-profile-metrics"}
    with urllib.request.urlopen(
        urllib.request.Request(f"https://api.github.com/users/{USERNAME}", headers=headers),
        timeout=20,
    ) as r:
        user_json = json.loads(r.read().decode("utf-8"))
    with urllib.request.urlopen(
        urllib.request.Request(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=30&sort=pushed",
            headers=headers,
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
            [{"size": max(int(repo.get("size", 1)), 1), "node": {"name": lang, "color": "#38BDF8"}}]
            if lang
            else []
        )
        nodes.append(
            {
                "name": repo.get("name", ""),
                "primaryLanguage": {"name": lang or "SQL", "color": "#38BDF8"},
                "languages": {"edges": edges},
            }
        )

    return {
        "followers": {"totalCount": user_json.get("followers", 0)},
        "contributionsCollection": {
            "totalCommitContributions": 0,
            "restrictedContributionsCount": 0,
            "contributionCalendar": {"totalContributions": 0},
        },
        "repositories": {"totalCount": len(nodes), "nodes": nodes},
    }


def render_stats_svg(user: dict) -> str:
    cc = user["contributionsCollection"]
    total_contrib = cc["contributionCalendar"]["totalContributions"] or (
        cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    )
    repos = user["repositories"]["totalCount"]
    followers = user["followers"]["totalCount"]

    # Calculate distinct languages used across repos
    langs = {
        edge["node"]["name"]
        for r in user["repositories"]["nodes"]
        for edge in r["languages"]["edges"]
    }
    lang_count = len(langs)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 195" width="460" height="195">
  <defs>
    <linearGradient id="st-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070B14" />
      <stop offset="100%" stop-color="#0F172A" />
    </linearGradient>
  </defs>
  <style>
    .title {{ font-family: 'Segoe UI', Ubuntu, Sans-Serif; font-size: 16px; font-weight: 700; fill: #BAE6FD; }}
    .label {{ font-family: 'Segoe UI', Ubuntu, Sans-Serif; font-size: 13px; font-weight: 600; fill: #CBD5E1; }}
    .val {{ font-family: 'Segoe UI', Ubuntu, Sans-Serif; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
  </style>
  <rect x="0.5" y="0.5" width="459" height="194" rx="8" fill="url(#st-bg)" stroke="#1E3A5F" stroke-width="1" />
  <text x="25" y="34" class="title">Harsh Bhadoria's GitHub Stats</text>

  <g transform="translate(25, 58)">
    <circle cx="8" cy="8" r="5" fill="#38BDF8" />
    <text x="24" y="13" class="label">Total Contributions (12M)</text>
    <text x="410" y="13" text-anchor="end" class="val">{total_contrib}</text>
  </g>
  <g transform="translate(25, 92)">
    <circle cx="8" cy="8" r="5" fill="#0284C7" />
    <text x="24" y="13" class="label">Public Repositories</text>
    <text x="410" y="13" text-anchor="end" class="val">{repos}</text>
  </g>
  <g transform="translate(25, 126)">
    <circle cx="8" cy="8" r="5" fill="#BAE6FD" />
    <text x="24" y="13" class="label">Languages &amp; Tech Used</text>
    <text x="410" y="13" text-anchor="end" class="val">{lang_count}</text>
  </g>
  <g transform="translate(25, 160)">
    <circle cx="8" cy="8" r="5" fill="#38BDF8" />
    <text x="24" y="13" class="label">Followers</text>
    <text x="410" y="13" text-anchor="end" class="val">{followers}</text>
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
    top = [
        (name, size)
        for name, size in sorted(totals.items(), key=lambda x: x[1], reverse=True)
        if (size / total_bytes) * 100.0 >= 0.5
    ][:6]

    shown_total = sum(s for _, s in top) or 1
    fallback = ["#38BDF8", "#0284C7", "#BAE6FD", "#818CF8", "#34D399", "#FBBF24"]
    bar_w = 410.0
    x_cur = 25.0
    rects = []
    legend = []

    for idx, (name, size) in enumerate(top):
        pct = (size / shown_total) * 100.0
        seg_w = (size / shown_total) * bar_w
        color = colors.get(name) or fallback[idx % len(fallback)]
        rects.append(f'<rect x="{x_cur:.1f}" y="54" width="{seg_w:.1f}" height="9" fill="{color}" />')
        x_cur += seg_w

        col = idx % 2
        row = idx // 2
        lx = 25 + col * 210
        ly = 96 + row * 30
        legend.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{color}" />'
            f'<text x="{lx + 18}" y="{ly}" class="label">{html.escape(name)} {pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 195" width="460" height="195">
  <defs>
    <linearGradient id="lg-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070B14" />
      <stop offset="100%" stop-color="#0F172A" />
    </linearGradient>
    <clipPath id="bar-mask">
      <rect x="25" y="54" width="410" height="9" rx="4.5" />
    </clipPath>
  </defs>
  <style>
    .title {{ font-family: 'Segoe UI', Ubuntu, Sans-Serif; font-size: 16px; font-weight: 700; fill: #BAE6FD; }}
    .label {{ font-family: 'Segoe UI', Ubuntu, Sans-Serif; font-size: 12.5px; font-weight: 500; fill: #F8FAFC; }}
  </style>
  <rect x="0.5" y="0.5" width="459" height="194" rx="8" fill="url(#lg-bg)" stroke="#1E3A5F" stroke-width="1" />
  <text x="25" y="34" class="title">Most Used Languages</text>
  <rect x="25" y="54" width="410" height="9" rx="4.5" fill="#1E293B" />
  <g clip-path="url(#bar-mask)">
    {"".join(rects)}
  </g>
  {"".join(legend)}
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    user = fetch_github_data()
    (OUT_DIR / "github-stats.svg").write_text(render_stats_svg(user), encoding="utf-8")
    (OUT_DIR / "top-langs.svg").write_text(render_langs_svg(user), encoding="utf-8")
    print(f"Generated stats SVGs in {OUT_DIR} for {USERNAME}")


if __name__ == "__main__":
    main()
