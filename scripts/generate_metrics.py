#!/usr/bin/env python3
"""Generate custom Obsidian Aurora Contribution Snake and Telemetry Board SVGs."""

from __future__ import annotations

import html
import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "Harshbhadoria1")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = Path(os.environ.get("METRICS_OUT_DIR", "assets/generated"))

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
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
            weekday
          }
        }
      }
    }
    repositories(
      first: 20
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: {field: PUSHED_AT, direction: DESC}
    ) {
      totalCount
      nodes {
        name
        description
        pushedAt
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
                "User-Agent": "harsh-profile-telemetry",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if "data" in data and data["data"].get("user"):
            return data["data"]["user"]

    headers = {"User-Agent": "harsh-profile-telemetry"}
    with urllib.request.urlopen(
        urllib.request.Request(f"https://api.github.com/users/{USERNAME}", headers=headers),
        timeout=20,
    ) as r:
        user_json = json.loads(r.read().decode("utf-8"))
    with urllib.request.urlopen(
        urllib.request.Request(
            f"https://api.github.com/users/{USERNAME}/repos?per_page=20&sort=pushed",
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
            [{"size": max(int(repo.get("size", 1)), 1), "node": {"name": lang, "color": "#22D3EE"}}]
            if lang
            else []
        )
        nodes.append(
            {
                "name": repo.get("name", ""),
                "description": repo.get("description") or "",
                "pushedAt": repo.get("pushed_at", ""),
                "primaryLanguage": {"name": lang or "Data", "color": "#22D3EE"},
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
            "contributionCalendar": {"totalContributions": 0, "weeks": []},
        },
        "repositories": {"totalCount": len(nodes), "nodes": nodes},
    }


def render_snake_svg(user: dict) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal.get("weeks", [])
    total_contrib = cal.get("totalContributions", 0)

    # Pad or trim to 53 columns for a clean full-width grid
    if len(weeks) > 53:
        weeks = weeks[-53:]
    cols = 53
    offset_x = 30
    offset_y = 66
    step = 17
    cell = 13

    # Build grid cells
    cells_svg = []
    # Map (col, row) -> count
    grid_counts: dict[tuple[int, int], int] = {}
    pad_cols = cols - len(weeks)
    for w_idx, week in enumerate(weeks):
        c = w_idx + pad_cols
        for day in week.get("contributionDays", []):
            r = int(day.get("weekday", 0))
            cnt = int(day.get("contributionCount", 0))
            grid_counts[(c, r)] = cnt

    for c in range(cols):
        for r in range(7):
            x = offset_x + c * step
            y = offset_y + r * step
            cnt = grid_counts.get((c, r), 0)
            if cnt == 0:
                fill = "#0F172A"
                stroke = "#1E293B"
                extra = ""
            elif cnt == 1:
                fill = "#0E7490"
                stroke = "#06B6D4"
                extra = ""
            elif cnt <= 3:
                fill = "#06B6D4"
                stroke = "#22D3EE"
                extra = ""
            elif cnt <= 6:
                fill = "#22D3EE"
                stroke = "#7DD3FC"
                extra = ""
            else:
                fill = "#34D399"
                stroke = "#6EE7B7"
                extra = ' filter="url(#snk-glow)"'
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="0.7"{extra} />'
            )

    # Serpentine patrol path covering rows across the 53-column grid
    def cx(col: int) -> float:
        return offset_x + col * step + cell / 2.0

    def cy(row: int) -> float:
        return offset_y + row * step + cell / 2.0

    path_pts = [
        f"M {cx(0):.1f} {cy(1):.1f}",
        f"L {cx(52):.1f} {cy(1):.1f}",
        f"L {cx(52):.1f} {cy(3):.1f}",
        f"L {cx(18):.1f} {cy(3):.1f}",
        f"L {cx(18):.1f} {cy(5):.1f}",
        f"L {cx(52):.1f} {cy(5):.1f}",
        f"L {cx(52):.1f} {cy(2):.1f}",
        f"L {cx(0):.1f} {cy(2):.1f}",
        f"L {cx(0):.1f} {cy(4):.1f}",
        f"L {cx(34):.1f} {cy(4):.1f}",
        f"L {cx(34):.1f} {cy(6):.1f}",
        f"L {cx(0):.1f} {cy(6):.1f}",
        f"L {cx(0):.1f} {cy(1):.1f}",
    ]
    snake_path = " ".join(path_pts)

    # Multi-segment glowing cyber-snake (8 segments trailing the head)
    seg_specs = [
        (0.00, 6.2, "#F8FAFC", 1.0),
        (0.14, 5.8, "#22D3EE", 0.96),
        (0.28, 5.4, "#06B6D4", 0.90),
        (0.42, 5.0, "#38BDF8", 0.84),
        (0.56, 4.6, "#8B5CF6", 0.78),
        (0.70, 4.1, "#A78BFA", 0.70),
        (0.84, 3.6, "#34D399", 0.62),
        (0.98, 3.0, "#10B981", 0.50),
    ]
    snake_segs = []
    for delay, rad, col, op in seg_specs:
        glow_attr = ' filter="url(#snk-glow)"' if delay < 0.45 else ""
        snake_segs.append(
            f'<circle r="{rad}" fill="{col}" fill-opacity="{op}"{glow_attr}>'
            f'<animateMotion dur="22s" begin="-{delay:.2f}s" repeatCount="indefinite" path="{snake_path}" />'
            f"</circle>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 220" width="100%" height="auto" preserveAspectRatio="xMidYMid meet">
  <defs>
    <linearGradient id="snk-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05070E" />
      <stop offset="50%" stop-color="#0B1120" />
      <stop offset="100%" stop-color="#060913" />
    </linearGradient>
    <linearGradient id="snk-brd" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E293B" />
      <stop offset="35%" stop-color="#22D3EE" stop-opacity="0.75" />
      <stop offset="65%" stop-color="#8B5CF6" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#1E293B" />
    </linearGradient>
    <filter id="snk-glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.8" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', 'JetBrains Mono', Consolas, monospace; }}
  </style>

  <!-- Outer Glass Frame -->
  <rect x="1" y="1" width="958" height="218" rx="14" fill="url(#snk-bg)" stroke="url(#snk-brd)" stroke-width="1.3" />

  <!-- Top Telemetry Header -->
  <circle cx="34" cy="27" r="4" fill="#34D399" filter="url(#snk-glow)">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" />
  </circle>
  <text x="47" y="31" class="mono" font-size="11" font-weight="700" fill="#22D3EE" letter-spacing="1">CONTRIBUTION MATRIX // CYBER-SNAKE TELEMETRY</text>

  <rect x="708" y="15" width="222" height="24" rx="12" fill="#0F172A" stroke="#1E293B" stroke-width="1" />
  <text x="819" y="31" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="#BAE6FD">{total_contrib} CONTRIBUTIONS · LIVE SYNC</text>

  <line x1="28" y1="48" x2="932" y2="48" stroke="#1E293B" stroke-width="1" />

  <!-- Subtle Serpentine Track Guide -->
  <path d="{snake_path}" fill="none" stroke="#1E293B" stroke-width="1.2" stroke-opacity="0.4" stroke-dasharray="3 6" />

  <!-- 53x7 Contribution Matrix -->
  {"".join(cells_svg)}

  <!-- Animated Cyber-Snake -->
  {"".join(reversed(snake_segs))}

  <!-- Bottom Legend -->
  <text x="30" y="203" class="mono" font-size="9.5" fill="#64748B">52-WEEK ACTIVITY GRID · AUTO-UPDATED VIA GITHUB ACTIONS</text>
  <text x="795" y="203" class="mono" font-size="9.5" fill="#64748B">Less</text>
  <rect x="826" y="194" width="11" height="11" rx="2.5" fill="#0F172A" stroke="#1E293B" stroke-width="0.7" />
  <rect x="842" y="194" width="11" height="11" rx="2.5" fill="#0E7490" />
  <rect x="858" y="194" width="11" height="11" rx="2.5" fill="#06B6D4" />
  <rect x="874" y="194" width="11" height="11" rx="2.5" fill="#22D3EE" />
  <rect x="890" y="194" width="11" height="11" rx="2.5" fill="#34D399" />
  <text x="907" y="203" class="mono" font-size="9.5" fill="#64748B">More</text>
</svg>
"""


def render_telemetry_board_svg(user: dict) -> str:
    cc = user["contributionsCollection"]
    repos_total = user["repositories"]["totalCount"]
    followers = user["followers"]["totalCount"]
    total_contrib = cc["contributionCalendar"]["totalContributions"] or (
        cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    )
    repo_nodes = [
        n for n in user["repositories"]["nodes"] if n.get("name") and n["name"] != USERNAME
    ][:4]

    # Language bytes aggregation (filter out tiny < 0.5% noise so it looks sharp)
    lang_totals: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_totals[name] = lang_totals.get(name, 0) + edge["size"]
            if edge["node"].get("color"):
                lang_colors[name] = edge["node"]["color"]

    total_bytes = sum(lang_totals.values()) or 1
    top_langs = [
        (name, size)
        for name, size in sorted(lang_totals.items(), key=lambda x: x[1], reverse=True)
        if (size / total_bytes) * 100.0 >= 0.5
    ][:5]

    fallback_colors = ["#22D3EE", "#8B5CF6", "#34D399", "#FBBF24", "#38BDF8"]

    # Left panel: Recent Repositories feed
    repo_rows = []
    for idx, r in enumerate(repo_nodes):
        ry = 118 + idx * 27
        rname = html.escape(r["name"])
        pl = r.get("primaryLanguage") or {}
        lname = html.escape(pl.get("name") or "Analytics")
        lcolor = pl.get("color") or "#22D3EE"
        repo_rows.append(
            f'<rect x="20" y="{ry - 14}" width="434" height="22" rx="6" fill="#0F172A" stroke="#1E293B" stroke-width="0.8" />'
            f'<circle cx="33" cy="{ry - 3}" r="3.5" fill="{lcolor}" />'
            f'<text x="44" y="{ry + 1}" class="sans" font-size="11" font-weight="600" fill="#F8FAFC">{rname}</text>'
            f'<text x="442" y="{ry + 1}" text-anchor="end" class="mono" font-size="9.5" fill="#94A3B8">{lname}</text>'
        )

    # Right panel: Language Breakdown with animated bars
    bar_x = 506.0
    bar_w = 432.0
    seg_x = bar_x
    stacked_rects = []
    lang_rows = []
    shown_total = sum(s for _, s in top_langs) or 1

    for idx, (name, size) in enumerate(top_langs):
        pct = (size / shown_total) * 100.0
        seg_w = (size / shown_total) * bar_w
        color = lang_colors.get(name) or fallback_colors[idx % len(fallback_colors)]
        stacked_rects.append(
            f'<rect x="{seg_x:.1f}" y="58" width="{seg_w:.1f}" height="10" fill="{color}" />'
        )
        seg_x += seg_w

        ry = 92 + idx * 27
        fill_w = max((pct / 100.0) * 235.0, 10.0)
        lang_rows.append(
            f'<circle cx="512" cy="{ry - 4}" r="4" fill="{color}" />'
            f'<text x="524" y="{ry}" class="sans" font-size="11.5" font-weight="600" fill="#F8FAFC">{html.escape(name)}</text>'
            f'<rect x="636" y="{ry - 8}" width="235" height="7" rx="3.5" fill="#0F172A" />'
            f'<rect x="636" y="{ry - 8}" width="{fill_w:.1f}" height="7" rx="3.5" fill="{color}" />'
            f'<text x="938" y="{ry}" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="#CBD5E1">{pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 232" width="100%" height="auto" preserveAspectRatio="xMidYMid meet">
  <defs>
    <linearGradient id="tb-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05070E" />
      <stop offset="100%" stop-color="#0B1120" />
    </linearGradient>
    <clipPath id="tb-clip">
      <rect x="506" y="58" width="432" height="10" rx="5" />
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', 'JetBrains Mono', Consolas, monospace; }}
  </style>

  <!-- Left Card: Repository Telemetry & Recent Builds -->
  <rect x="1" y="1" width="472" height="230" rx="14" fill="url(#tb-bg)" stroke="#1E293B" stroke-width="1.2" />
  <text x="20" y="28" class="mono" font-size="10.5" font-weight="700" fill="#22D3EE" letter-spacing="1">GITHUB TELEMETRY // ACTIVE BUILDS</text>
  <line x1="20" y1="39" x2="454" y2="39" stroke="#1E293B" stroke-width="1" />

  <!-- 3 Compact Top Pills -->
  <g transform="translate(20, 48)">
    <rect width="138" height="42" rx="8" fill="#0F172A" stroke="#1E293B" stroke-width="0.9" />
    <text x="12" y="20" class="sans" font-size="16" font-weight="800" fill="#22D3EE">{repos_total}</text>
    <text x="12" y="34" class="mono" font-size="8.8" fill="#94A3B8">PUBLIC REPOS</text>
  </g>
  <g transform="translate(168, 48)">
    <rect width="138" height="42" rx="8" fill="#0F172A" stroke="#1E293B" stroke-width="0.9" />
    <text x="12" y="20" class="sans" font-size="16" font-weight="800" fill="#34D399">{total_contrib}</text>
    <text x="12" y="34" class="mono" font-size="8.8" fill="#94A3B8">CONTRIBUTIONS</text>
  </g>
  <g transform="translate(316, 48)">
    <rect width="138" height="42" rx="8" fill="#0F172A" stroke="#1E293B" stroke-width="0.9" />
    <text x="12" y="20" class="sans" font-size="16" font-weight="800" fill="#A78BFA">{followers}</text>
    <text x="12" y="34" class="mono" font-size="8.8" fill="#94A3B8">FOLLOWERS</text>
  </g>

  {"".join(repo_rows)}

  <!-- Right Card: Language Mix -->
  <rect x="487" y="1" width="472" height="230" rx="14" fill="url(#tb-bg)" stroke="#1E293B" stroke-width="1.2" />
  <text x="506" y="28" class="mono" font-size="10.5" font-weight="700" fill="#A78BFA" letter-spacing="1">CODEBASE FOOTPRINT // LANGUAGE MIX</text>
  <line x1="506" y1="39" x2="938" y2="39" stroke="#1E293B" stroke-width="1" />

  <rect x="506" y="58" width="432" height="10" rx="5" fill="#0F172A" />
  <g clip-path="url(#tb-clip)">
    {"".join(stacked_rects)}
  </g>

  {"".join(lang_rows)}
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    user = fetch_github_data()
    (OUT_DIR / "contribution-snake.svg").write_text(render_snake_svg(user), encoding="utf-8")
    (OUT_DIR / "telemetry-board.svg").write_text(
        render_telemetry_board_svg(user), encoding="utf-8"
    )
    print(f"Generated snake & telemetry SVGs in {OUT_DIR} for {USERNAME}")


if __name__ == "__main__":
    main()
