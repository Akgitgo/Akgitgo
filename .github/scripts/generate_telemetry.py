#!/usr/bin/env python3
"""Generate light and dark animated GitHub telemetry SVGs for the profile README."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any

LANG_COLORS = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "C++": "#F34B7D",
    "Shell": "#89E051",
    "Java": "#B07219",
}

THEMES = {
    "light": {
        "bg": "#FFFFFF",
        "panel": "#F6F8FA",
        "border": "#D0D7DE",
        "grid": "#E5E9EF",
        "text": "#1F2328",
        "muted": "#57606A",
        "subtle": "#6E7781",
        "accent": "#0969DA",
        "accent_soft": "#DDF4FF",
        "live": "#1A7F37",
        "bar_muted": "#D0D7DE",
    },
    "dark": {
        "bg": "#0D1117",
        "panel": "#161B22",
        "border": "#30363D",
        "grid": "#21262D",
        "text": "#F0F6FC",
        "muted": "#8B949E",
        "subtle": "#8B949E",
        "accent": "#58A6FF",
        "accent_soft": "#1F3A5F",
        "live": "#3FB950",
        "bar_muted": "#30363D",
    },
}


def http_json(url: str, token: str | None = None, payload: dict[str, Any] | None = None) -> Any:
    headers = {
        "User-Agent": "Akgitgo-Telemetry-Generator",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_via_graphql(username: str, token: str) -> dict[str, Any]:
    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          totalCount
          nodes {
            name
            stargazerCount
            forkCount
            languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name color }
              }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                contributionCount
                date
              }
            }
          }
        }
      }
    }
    """
    res = http_json("https://api.github.com/graphql", token=token, payload={"query": query, "variables": {"login": username}})
    if "errors" in res:
        raise RuntimeError(f"GraphQL error: {res['errors']}")
    user = res["data"]["user"]
    repos = user["repositories"]["nodes"]

    lang_bytes: dict[str, int] = defaultdict(int)
    lang_colors: dict[str, str] = {}
    stars = 0
    forks = 0
    for r in repos:
        stars += int(r.get("stargazerCount", 0))
        forks += int(r.get("forkCount", 0))
        for edge in (r.get("languages") or {}).get("edges") or []:
            name = edge["node"]["name"]
            color = edge["node"].get("color") or LANG_COLORS.get(name, "#8B949E")
            lang_bytes[name] += int(edge["size"])
            lang_colors[name] = color

    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"][-16:]
    weekly_counts = [
        sum(int(d["contributionCount"]) for d in w["contributionDays"])
        for w in weeks
    ]

    return {
        "source": "graphql",
        "public_repos": int(user["repositories"]["totalCount"]),
        "stars": stars,
        "forks": forks,
        "followers": int(user["followers"]["totalCount"]),
        "total_contributions": int(cal["totalContributions"]),
        "commits": int(user["contributionsCollection"]["totalCommitContributions"]),
        "prs": int(user["contributionsCollection"]["totalPullRequestContributions"]),
        "weekly_counts": weekly_counts,
        "lang_bytes": dict(lang_bytes),
        "lang_colors": lang_colors,
    }


def fetch_via_rest(username: str, token: str | None) -> dict[str, Any]:
    user = http_json(f"https://api.github.com/users/{username}", token=token)
    repos = http_json(f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated", token=token)
    non_fork = [r for r in repos if not r.get("fork")]

    lang_counts: dict[str, int] = defaultdict(int)
    stars = 0
    forks = 0
    for r in non_fork:
        stars += int(r.get("stargazers_count", 0))
        forks += int(r.get("forks_count", 0))
        lang = r.get("language")
        if lang:
            lang_counts[lang] += max(int(r.get("size", 1)), 1)

    events = http_json(f"https://api.github.com/users/{username}/events/public?per_page=100", token=token)
    now = dt.datetime.now(dt.timezone.utc).date()
    buckets = [0] * 16
    for ev in events:
        created = ev.get("created_at")
        if not created:
            continue
        ev_date = dt.datetime.fromisoformat(created.replace("Z", "+00:00")).date()
        delta_weeks = (now - ev_date).days // 7
        if 0 <= delta_weeks < 16:
            buckets[15 - delta_weeks] += 1

    return {
        "source": "rest",
        "public_repos": int(user.get("public_repos", len(non_fork))),
        "stars": stars,
        "forks": forks,
        "followers": int(user.get("followers", 0)),
        "total_contributions": sum(buckets),
        "commits": sum(buckets),
        "prs": 0,
        "weekly_counts": buckets,
        "lang_bytes": dict(lang_counts),
        "lang_colors": {k: LANG_COLORS.get(k, "#8B949E") for k in lang_counts},
    }


def build_svg(metrics: dict[str, Any], theme_name: str, username: str) -> str:
    t = THEMES[theme_name]
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")

    # Language breakdown (top 5)
    total_lang = sum(metrics["lang_bytes"].values()) or 1
    sorted_langs = sorted(metrics["lang_bytes"].items(), key=lambda kv: kv[1], reverse=True)
    top_langs = sorted_langs[:5]

    # Weekly bars (16 weeks)
    weekly = metrics["weekly_counts"] or [0] * 16
    if len(weekly) < 16:
        weekly = ([0] * (16 - len(weekly))) + weekly
    max_w = max(max(weekly), 1)

    bar_area_x = 286
    bar_area_y = 88
    bar_area_w = 304
    bar_area_h = 98
    step = bar_area_w / 16.0
    bar_w = 11.0

    bars_svg = []
    line_pts = []
    for idx, val in enumerate(weekly):
        ratio = val / max_w
        h = max(round(ratio * (bar_area_h - 10), 1), 3.0) if val > 0 else 2.5
        bx = round(bar_area_x + idx * step + (step - bar_w) / 2, 1)
        by = round(bar_area_y + bar_area_h - h, 1)
        delay = round(idx * 0.055, 3)
        fill = t["accent"] if val > 0 else t["bar_muted"]
        opacity = round(0.45 + 0.55 * ratio, 2) if val > 0 else 0.45
        bars_svg.append(
            f'<rect x="{bx}" y="{by}" width="{bar_w}" height="{h}" rx="3" '
            f'fill="{fill}" opacity="{opacity}" '
            f'style="transform-origin: {bx}px {bar_area_y + bar_area_h}px; '
            f'animation: barRise 0.8s cubic-bezier(0.16, 1, 0.3, 1) {delay}s both;"/>'
        )
        cx = round(bx + bar_w / 2, 1)
        cy = round(by - 4, 1)
        line_pts.append((cx, cy))

    path_d = "M " + " L ".join(f"{x} {y}" for x, y in line_pts)

    # Top language stacked bar + legend
    stack_x = 636
    stack_y = 88
    stack_w = 212
    stack_segments = []
    legend_rows = []
    cursor_x = float(stack_x)
    top_total = sum(v for _, v in top_langs) or 1

    for i, (lang, size) in enumerate(top_langs):
        pct = (size / total_lang) * 100.0
        seg_w = (size / top_total) * stack_w
        color = metrics["lang_colors"].get(lang) or LANG_COLORS.get(lang, "#8B949E")
        if i == len(top_langs) - 1:
            seg_w = max((stack_x + stack_w) - cursor_x, 2.0)
        delay = round(0.1 + i * 0.08, 2)
        stack_segments.append(
            f'<rect x="{round(cursor_x, 1)}" y="{stack_y}" width="{round(seg_w, 1)}" height="8" '
            f'fill="{color}" style="transform-origin: {stack_x}px {stack_y}px; '
            f'animation: growX 0.9s cubic-bezier(0.16, 1, 0.3, 1) {delay}s both;"/>'
        )
        cursor_x += seg_w

        ly = 122 + i * 24
        safe_lang = html.escape(lang)
        legend_rows.append(
            f'<circle cx="642" cy="{ly - 3.5}" r="4" fill="{color}"/>'
            f'<text x="654" y="{ly}" class="lang-name">{safe_lang}</text>'
            f'<text x="848" y="{ly}" text-anchor="end" class="lang-pct">{pct:.1f}%</text>'
        )

    # Metrics summary
    if metrics["source"] == "graphql":
        stat1_label = "CONTRIBUTIONS (1Y)"
        stat1_val = str(metrics["total_contributions"])
        stat2_label = "COMMITS / PRS (1Y)"
        stat2_val = f'{metrics["commits"]} / {metrics["prs"]}'
    else:
        stat1_label = "PUBLIC REPOS"
        stat1_val = str(metrics["public_repos"])
        stat2_label = "STARS / FORKS"
        stat2_val = f'{metrics["stars"]} / {metrics["forks"]}'

    stat3_label = "REPOS / FOLLOWERS"
    stat3_val = f'{metrics["public_repos"]} / {metrics["followers"]}'

    active_weeks = sum(1 for w in weekly if w > 0)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 248" width="100%" role="img" aria-label="GitHub engineering telemetry for {html.escape(username)}">
  <title>GitHub Engineering Telemetry — {html.escape(username)}</title>
  <style>
    .bg {{ fill: {t["bg"]}; stroke: {t["border"]}; stroke-width: 1; }}
    .panel {{ fill: {t["panel"]}; }}
    .divider {{ stroke: {t["border"]}; stroke-width: 1; }}
    .grid {{ stroke: {t["grid"]}; stroke-width: 0.8; }}
    .eyebrow {{ font: 600 10.5px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {t["muted"]}; letter-spacing: 1.1px; }}
    .meta {{ font: 400 10px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {t["subtle"]}; }}
    .stat-label {{ font: 600 10px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {t["muted"]}; letter-spacing: 0.7px; }}
    .stat-val {{ font: 700 22px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; fill: {t["text"]}; }}
    .lang-name {{ font: 500 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; fill: {t["text"]}; }}
    .lang-pct {{ font: 500 11.5px ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; fill: {t["muted"]}; }}
    .live-dot {{ fill: {t["live"]}; }}
    .live-ring {{ fill: none; stroke: {t["live"]}; stroke-width: 1.4; transform-origin: 31px 28px; animation: ping 2.6s ease-out infinite; }}
    .curve {{ fill: none; stroke: {t["accent"]}; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; opacity: 0.75; }}
    .tracer {{ fill: {t["accent"]}; }}
    .tracer-halo {{ fill: none; stroke: {t["accent"]}; stroke-width: 1.2; opacity: 0.45; }}

    @keyframes barRise {{
      0% {{ transform: scaleY(0.05); opacity: 0; }}
      100% {{ transform: scaleY(1); }}
    }}
    @keyframes growX {{
      0% {{ transform: scaleX(0); }}
      100% {{ transform: scaleX(1); }}
    }}
    @keyframes ping {{
      0% {{ transform: scale(1); opacity: 0.8; }}
      80%, 100% {{ transform: scale(2.3); opacity: 0; }}
    }}
  </style>

  <defs>
    <clipPath id="telClip-{theme_name}">
      <rect x="1" y="1" width="878" height="246" rx="14"/>
    </clipPath>
    <clipPath id="langBarClip-{theme_name}">
      <rect x="{stack_x}" y="{stack_y}" width="{stack_w}" height="8" rx="4"/>
    </clipPath>
    <path id="trendPath-{theme_name}" d="{path_d}"/>
  </defs>

  <g clip-path="url(#telClip-{theme_name})">
    <rect x="1" y="1" width="878" height="246" rx="14" class="bg"/>
    <rect x="1" y="1" width="878" height="48" class="panel"/>
    <line x1="1" y1="49" x2="879" y2="49" class="divider"/>

    <!-- Header -->
    <circle cx="31" cy="28" r="4" class="live-ring"/>
    <circle cx="31" cy="28" r="3.5" class="live-dot"/>
    <text x="44" y="31.5" class="eyebrow">GITHUB TELEMETRY // {html.escape(username.upper())}</text>
    <text x="852" y="31.5" text-anchor="end" class="meta">SYNCED {updated}</text>

    <!-- Column Dividers -->
    <line x1="258" y1="49" x2="258" y2="247" class="divider"/>
    <line x1="612" y1="49" x2="612" y2="247" class="divider"/>

    <!-- Zone 1: Key Metrics -->
    <text x="28" y="74" class="stat-label">{stat1_label}</text>
    <text x="28" y="100" class="stat-val">{stat1_val}</text>

    <line x1="28" y1="116" x2="232" y2="116" class="grid"/>
    <text x="28" y="138" class="stat-label">{stat2_label}</text>
    <text x="28" y="164" class="stat-val">{stat2_val}</text>

    <line x1="28" y1="180" x2="232" y2="180" class="grid"/>
    <text x="28" y="202" class="stat-label">{stat3_label}</text>
    <text x="28" y="228" class="stat-val">{stat3_val}</text>

    <!-- Zone 2: 16-Week Velocity -->
    <text x="286" y="74" class="eyebrow">16-WEEK ACTIVITY CADENCE</text>
    <text x="588" y="74" text-anchor="end" class="meta">{active_weeks}/16 ACTIVE WKS</text>

    <line x1="286" y1="118" x2="588" y2="118" class="grid"/>
    <line x1="286" y1="152" x2="588" y2="152" class="grid"/>
    <line x1="286" y1="186" x2="588" y2="186" class="divider"/>

    {''.join(bars_svg)}
    <use href="#trendPath-{theme_name}" class="curve"/>
    <circle r="3" class="tracer">
      <animateMotion dur="5s" repeatCount="indefinite">
        <mpath href="#trendPath-{theme_name}"/>
      </animateMotion>
    </circle>
    <circle r="5.5" class="tracer-halo">
      <animateMotion dur="5s" repeatCount="indefinite">
        <mpath href="#trendPath-{theme_name}"/>
      </animateMotion>
    </circle>

    <text x="286" y="208" class="meta">16 WEEKS AGO</text>
    <text x="588" y="208" text-anchor="end" class="meta">NOW</text>
    <text x="286" y="229" class="meta">SOURCE: GITHUB {metrics["source"].upper()} API</text>

    <!-- Zone 3: Language Footprint -->
    <text x="636" y="74" class="eyebrow">LANGUAGE FOOTPRINT</text>
    <rect x="{stack_x}" y="{stack_y}" width="{stack_w}" height="8" rx="4" fill="{t["bar_muted"]}" opacity="0.35"/>
    <g clip-path="url(#langBarClip-{theme_name})">
      {''.join(stack_segments)}
    </g>
    {''.join(legend_rows)}
  </g>
</svg>
'''


def main() -> int:
    username = os.environ.get("GITHUB_USERNAME", "Akgitgo")
    token = os.environ.get("GITHUB_TOKEN") or None
    out_dir = Path(os.environ.get("TELEMETRY_OUT_DIR", "dist"))
    out_dir.mkdir(parents=True, exist_ok=True)

    metrics: dict[str, Any] | None = None
    if token:
        try:
            metrics = fetch_via_graphql(username, token)
        except Exception as exc:
            print(f"GraphQL fallback triggered: {exc}", file=sys.stderr)

    if metrics is None:
        metrics = fetch_via_rest(username, token)

    for theme_name in ("light", "dark"):
        svg = build_svg(metrics, theme_name, username)
        target = out_dir / f"telemetry-{theme_name}.svg"
        target.write_text(svg, encoding="utf-8")
        print(f"Wrote {target} ({len(svg)} bytes)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
