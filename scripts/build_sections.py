#!/usr/bin/env python3
"""Build crisp section-header SVG banners for Om's profile README."""

import pathlib

from gh import BG0, BG1, CYAN, EMERALD, LINE, MINT, TEAL, esc

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "assets" / "sections"
W, H = 860, 78

SECTIONS = [
    (
        "about", "About Me", "WHO I AM & WHAT I BUILD", MINT,
        '<circle cx="12" cy="8.5" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<path d="M4.2 20.5c0-4.3 3.5-6.6 7.8-6.6s7.8 2.3 7.8 6.6" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    ),
    (
        "stack", "Tech Stack", "LANGUAGES, FRAMEWORKS & TOOLING", CYAN,
        '<path d="M12 2.6 22 8l-10 5.4L2 8z" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linejoin="round"/>'
        '<path d="M2 12.8 12 18.2l10-5.4M2 17.2 12 22.4l10-5.2" fill="none" '
        'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    (
        "projects", "Featured Projects", "REAL-WORLD APPS & FINTECH SYSTEMS", TEAL,
        '<rect x="3" y="4" width="18" height="16" rx="3" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<path d="m8 10 3 2.5L8 15M13 15h3.5" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    (
        "stats", "By the Numbers", "LIVE GITHUB ACTIVITY & LANGUAGES", EMERALD,
        '<path d="M4 20V11M10 20V4M16 20v-7M22 20H2" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round"/>',
    ),
    (
        "snake", "Contribution Snake", "DAILY COMMIT GRAPH PLAYBACK", "#F59E0B",
        '<path d="M3 16c3 0 3-8 6-8s3 8 6 8 3-8 6-8" fill="none" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round"/>'
        '<circle cx="21" cy="8" r="1.8" fill="currentColor"/>',
    ),
    (
        "connect", "Connect", "INTERNSHIPS, COLLABS & OPEN SOURCE", CYAN,
        '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.5 1.5" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
        '<path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.5-1.5" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    ),
]


def render(slug: str, title: str, kicker: str, accent: str, glyph: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
     role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="bg-{slug}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="{BG0}"/>
    </linearGradient>
    <linearGradient id="rule-{slug}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="55%" stop-color="{accent}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .t {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 23px; font-weight: 800; fill: #F0F6FC; letter-spacing: -0.3px; }}
      .k {{ font-family: "JetBrains Mono","SFMono-Regular",Consolas,monospace; font-size: 10px; font-weight: 700; fill: {accent}; letter-spacing: 2.2px; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="url(#bg-{slug})" stroke="{LINE}"/>
  <rect x="0.5" y="14" width="4" height="{H - 28}" rx="2" fill="{accent}"/>
  <rect x="20" y="17" width="44" height="44" rx="11" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>
  <g transform="translate(30, 27)" color="{accent}">{glyph}</g>
  <text x="80" y="34" class="k">{esc(kicker)}</text>
  <text x="80" y="60" class="t">{esc(title)}</text>
  <rect x="80" y="{H - 9}" width="{W - 104}" height="2" rx="1" fill="url(#rule-{slug})"/>
</svg>
'''


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for slug, title, kicker, accent, glyph in SECTIONS:
        path = OUT_DIR / f"{slug}.svg"
        path.write_text(render(slug, title, kicker, accent, glyph), encoding="utf-8")
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
