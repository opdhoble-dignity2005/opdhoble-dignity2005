#!/usr/bin/env python3
"""Build featured project SVG cards and the full project index table."""

import pathlib

from gh import BG0, BG1, CYAN, EMERALD, LINE, MINT, MUTED, TEAL, USER, api, esc, lang_colour, wrap

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
CARDS_DIR = ASSETS / "cards"

FEATURED = [
    {
        "repo": "fairshare",
        "title": "FairShare",
        "kicker": "MOBILE · FINTECH",
        "accent": TEAL,
        "badge": "CI/CD ✓",
        "fallback_lang": "Dart",
        "desc": "Offline-first Flutter group expense splitter with an exact bitmask-DP minimum-transaction solver, UPI Pay deep links, and automated GitHub Actions builds.",
        "tags": ["Flutter", "Dart", "Bitmask DP", "UPI"],
    },
    {
        "repo": "attendflow",
        "title": "AttendFlow",
        "kicker": "MOBILE · UTILITY",
        "accent": "#6366F1",
        "badge": "CI/CD ✓",
        "fallback_lang": "Dart",
        "desc": "Offline-first Flutter attendance tracker with exact integer bunk & recovery math, a live What-If simulator, custom targets, and shareable reports.",
        "tags": ["Flutter", "Dart", "Exact Math", "CI/CD"],
    },
    {
        "repo": "budget-planner",
        "title": "Budget Planner",
        "kicker": "FULL-STACK WEB",
        "accent": CYAN,
        "badge": "ACTIVE",
        "fallback_lang": "TypeScript",
        "desc": "Next.js 16 + Prisma 7 + PostgreSQL expense tracker with REST APIs, raw-SQL category/month analytics, interactive charts, and monthly budgets.",
        "tags": ["Next.js", "Prisma", "PostgreSQL"],
    },
    {
        "repo": "forage-midas",
        "title": "Midas Core",
        "kicker": "BACKEND · FINTECH",
        "accent": "#F59E0B",
        "badge": "JPMC FORAGE",
        "fallback_lang": "Java",
        "desc": "Project repo for the JPMorgan Chase Advanced Software Engineering Forage program covering transaction processing and backend engineering.",
        "tags": ["Java", "Backend", "Fintech"],
    },
]


def fetch_repo_meta(name: str, fallback_lang: str) -> dict:
    try:
        data = api(f"repos/{USER}/{name}")
        return {
            "stars": int(data.get("stargazers_count", 0)),
            "lang": data.get("language") or fallback_lang,
            "forks": int(data.get("forks_count", 0)),
        }
    except Exception:
        return {"stars": 0, "lang": fallback_lang, "forks": 0}


def render_card(item: dict, meta: dict) -> str:
    w, h = 420, 206
    accent = item["accent"]
    lang = meta["lang"]
    lcol = lang_colour(lang)
    stars = meta["stars"]

    lines = wrap(item["desc"], w - 44, 12.6)[:3]
    desc_svg = "\n".join(
        f'  <text x="22" y="{102 + i * 19}" class="desc">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )

    tx = 22
    tag_svg = []
    for tag in item["tags"][:4]:
        tw = len(tag) * 6.8 + 16
        tag_svg.append(
            f'  <rect x="{tx}" y="162" width="{tw:.0f}" height="22" rx="6" '
            f'fill="{accent}" fill-opacity="0.11" stroke="{accent}" stroke-opacity="0.35"/>'
            f'  <text x="{tx + tw / 2:.1f}" y="177" text-anchor="middle" class="tag" fill="{accent}">{esc(tag)}</text>'
        )
        tx += tw + 7

    bw = len(item["badge"]) * 7.2 + 18
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="{esc(item['title'])} — {esc(lang)}">
  <defs>
    <linearGradient id="cbg-{item['repo']}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="{BG0}"/>
    </linearGradient>
    <style>
      .k {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; font-weight: 700; fill: {accent}; letter-spacing: 1.6px; }}
      .t {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 20px; font-weight: 800; fill: #F0F6FC; letter-spacing: -0.3px; }}
      .desc {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 12.6px; fill: {MUTED}; }}
      .tag {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 10px; font-weight: 600; }}
      .meta {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 10.5px; fill: #C9D1D9; }}
      .bdg {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; font-weight: 700; fill: {EMERALD}; letter-spacing: 0.7px; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15" fill="url(#cbg-{item['repo']})" stroke="{LINE}"/>
  <rect x="0.5" y="0.5" width="{w - 1}" height="4" rx="2" fill="{accent}"/>

  <text x="22" y="34" class="k">{esc(item['kicker'])}</text>
  <rect x="{w - 22 - bw:.0f}" y="20" width="{bw:.0f}" height="20" rx="10" fill="{EMERALD}" fill-opacity="0.14" stroke="{EMERALD}" stroke-opacity="0.45"/>
  <text x="{w - 22 - bw / 2:.1f}" y="33.5" text-anchor="middle" class="bdg">{esc(item['badge'])}</text>

  <text x="22" y="64" class="t">{esc(item['title'])}</text>
  <line x1="22" y1="78" x2="{w - 22}" y2="78" stroke="{LINE}"/>

{desc_svg}

{chr(10).join(tag_svg)}

  <circle cx="{w - 88}" cy="173" r="4.5" fill="{lcol}"/>
  <text x="{w - 78}" y="177" class="meta">{esc(lang)}</text>
  <text x="{w - 22}" y="196" text-anchor="end" font-family="JetBrains Mono,Consolas,monospace" font-size="9.5" fill="#5E6E78">&#9733; {stars}</text>
</svg>
'''


def render_index(metas: dict[str, dict]) -> str:
    w, h = 860, 245
    rows_data = [
        ("fairshare", "FairShare", "Mobile · Fintech", "Flutter · Dart", "CI/CD ✓", TEAL),
        ("attendflow", "AttendFlow", "Mobile · Utility", "Flutter · Dart", "CI/CD ✓", "#6366F1"),
        ("budget-planner", "Budget Planner", "Full-Stack Web", "Next.js · Prisma · PG", "Active", CYAN),
        ("forage-midas", "Midas Core", "Backend · Fintech", "Java · JPMC Forage", "Complete", "#F59E0B"),
        ("learn-git", "Learn Git", "Foundations", "Git & GitHub", "Archive", MUTED),
    ]

    rows_svg = []
    for i, (slug, name, domain, stack, status, scol) in enumerate(rows_data):
        y = 88 + i * 31
        if i % 2 == 1:
            rows_svg.append(
                f'  <rect x="16" y="{y - 20}" width="{w - 32}" height="30" rx="6" fill="#FFFFFF" fill-opacity="0.025"/>'
            )
        stars = metas.get(slug, {}).get("stars", 0)
        rows_svg.append(
            f'  <circle cx="34" cy="{y - 5}" r="4" fill="{scol}"/>'
            f'  <text x="48" y="{y}" class="name">{esc(name)}</text>'
            f'  <text x="245" y="{y}" class="cell">{esc(domain)}</text>'
            f'  <text x="460" y="{y}" class="stack">{esc(stack)}</text>'
            f'  <text x="705" y="{y}" class="cell">&#9733; {stars}</text>'
            f'  <text x="828" y="{y}" text-anchor="end" class="status" fill="{scol}">{esc(status)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="Project index table">
  <defs>
    <style>
      .hdr {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 10.5px; font-weight: 700; fill: {MINT}; letter-spacing: 1.4px; }}
      .name {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 13.5px; font-weight: 700; fill: #F0F6FC; }}
      .cell {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 12.5px; fill: {MUTED}; }}
      .stack {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 11.5px; fill: #C9D1D9; }}
      .status {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 11px; font-weight: 700; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG1}" stroke="{LINE}"/>
  <text x="48" y="38" class="hdr">REPOSITORY</text>
  <text x="245" y="38" class="hdr">DOMAIN</text>
  <text x="460" y="38" class="hdr">STACK</text>
  <text x="705" y="38" class="hdr">STARS</text>
  <text x="828" y="38" text-anchor="end" class="hdr">STATUS</text>
  <line x1="20" y1="52" x2="{w - 20}" y2="52" stroke="{LINE}"/>
{chr(10).join(rows_svg)}
</svg>
'''


def main() -> None:
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    metas = {}
    for item in FEATURED:
        meta = fetch_repo_meta(item["repo"], item["fallback_lang"])
        metas[item["repo"]] = meta
        out = CARDS_DIR / f"{item['repo']}.svg"
        out.write_text(render_card(item, meta), encoding="utf-8")
        print(f"wrote {out}")
    metas["learn-git"] = fetch_repo_meta("learn-git", "Markdown")
    idx_out = ASSETS / "project-index.svg"
    idx_out.write_text(render_index(metas), encoding="utf-8")
    print(f"wrote {idx_out}")


if __name__ == "__main__":
    main()
