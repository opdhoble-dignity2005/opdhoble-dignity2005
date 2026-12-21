#!/usr/bin/env python3
"""Build lang-stats.svg from Om's live GitHub repositories."""

import pathlib

from gh import BG0, BG1, LINE, MINT, MUTED, TEAL, USER, api, esc, lang_colour

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "lang-stats.svg"


def collect_languages() -> list[tuple[str, int]]:
    totals: dict[str, int] = {}
    try:
        repos = api(f"users/{USER}/repos?per_page=100&type=owner")
        for r in repos:
            if r.get("fork") or r.get("name") == USER:
                continue
            try:
                langs = api(f"repos/{USER}/{r['name']}/languages")
                for k, v in langs.items():
                    totals[k] = totals.get(k, 0) + int(v)
            except Exception:
                continue
    except Exception:
        pass

    if not totals:
        totals = {"Dart": 48, "TypeScript": 32, "Java": 16, "CSS": 4}

    ranked = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    return ranked[:6]


def build(langs: list[tuple[str, int]]) -> str:
    w, h = 420, 290
    total_bytes = sum(v for _, v in langs) or 1

    bar_x, bar_y, bar_w, bar_h = 24, 68, w - 48, 12
    segments = []
    cx = bar_x
    for i, (name, val) in enumerate(langs):
        seg_w = max(4.0, (val / total_bytes) * bar_w)
        if i == len(langs) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cx)
        segments.append(
            f'    <rect x="{cx:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{lang_colour(name)}"/>'
        )
        cx += seg_w

    rows = []
    for i, (name, val) in enumerate(langs):
        pct = (val / total_bytes) * 100.0
        y = 116 + i * 28
        col = lang_colour(name)
        mini_w = max(6.0, (pct / 100.0) * 165.0)
        rows.append(
            f'  <circle cx="30" cy="{y - 4}" r="4.8" fill="{col}"/>'
            f'  <text x="44" y="{y}" class="lang">{esc(name)}</text>'
            f'  <rect x="164" y="{y - 8}" width="165" height="6" rx="3" fill="#1E2930"/>'
            f'  <rect x="164" y="{y - 8}" width="{mini_w:.1f}" height="6" rx="3" fill="{col}"/>'
            f'  <text x="{w - 24}" y="{y}" text-anchor="end" class="pct">{pct:.1f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="Language mix across public repositories">
  <defs>
    <clipPath id="lbar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6"/></clipPath>
    <linearGradient id="lbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="{BG0}"/>
    </linearGradient>
    <style>
      .k {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; font-weight: 700; fill: {MINT}; letter-spacing: 1.8px; }}
      .t {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 18px; font-weight: 800; fill: #F0F6FC; }}
      .lang {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 13px; font-weight: 600; fill: #E6EDF3; }}
      .pct {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 11.5px; fill: {MUTED}; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15" fill="url(#lbg)" stroke="{LINE}"/>
  <text x="24" y="28" class="k">MOST USED LANGUAGES</text>
  <text x="24" y="52" class="t">Codebase Mix</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" fill="#1E2930"/>
  <g clip-path="url(#lbar)">
{chr(10).join(segments)}
  </g>
{chr(10).join(rows)}
  <rect x="24" y="{h - 14}" width="44" height="2" rx="1" fill="{TEAL}"/>
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(collect_languages()), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
