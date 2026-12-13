#!/usr/bin/env python3
"""Generate an Arcade Game-style Contribution Snake Board and clean Stats SVGs."""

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
                "User-Agent": "github-profile-arcade",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if "data" in data and data["data"].get("user"):
            return data["data"]["user"]

    headers = {"User-Agent": "github-profile-arcade"}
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
            "contributionCalendar": {"totalContributions": 0, "weeks": []},
        },
        "repositories": {"totalCount": len(nodes), "nodes": nodes},
    }


def render_arcade_snake_svg(user: dict, light_mode: bool = False) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal.get("weeks", [])
    total_contrib = cal.get("totalContributions", 0)
    score = max(total_contrib * 100, 1200)

    if len(weeks) > 50:
        weeks = weeks[-50:]
    cols = 50
    offset_x = 35
    offset_y = 74
    step = 17
    cell = 13

    grid_counts: dict[tuple[int, int], int] = {}
    pad_cols = cols - len(weeks)
    for w_idx, week in enumerate(weeks):
        c = w_idx + pad_cols
        for day in week.get("contributionDays", []):
            r = int(day.get("weekday", 0))
            cnt = int(day.get("contributionCount", 0))
            grid_counts[(c, r)] = cnt

    # Beveled Arcade Grid Cells
    cells_svg = []
    for c in range(cols):
        for r in range(7):
            x = offset_x + c * step
            y = offset_y + r * step
            cnt = grid_counts.get((c, r), 0)
            if cnt == 0:
                fill = "#0D1526"
                border = "#172542"
                inner = ""
            elif cnt == 1:
                fill = "#0369A1"
                border = "#38BDF8"
                inner = f'<rect x="{x+2.5}" y="{y+2.5}" width="3.5" height="3.5" rx="1" fill="#BAE6FD" fill-opacity="0.55" />'
            elif cnt <= 3:
                fill = "#0284C7"
                border = "#38BDF8"
                inner = f'<rect x="{x+2.5}" y="{y+2.5}" width="4" height="4" rx="1" fill="#E0F2FE" fill-opacity="0.7" />'
            elif cnt <= 6:
                fill = "#0EA5E9"
                border = "#7DD3FC"
                inner = f'<rect x="{x+2.5}" y="{y+2.5}" width="4.5" height="4.5" rx="1" fill="#FFFFFF" fill-opacity="0.75" />'
            else:
                fill = "#10B981"
                border = "#6EE7B7"
                inner = f'<rect x="{x+2.5}" y="{y+2.5}" width="4.5" height="4.5" rx="1" fill="#ECFDF5" fill-opacity="0.85" />'
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" '
                f'fill="{fill}" stroke="{border}" stroke-width="0.75" />{inner}'
            )

    def cx(col: int) -> float:
        return offset_x + col * step + cell / 2.0

    def cy(row: int) -> float:
        return offset_y + row * step + cell / 2.0

    # Dynamic arcade snake route crisscrossing the entire game arena
    waypoints = [
        (0, 1), (14, 1), (14, 4), (24, 4), (24, 0),
        (40, 0), (40, 3), (49, 3), (49, 6), (31, 6),
        (31, 2), (18, 2), (18, 6), (5, 6), (5, 3),
        (0, 3), (0, 1),
    ]
    path_cmds = [f"M {cx(waypoints[0][0]):.1f} {cy(waypoints[0][1]):.1f}"]
    for col, row in waypoints[1:]:
        path_cmds.append(f"L {cx(col):.1f} {cy(row):.1f}")
    snake_path = " ".join(path_cmds)

    # Calculate approximate loop times so apples pop when snake reaches them!
    # Total path length in grid units:
    seg_lens = []
    total_len = 0.0
    for i in range(len(waypoints) - 1):
        d = abs(waypoints[i + 1][0] - waypoints[i][0]) + abs(waypoints[i + 1][1] - waypoints[i][1])
        seg_lens.append(d)
        total_len += d

    dur = 26.0

    def arrival_frac(target_col: int, target_row: int) -> float:
        acc = 0.0
        for i in range(len(waypoints) - 1):
            c0, r0 = waypoints[i]
            c1, r1 = waypoints[i + 1]
            if (c0 == c1 == target_col and min(r0, r1) <= target_row <= max(r0, r1)) or (
                r0 == r1 == target_row and min(c0, c1) <= target_col <= max(c0, c1)
            ):
                acc += abs(target_col - c0) + abs(target_row - r0)
                return acc / total_len
            acc += seg_lens[i]
        return 0.5

    # Collectible glowing Arcade Apples / Energy Orbs placed along the snake's path
    apples_coords = [
        (8, 1, "#F43F5E", "#FDA4AF"),    # Ruby Apple
        (20, 4, "#FBBF24", "#FDE68A"),   # Golden Star Fruit
        (34, 0, "#F43F5E", "#FDA4AF"),   # Ruby Apple
        (45, 3, "#A78BFA", "#DDD6FE"),   # Neon Berry
        (39, 6, "#FBBF24", "#FDE68A"),   # Golden Star Fruit
        (24, 2, "#F43F5E", "#FDA4AF"),   # Ruby Apple
        (11, 6, "#34D399", "#A7F3D0"),   # Emerald Power Gem
        (2, 3, "#FBBF24", "#FDE68A"),    # Golden Star Fruit
    ]

    apples_svg = []
    for acol, arow, col_main, col_hi in apples_coords:
        ax = cx(acol)
        ay = cy(arow)
        t = arrival_frac(acol, arow)
        t_eat = min(max(t, 0.03), 0.92)
        t_hide = min(t_eat + 0.015, 0.95)
        t_respawn = min(t_eat + 0.25, 0.98)
        key_times = f"0;{t_eat:.3f};{t_hide:.3f};{t_respawn:.3f};1"
        vals = "1;1;0;1;1"
        apples_svg.append(
            f'<g transform="translate({ax:.1f}, {ay:.1f})">'
            f'<animate attributeName="opacity" values="{vals}" keyTimes="{key_times}" dur="{dur:.1f}s" repeatCount="indefinite" />'
            f'<circle cx="0" cy="0" r="8" fill="{col_main}" fill-opacity="0.22">'
            f'<animate attributeName="r" values="6;9.5;6" dur="1.8s" repeatCount="indefinite" />'
            f'</circle>'
            f'<circle cx="0" cy="0.5" r="5" fill="{col_main}" stroke="{col_hi}" stroke-width="0.9" />'
            f'<circle cx="-1.5" cy="-1.2" r="1.4" fill="#FFFFFF" fill-opacity="0.85" />'
            f'<path d="M 0 -4.2 Q 2 -7.5 4.2 -5.8" fill="none" stroke="#34D399" stroke-width="1.4" stroke-linecap="round" />'
            f'</g>'
        )

    # Articulated Tapered Snake Body Segments (15 segments behind head!)
    body_specs = [
        (0.16, 6.2, "#34D399", "#6EE7B7"),
        (0.32, 6.0, "#10B981", "#34D399"),
        (0.48, 5.8, "#06B6D4", "#22D3EE"),
        (0.64, 5.6, "#0EA5E9", "#38BDF8"),
        (0.80, 5.4, "#0284C7", "#38BDF8"),
        (0.96, 5.2, "#6366F1", "#818CF8"),
        (1.12, 5.0, "#8B5CF6", "#A78BFA"),
        (1.28, 4.7, "#0EA5E9", "#38BDF8"),
        (1.44, 4.5, "#06B6D4", "#22D3EE"),
        (1.60, 4.2, "#10B981", "#34D399"),
        (1.76, 3.9, "#059669", "#34D399"),
        (1.92, 3.6, "#0284C7", "#38BDF8"),
        (2.08, 3.2, "#6366F1", "#818CF8"),
        (2.24, 2.8, "#8B5CF6", "#A78BFA"),
    ]
    body_svg = []
    for delay, rad, fill_c, stroke_c in reversed(body_specs):
        body_svg.append(
            f'<g>'
            f'<animateMotion dur="{dur:.1f}s" begin="-{delay:.2f}s" repeatCount="indefinite" rotate="auto" path="{snake_path}" />'
            f'<rect x="{-rad:.1f}" y="{-rad:.1f}" width="{rad*2:.1f}" height="{rad*2:.1f}" rx="{rad*0.75:.1f}" '
            f'fill="{fill_c}" stroke="{stroke_c}" stroke-width="0.7" />'
            f'<circle cx="0" cy="-1.2" r="{max(rad*0.32, 1.0):.1f}" fill="#FFFFFF" fill-opacity="0.35" />'
            f'</g>'
        )

    # Articulated Game Snake Head (auto-rotates along path direction!)
    snake_head_svg = f"""
    <g filter="url(#arc-glow)">
      <animateMotion dur="{dur:.1f}s" repeatCount="indefinite" rotate="auto" path="{snake_path}" />
      <!-- Forked Animated Tongue -->
      <path d="M 7 0 L 13 0 L 15.5 -2.2 M 13 0 L 15.5 2.2" fill="none" stroke="#F43F5E" stroke-width="1.3" stroke-linecap="round">
        <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.85;1" dur="1.4s" repeatCount="indefinite" />
      </path>
      <!-- Viper Head -->
      <rect x="-8" y="-7.2" width="16.5" height="14.4" rx="6.5" fill="url(#head-grad)" stroke="#A7F3D0" stroke-width="1" />
      <!-- Eyes -->
      <circle cx="3.2" cy="-3.4" r="2.2" fill="#FFFFFF" />
      <circle cx="3.2" cy="3.4" r="2.2" fill="#FFFFFF" />
      <circle cx="4.0" cy="-3.4" r="1.1" fill="#05070E" />
      <circle cx="4.0" cy="3.4" r="1.1" fill="#05070E" />
    </g>"""

    outer_bg = "#060A13" if not light_mode else "#0B1120"
    border_col = "#1E3A5F" if not light_mode else "#0284C7"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 264" width="100%" height="auto" preserveAspectRatio="xMidYMid meet">
  <defs>
    <linearGradient id="console-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{outer_bg}" />
      <stop offset="50%" stop-color="#0C1324" />
      <stop offset="100%" stop-color="{outer_bg}" />
    </linearGradient>
    <linearGradient id="console-border" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{border_col}" />
      <stop offset="35%" stop-color="#38BDF8" />
      <stop offset="50%" stop-color="#34D399">
        <animate attributeName="stop-color" values="#34D399;#BAE6FD;#8B5CF6;#34D399" dur="5s" repeatCount="indefinite" />
      </stop>
      <stop offset="65%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="{border_col}" />
    </linearGradient>
    <linearGradient id="head-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#34D399" />
      <stop offset="100%" stop-color="#22D3EE" />
    </linearGradient>
    <pattern id="arcade-scan" width="8" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="8" y2="0" stroke="#38BDF8" stroke-width="0.4" stroke-opacity="0.06" />
    </pattern>
    <filter id="arc-glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
    .mono {{ font-family: 'SFMono-Regular', 'JetBrains Mono', 'Fira Code', Consolas, monospace; }}
  </style>

  <!-- Arcade Console Chassis -->
  <rect x="1" y="1" width="918" height="262" rx="16" fill="url(#console-bg)" stroke="url(#console-border)" stroke-width="1.5" />

  <!-- Top Arcade HUD Bar -->
  <g transform="translate(26, 15)">
    <!-- Status LED -->
    <circle cx="8" cy="14" r="4.5" fill="#34D399" filter="url(#arc-glow)">
      <animate attributeName="opacity" values="0.4;1;0.4" dur="1.6s" repeatCount="indefinite" />
    </circle>
    <text x="22" y="18" class="mono" font-size="12" font-weight="800" fill="#F8FAFC" letter-spacing="1.2">PYSNAKE ARCADE</text>

    <!-- Score Pill -->
    <rect x="160" y="2" width="128" height="24" rx="6" fill="#0F172A" stroke="#1E3A5F" stroke-width="1" />
    <text x="172" y="18" class="mono" font-size="10" font-weight="700" fill="#94A3B8">SCORE</text>
    <text x="276" y="18" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="#FBBF24">{score:,}</text>

    <!-- Contributions Pill -->
    <rect x="298" y="2" width="166" height="24" rx="6" fill="#0F172A" stroke="#1E3A5F" stroke-width="1" />
    <text x="310" y="18" class="mono" font-size="10" font-weight="700" fill="#94A3B8">COMMITS</text>
    <text x="452" y="18" text-anchor="end" class="mono" font-size="11" font-weight="800" fill="#38BDF8">{total_contrib} LIVE</text>

    <!-- Hearts / Lives & Mode -->
    <g transform="translate(722, 2)">
      <rect width="146" height="24" rx="6" fill="#0F172A" stroke="#1E3A5F" stroke-width="1" />
      <circle cx="14" cy="12" r="3.5" fill="#F43F5E" />
      <circle cx="25" cy="12" r="3.5" fill="#F43F5E" />
      <circle cx="36" cy="12" r="3.5" fill="#F43F5E" />
      <text x="134" y="16" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="#34D399">AUTO-PLAY</text>
    </g>
  </g>

  <!-- Game Arena Screen Inset -->
  <rect x="24" y="54" width="872" height="160" rx="10" fill="#070B14" stroke="#1E293B" stroke-width="1.2" />
  <rect x="24" y="54" width="872" height="160" rx="10" fill="url(#arcade-scan)" />

  <!-- Subtle Arena Corner Reticles -->
  <path d="M 30 68 L 30 60 L 38 60" fill="none" stroke="#38BDF8" stroke-width="1.2" stroke-opacity="0.55" />
  <path d="M 890 68 L 890 60 L 882 60" fill="none" stroke="#38BDF8" stroke-width="1.2" stroke-opacity="0.55" />
  <path d="M 30 200 L 30 208 L 38 208" fill="none" stroke="#34D399" stroke-width="1.2" stroke-opacity="0.55" />
  <path d="M 890 200 L 890 208 L 882 208" fill="none" stroke="#34D399" stroke-width="1.2" stroke-opacity="0.55" />

  <!-- Contribution Beveled Grid Tiles -->
  {"".join(cells_svg)}

  <!-- Subtle Snake Patrol Trail -->
  <path d="{snake_path}" fill="none" stroke="#38BDF8" stroke-width="1.2" stroke-opacity="0.18" stroke-dasharray="4 6" />

  <!-- Collectible Apples / Orbs -->
  {"".join(apples_svg)}

  <!-- Tapered Snake Body & Articulated Viper Head -->
  {"".join(body_svg)}
  {snake_head_svg}

  <!-- Bottom Arcade Control Bar -->
  <g transform="translate(26, 226)">
    <!-- Mini D-Pad Icon -->
    <rect x="6" y="4" width="6" height="16" rx="1.5" fill="#1E293B" stroke="#38BDF8" stroke-width="0.6" />
    <rect x="1" y="9" width="16" height="6" rx="1.5" fill="#1E293B" stroke="#38BDF8" stroke-width="0.6" />
    <text x="26" y="16" class="mono" font-size="9.5" font-weight="600" fill="#64748B">HARSH BHADORIA · 50-WEEK ARENA</text>

    <!-- Arcade Legend -->
    <g transform="translate(620, 4)">
      <rect x="0" y="3" width="10" height="10" rx="2" fill="#0D1526" stroke="#172542" stroke-width="0.7" />
      <text x="15" y="12" class="mono" font-size="9" fill="#64748B">EMPTY</text>

      <rect x="56" y="3" width="10" height="10" rx="2" fill="#0284C7" stroke="#38BDF8" stroke-width="0.7" />
      <text x="71" y="12" class="mono" font-size="9" fill="#94A3B8">COMMIT</text>

      <rect x="116" y="3" width="10" height="10" rx="2" fill="#10B981" stroke="#6EE7B7" stroke-width="0.7" />
      <text x="131" y="12" class="mono" font-size="9" fill="#34D399">STREAK</text>

      <circle cx="182" cy="8" r="4.5" fill="#F43F5E" stroke="#FDA4AF" stroke-width="0.7" />
      <text x="192" y="12" class="mono" font-size="9" fill="#FDA4AF">APPLE +100</text>
    </g>
  </g>
</svg>
"""


def render_stats_svg(user: dict) -> str:
    cc = user["contributionsCollection"]
    total_contrib = cc["contributionCalendar"]["totalContributions"] or (
        cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    )
    repos = user["repositories"]["totalCount"]
    followers = user["followers"]["totalCount"]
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
    <linearGradient id="st-brd" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E3A5F" />
      <stop offset="50%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#1E3A5F" />
    </linearGradient>
  </defs>
  <style>
    .title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 15.5px; font-weight: 700; fill: #BAE6FD; }}
    .label {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 13px; font-weight: 600; fill: #CBD5E1; }}
    .val {{ font-family: 'SFMono-Regular', 'JetBrains Mono', Consolas, monospace; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
  </style>
  <rect x="0.8" y="0.8" width="458.4" height="193.4" rx="12" fill="url(#st-bg)" stroke="url(#st-brd)" stroke-width="1.2" />
  <circle cx="435" cy="24" r="3.5" fill="#34D399">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" />
  </circle>
  <text x="24" y="31" class="title">Harsh Bhadoria's GitHub Stats</text>
  <line x1="24" y1="44" x2="436" y2="44" stroke="#1E293B" stroke-width="1" />

  <g transform="translate(24, 58)">
    <rect width="412" height="28" rx="6" fill="#0B1120" stroke="#172542" stroke-width="0.8" />
    <circle cx="14" cy="14" r="4.5" fill="#34D399" />
    <text x="28" y="18" class="label">Contributions (Last 12 Months)</text>
    <text x="398" y="19" text-anchor="end" class="val">{total_contrib}</text>
  </g>
  <g transform="translate(24, 91)">
    <rect width="412" height="28" rx="6" fill="#0B1120" stroke="#172542" stroke-width="0.8" />
    <circle cx="14" cy="14" r="4.5" fill="#38BDF8" />
    <text x="28" y="18" class="label">Public Repositories</text>
    <text x="398" y="19" text-anchor="end" class="val">{repos}</text>
  </g>
  <g transform="translate(24, 124)">
    <rect width="412" height="28" rx="6" fill="#0B1120" stroke="#172542" stroke-width="0.8" />
    <circle cx="14" cy="14" r="4.5" fill="#818CF8" />
    <text x="28" y="18" class="label">Languages &amp; Stack Footprint</text>
    <text x="398" y="19" text-anchor="end" class="val">{lang_count}</text>
  </g>
  <g transform="translate(24, 157)">
    <rect width="412" height="28" rx="6" fill="#0B1120" stroke="#172542" stroke-width="0.8" />
    <circle cx="14" cy="14" r="4.5" fill="#BAE6FD" />
    <text x="28" y="18" class="label">GitHub Followers</text>
    <text x="398" y="19" text-anchor="end" class="val">{followers}</text>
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
    ][:5]

    shown_total = sum(s for _, s in top) or 1
    fallback = ["#38BDF8", "#0284C7", "#BAE6FD", "#818CF8", "#34D399"]
    bar_w = 412.0
    x_cur = 24.0
    rects = []
    rows = []

    for idx, (name, size) in enumerate(top):
        pct = (size / shown_total) * 100.0
        seg_w = (size / shown_total) * bar_w
        color = colors.get(name) or fallback[idx % len(fallback)]
        rects.append(f'<rect x="{x_cur:.1f}" y="54" width="{seg_w:.1f}" height="8" fill="{color}" />')
        x_cur += seg_w

        ry = 86 + idx * 22
        fill_w = max((pct / 100.0) * 210.0, 8.0)
        rows.append(
            f'<circle cx="30" cy="{ry - 4}" r="4" fill="{color}" />'
            f'<text x="42" y="{ry}" class="label">{html.escape(name)}</text>'
            f'<rect x="155" y="{ry - 8}" width="210" height="7" rx="3.5" fill="#0B1120" stroke="#172542" stroke-width="0.6" />'
            f'<rect x="155" y="{ry - 8}" width="{fill_w:.1f}" height="7" rx="3.5" fill="{color}">'
            f'<animate attributeName="width" from="0" to="{fill_w:.1f}" dur="1.1s" fill="freeze" />'
            f'</rect>'
            f'<text x="436" y="{ry}" text-anchor="end" class="pct">{pct:.1f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 195" width="460" height="195">
  <defs>
    <linearGradient id="lg-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070B14" />
      <stop offset="100%" stop-color="#0F172A" />
    </linearGradient>
    <linearGradient id="lg-brd" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1E3A5F" />
      <stop offset="50%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#1E3A5F" />
    </linearGradient>
    <clipPath id="bar-mask">
      <rect x="24" y="54" width="412" height="8" rx="4" />
    </clipPath>
  </defs>
  <style>
    .title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 15.5px; font-weight: 700; fill: #BAE6FD; }}
    .label {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 12px; font-weight: 600; fill: #F8FAFC; }}
    .pct {{ font-family: 'SFMono-Regular', 'JetBrains Mono', Consolas, monospace; font-size: 11px; font-weight: 700; fill: #94A3B8; }}
  </style>
  <rect x="0.8" y="0.8" width="458.4" height="193.4" rx="12" fill="url(#lg-bg)" stroke="url(#lg-brd)" stroke-width="1.2" />
  <text x="24" y="31" class="title">Most Used Languages</text>
  <line x1="24" y1="42" x2="436" y2="42" stroke="#1E293B" stroke-width="1" />
  <rect x="24" y="54" width="412" height="8" rx="4" fill="#1E293B" />
  <g clip-path="url(#bar-mask)">
    {"".join(rects)}
  </g>
  {"".join(rows)}
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    user = fetch_github_data()
    (OUT_DIR / "github-snake-dark.svg").write_text(
        render_arcade_snake_svg(user, light_mode=False), encoding="utf-8"
    )
    (OUT_DIR / "github-snake.svg").write_text(
        render_arcade_snake_svg(user, light_mode=True), encoding="utf-8"
    )
    (OUT_DIR / "github-stats.svg").write_text(render_stats_svg(user), encoding="utf-8")
    (OUT_DIR / "top-langs.svg").write_text(render_langs_svg(user), encoding="utf-8")
    print(f"Generated Arcade Snake & Stats SVGs in {OUT_DIR} for {USERNAME}")


if __name__ == "__main__":
    main()
