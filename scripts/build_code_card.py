#!/usr/bin/env python3
"""Build about-code.svg and about-list.svg cards."""

import pathlib

from gh import BG0, BG1, CYAN, EMERALD, LINE, MINT, MUTED, TEAL, TEXT, esc

OUT_DIR = pathlib.Path(__file__).resolve().parent.parent / "assets"


def build_code_card() -> str:
    w, h = 860, 286
    rows = [
        [(TEAL, "const "), (CYAN, "om"), (TEXT, " = {")],
        [(TEXT, "  "), (MINT, "name"), (TEXT, ": "), ("#A5D6FF", '"Om Prafull Dhoble"'), (TEXT, ",")],
        [(TEXT, "  "), (MINT, "location"), (TEXT, ": "), ("#A5D6FF", '"Mumbai, India"'), (TEXT, ",")],
        [(TEXT, "  "), (MINT, "languages"), (TEXT, ": ["), ("#A5D6FF", '"TypeScript"'), (TEXT, ", "), ("#A5D6FF", '"Dart"'), (TEXT, ", "), ("#A5D6FF", '"Java"'), (TEXT, ", "), ("#A5D6FF", '"Python"'), (TEXT, "],")],
        [(TEXT, "  "), (MINT, "stack"), (TEXT, ": ["), ("#A5D6FF", '"Next.js"'), (TEXT, ", "), ("#A5D6FF", '"Flutter"'), (TEXT, ", "), ("#A5D6FF", '"Prisma"'), (TEXT, ", "), ("#A5D6FF", '"PostgreSQL"'), (TEXT, "],")],
        [(TEXT, "  "), (MINT, "focus"), (TEXT, ": ["), ("#A5D6FF", '"Full-Stack Web"'), (TEXT, ", "), ("#A5D6FF", '"Offline-First Mobile"'), (TEXT, ", "), ("#A5D6FF", '"Fintech Systems"'), (TEXT, "],")],
        [(TEXT, "  "), (MINT, "engineering"), (TEXT, ": "), ("#A5D6FF", '"Exact integer math, clean architecture, automated CI/CD"'), (TEXT, ",")],
        [(TEXT, "  "), (MINT, "openTo"), (TEXT, ": "), ("#A5D6FF", '"Internships & open-source collaboration"'), (TEXT, ",")],
        [(TEXT, "};")],
    ]

    lines_svg = []
    for idx, tokens in enumerate(rows, start=1):
        y = 68 + (idx - 1) * 23
        spans = "".join(f'<tspan fill="{col}">{esc(txt)}</tspan>' for col, txt in tokens)
        lines_svg.append(
            f'  <text x="26" y="{y}" class="ln">{idx:>2}</text>'
            f'  <text x="60" y="{y}" class="code">{spans}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="About Om Prafull Dhoble code card">
  <defs>
    <linearGradient id="cb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="{BG0}"/>
    </linearGradient>
    <style>
      .bar {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 11.5px; fill: {MUTED}; }}
      .ln {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 13px; fill: #3E525C; }}
      .code {{ font-family: "JetBrains Mono","SFMono-Regular",Consolas,monospace; font-size: 13px; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="url(#cb)" stroke="{LINE}"/>
  <path d="M1 14a13 13 0 0 1 13-13h{w - 28}a13 13 0 0 1 13 13v26H1z" fill="#0B1015"/>
  <line x1="1" y1="40" x2="{w - 1}" y2="40" stroke="{LINE}"/>
  <circle cx="22" cy="20.5" r="5.5" fill="#FF5F56"/>
  <circle cx="40" cy="20.5" r="5.5" fill="#FFBD2E"/>
  <circle cx="58" cy="20.5" r="5.5" fill="#27C93F"/>
  <text x="{w / 2:.0f}" y="24.5" text-anchor="middle" class="bar">~/profile/om.config.ts</text>
{chr(10).join(lines_svg)}
  <rect x="60" y="258" width="8" height="14" rx="1" fill="{EMERALD}">
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>
</svg>
'''


def build_about_list() -> str:
    w, h = 860, 212
    items = [
        (TEAL, "Full-Stack Web Apps", "End-to-end Next.js App Router, Prisma & PostgreSQL with clean REST APIs and analytics."),
        (MINT, "Mobile Development", "Offline-first Flutter apps with exact integer currency math, adaptive icons & UPI deep links."),
        (CYAN, "Backend & Fintech", "Java engineering grounded in the JPMorgan Chase Advanced Software Engineering Forage program."),
        (EMERALD, "Quality & Automation", "Unit/widget test suites plus GitHub Actions CI/CD for APK, Web builds, and tagged releases."),
        ("#F59E0B", "Let's Connect", "Open to SWE internships & collaborations — reach me at opdhoble2005@gmail.com."),
    ]
    rows = []
    for i, (dot, heading, desc) in enumerate(items):
        y = 40 + i * 36
        rows.append(
            f'  <circle cx="30" cy="{y - 5}" r="4.5" fill="{dot}"/>'
            f'  <text x="48" y="{y}" class="h">{esc(heading)}</text>'
            f'  <text x="232" y="{y}" class="d">{esc(desc)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     role="img" aria-label="Highlights about Om Prafull Dhoble">
  <defs>
    <style>
      .h {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 13.5px; font-weight: 700; fill: #E6EDF3; }}
      .d {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif; font-size: 13px; fill: {MUTED}; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG1}" stroke="{LINE}"/>
{chr(10).join(rows)}
</svg>
'''


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    p1 = OUT_DIR / "about-code.svg"
    p2 = OUT_DIR / "about-list.svg"
    p1.write_text(build_code_card(), encoding="utf-8")
    p2.write_text(build_about_list(), encoding="utf-8")
    print(f"wrote {p1} and {p2}")


if __name__ == "__main__":
    main()
