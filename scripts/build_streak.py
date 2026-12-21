#!/usr/bin/env python3
"""Build streak.svg showing live total contributions, current streak & longest streak."""

import datetime as dt
import pathlib

from gh import BG0, BG1, CYAN, EMERALD, LINE, MINT, MUTED, TEAL, USER, graphql

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "streak.svg"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def compute_stats() -> tuple[int, int, int, int]:
    try:
        data = graphql(QUERY, {"login": USER})
        cal = data["user"]["contributionsCollection"]["contributionCalendar"]
        total = int(cal["totalContributions"])
        days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    except Exception:
        return (0, 0, 0, 0)

    longest = 0
    run = 0
    for d in days:
        if d["contributionCount"] > 0:
            run += 1
            longest = max(longest, run)
        else:
            run = 0

    current = 0
    for i in range(len(days) - 1, -1, -1):
        cnt = days[i]["contributionCount"]
        if cnt > 0:
            current += 1
        else:
            # Allow today (last day) to still be 0 without breaking streak
            if i == len(days) - 1:
                continue
            break

    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    return (total, current, longest, active_days)


def build(total: int, current: int, longest: int, active_days: int) -> str:
    w, h = 420, 290
    cx, cy, r = w / 2, 134, 56
    circ = 2 * 3.14159265 * r
    pct = min(1.0, active_days / 60.0) if active_days > 0 else 0.08
    dash = circ * pct
    today = dt.date.today().strftime("%b %d, %Y")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="GitHub contribution streak">
  <defs>
    <linearGradient id="sbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="{BG0}"/>
    </linearGradient>
    <linearGradient id="sring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{TEAL}"/>
      <stop offset="55%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{MINT}"/>
    </linearGradient>
    <style>
      .k {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; font-weight: 700; fill: {MINT}; letter-spacing: 1.8px; }}
      .t {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 18px; font-weight: 800; fill: #F0F6FC; }}
      .big {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 32px; font-weight: 800; fill: #FFFFFF; }}
      .sub {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; fill: {MUTED}; letter-spacing: 1.2px; }}
      .val {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 21px; font-weight: 800; fill: #E6EDF3; }}
      .lbl {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 11px; fill: {MUTED}; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15" fill="url(#sbg)" stroke="{LINE}"/>
  <text x="24" y="28" class="k">ACTIVITY &amp; STREAK</text>
  <text x="24" y="52" class="t">Contribution Pulse</text>
  <text x="{w - 24}" y="28" text-anchor="end" class="sub">{today}</text>

  <!-- Ring gauge for current streak -->
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1E2930" stroke-width="10"/>
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#sring)" stroke-width="10"
          stroke-linecap="round" stroke-dasharray="{dash:.1f} {circ:.1f}"
          transform="rotate(-90 {cx} {cy})"/>
  <text x="{cx}" y="{cy + 6}" text-anchor="middle" class="big">{current}</text>
  <text x="{cx}" y="{cy + 25}" text-anchor="middle" class="sub">DAY STREAK</text>

  <line x1="24" y1="208" x2="{w - 24}" y2="208" stroke="{LINE}"/>

  <text x="84" y="236" text-anchor="middle" class="val" fill="{TEAL}">{total}</text>
  <text x="84" y="254" text-anchor="middle" class="lbl">Contributions</text>

  <line x1="150" y1="220" x2="150" y2="262" stroke="{LINE}"/>

  <text x="210" y="236" text-anchor="middle" class="val" fill="{CYAN}">{longest}</text>
  <text x="210" y="254" text-anchor="middle" class="lbl">Longest Streak</text>

  <line x1="270" y1="220" x2="270" y2="262" stroke="{LINE}"/>

  <text x="336" y="236" text-anchor="middle" class="val" fill="{EMERALD}">{active_days}</text>
  <text x="336" y="254" text-anchor="middle" class="lbl">Active Days</text>
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(*compute_stats()), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
