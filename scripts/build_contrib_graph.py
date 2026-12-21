#!/usr/bin/env python3
"""Build contrib-graph.svg — a 52-week emerald-teal GitHub contribution heatmap."""

import datetime as dt
import pathlib

from gh import BG0, BG1, LINE, MINT, MUTED, USER, esc, graphql

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "contrib-graph.svg"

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
            weekday
          }
        }
      }
    }
  }
}
"""

PALETTE = ["#161B22", "#0E4429", "#0F766E", "#14B8A6", "#5EEAD4"]


def level_colour(count: int, max_count: int) -> str:
    if count <= 0:
        return PALETTE[0]
    if max_count <= 4:
        return PALETTE[min(4, count)]
    ratio = count / max_count
    if ratio <= 0.25:
        return PALETTE[1]
    if ratio <= 0.5:
        return PALETTE[2]
    if ratio <= 0.75:
        return PALETTE[3]
    return PALETTE[4]


def fetch_calendar() -> tuple[int, list[list[dict]]]:
    try:
        data = graphql(QUERY, {"login": USER})
        cal = data["user"]["contributionsCollection"]["contributionCalendar"]
        return int(cal["totalContributions"]), cal["weeks"]
    except Exception:
        return 0, []


def build(total: int, weeks: list[list[dict]]) -> str:
    w, h = 860, 186
    cell = 11.5
    gap = 3.2
    step = cell + gap
    origin_x = 42
    origin_y = 60

    all_counts = [d["contributionCount"] for wk in weeks for d in wk["contributionDays"]]
    max_count = max(all_counts) if all_counts else 1

    rects = []
    month_labels = []
    last_month = None
    display_weeks = weeks[-53:] if weeks else []

    for wi, wk in enumerate(display_weeks):
        x = origin_x + wi * step
        days = wk["contributionDays"]
        if days:
            d0 = dt.date.fromisoformat(days[0]["date"])
            if d0.month != last_month and wi < len(display_weeks) - 2:
                month_labels.append(
                    f'  <text x="{x:.1f}" y="{origin_y - 9}" class="ml">{esc(d0.strftime("%b"))}</text>'
                )
                last_month = d0.month
        for d in days:
            wd = int(d["weekday"])
            y = origin_y + wd * step
            col = level_colour(int(d["contributionCount"]), max_count)
            rects.append(
                f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{col}">'
                f'<title>{esc(d["date"])}: {d["contributionCount"]} contributions</title></rect>'
            )

    legend = []
    lx = w - 134
    for i, col in enumerate(PALETTE):
        legend.append(
            f'  <rect x="{lx + i * 14}" y="22" width="10" height="10" rx="2" fill="{col}"/>'
        )

    day_labels = [
        (1, "Mon"),
        (3, "Wed"),
        (5, "Fri"),
    ]
    days_svg = "".join(
        f'  <text x="14" y="{origin_y + wd * step + 9.5:.1f}" class="ml">{lbl}</text>'
        for wd, lbl in day_labels
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="Contribution calendar for the last year">
  <defs>
    <linearGradient id="hbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="{BG0}"/>
    </linearGradient>
    <style>
      .t {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 14.5px; font-weight: 700; fill: #E6EDF3; }}
      .c {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 12px; fill: {MINT}; }}
      .ml {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; fill: {MUTED}; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="url(#hbg)" stroke="{LINE}"/>
  <text x="20" y="31" class="t">Contribution Calendar <tspan class="c">&#183; {total} in the last year</tspan></text>
  <text x="{lx - 30}" y="31" class="ml">Less</text>
{chr(10).join(legend)}
  <text x="{lx + 74}" y="31" class="ml">More</text>
{chr(10).join(month_labels)}
{days_svg}
{chr(10).join(rects)}
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(*fetch_calendar()), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
