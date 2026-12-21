#!/usr/bin/env python3
"""Build the animated hero scanner banner for Om Prafull Dhoble."""

import base64
import pathlib
import urllib.request

from gh import BG0, BG1, CYAN, EMERALD, MINT, TEAL, USER, esc

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "avatar-scan.svg"


def fetch_avatar_data_uri() -> str:
    url = f"https://github.com/{USER}.png?size=400"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "om-readme-builder"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            ctype = resp.headers.get("Content-Type", "image/png").split(";")[0]
            encoded = base64.b64encode(resp.read()).decode("ascii")
            return f"data:{ctype};base64,{encoded}"
    except Exception:
        # Clean geometric fallback SVG avatar if offline
        fallback = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240">'
            f'<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0">'
            f'<stop offset="0%" stop-color="#0A4D48"/><stop offset="100%" stop-color="{TEAL}"/>'
            '</linearGradient></defs>'
            '<rect width="240" height="240" fill="url(#g)"/>'
            '<text x="120" y="142" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" '
            'font-size="88" font-weight="800" fill="#ffffff">OD</text></svg>'
        )
        encoded = base64.b64encode(fallback.encode("utf-8")).decode("ascii")
        return f"data:image/svg+xml;base64,{encoded}"


def build(avatar_uri: str) -> str:
    cx, cy, r = 160, 152, 86

    lines = [
        ("handle", f"@{USER}", MINT),
        ("base", "Mumbai, India", "#E6EDF3"),
        ("focus", "Next.js · Flutter · Java · PostgreSQL", CYAN),
        ("status", "Shipping clean, tested software", EMERALD),
    ]
    readout = []
    for i, (key, val, col) in enumerate(lines):
        y = 122 + i * 27
        readout.append(
            f'    <text x="322" y="{y}" class="mono">'
            f'<tspan fill="#5E6E78">&gt; {esc(key):<8}</tspan>'
            f'<tspan fill="{TEAL}">:: </tspan>'
            f'<tspan fill="{col}">{esc(val)}</tspan></text>'
        )

    chip_labels = ["FLUTTER", "NEXT.JS", "JAVA", "POSTGRES", "CI/CD"]
    chip_colors = [MINT, CYAN, "#F59E0B", "#60A5FA", EMERALD]
    chips = []
    x = 322
    for label, col in zip(chip_labels, chip_colors):
        w = len(label) * 9 + 24
        chips.append(
            f'    <rect x="{x}" y="236" width="{w}" height="28" rx="6" '
            f'fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.55" stroke-width="1.2"/>\n'
            f'    <text x="{x + w / 2:.1f}" y="254" text-anchor="middle" class="chip" fill="{col}">{esc(label)}</text>'
        )
        x += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="860" height="320" viewBox="0 0 860 320" role="img"
     aria-label="Om Prafull Dhoble — profile banner">
  <defs>
    <clipPath id="card"><rect width="860" height="320" rx="20"/></clipPath>
    <clipPath id="portrait"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>

    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG0}"/>
      <stop offset="55%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="#0B2223"/>
    </linearGradient>

    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{TEAL}"/>
      <stop offset="55%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{MINT}"/>
    </linearGradient>

    <radialGradient id="glow" cx="18%" cy="46%" r="48%">
      <stop offset="0%" stop-color="{TEAL}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{TEAL}" stop-opacity="0"/>
    </radialGradient>

    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{TEAL}" stroke-opacity="0.06" stroke-width="1"/>
    </pattern>

    <pattern id="scanlines" width="4" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4" y2="0" stroke="#000000" stroke-opacity="0.35" stroke-width="1"/>
    </pattern>

    <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="1"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <mask id="sweep">
      <rect x="0" y="0" width="860" height="320" fill="black"/>
      <rect x="0" width="860" height="46" fill="url(#beam)">
        <animate attributeName="y" values="{cy - r - 20};{cy + r - 24};{cy - r - 20}" dur="4.6s"
                 keyTimes="0;0.5;1" calcMode="spline"
                 keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
      </rect>
    </mask>

    <style>
      .mono {{ font-family: "JetBrains Mono","SFMono-Regular",Consolas,monospace;
               font-size: 13px; }}
      .chip {{ font-family: "JetBrains Mono","SFMono-Regular",Consolas,monospace;
               font-size: 11px; font-weight: 700; letter-spacing: 1.1px; }}
      .name {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif;
               font-size: 38px; font-weight: 800; fill: #ffffff; letter-spacing: -0.5px; }}
      .role {{ font-family: "Segoe UI",Inter,Helvetica,Arial,sans-serif;
               font-size: 13px; font-weight: 700; fill: #7E9AA0; letter-spacing: 2.8px; }}
      .tick {{ font-family: "JetBrains Mono",Consolas,monospace; font-size: 9.5px; fill: {MINT}; letter-spacing: 1.4px; }}
    </style>
  </defs>

  <g clip-path="url(#card)">
    <rect width="860" height="320" fill="url(#bg)"/>
    <rect width="860" height="320" fill="url(#grid)"/>
    <rect width="860" height="320" fill="url(#glow)"/>

    <!-- Left: scanned avatar -->
    <g>
      <image xlink:href="{avatar_uri}" x="{cx - r}" y="{cy - r}" width="{r * 2}" height="{r * 2}"
             clip-path="url(#portrait)" opacity="0.42" preserveAspectRatio="xMidYMid slice"/>

      <g mask="url(#sweep)">
        <image xlink:href="{avatar_uri}" x="{cx - r}" y="{cy - r}" width="{r * 2}" height="{r * 2}"
               clip-path="url(#portrait)" preserveAspectRatio="xMidYMid slice"/>
        <circle cx="{cx}" cy="{cy}" r="{r}" fill="{TEAL}" fill-opacity="0.18"/>
      </g>

      <circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#scanlines)" clip-path="url(#portrait)" opacity="0.45"/>

      <g clip-path="url(#portrait)">
        <rect x="{cx - r}" width="{r * 2}" height="2.4" fill="{MINT}">
          <animate attributeName="y" values="{cy - r};{cy + r};{cy - r}" dur="4.6s"
                   keyTimes="0;0.5;1" calcMode="spline"
                   keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
        </rect>
      </g>

      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#edge)" stroke-width="2.5"/>
      <circle cx="{cx}" cy="{cy}" r="{r + 11}" fill="none" stroke="{TEAL}" stroke-opacity="0.55"
              stroke-width="1.4" stroke-dasharray="16 10">
        <animateTransform attributeName="transform" type="rotate"
                          from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite"/>
      </circle>
      <circle cx="{cx}" cy="{cy}" r="{r + 20}" fill="none" stroke="{CYAN}" stroke-opacity="0.4"
              stroke-width="1.2" stroke-dasharray="3 13">
        <animateTransform attributeName="transform" type="rotate"
                          from="360 {cx} {cy}" to="0 {cx} {cy}" dur="26s" repeatCount="indefinite"/>
      </circle>

      <g stroke="{MINT}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity="0.88">
        <path d="M{cx - r - 28} {cy - r + 4} v-24 h24"/>
        <path d="M{cx + r + 28} {cy - r + 4} v-24 h-24"/>
        <path d="M{cx - r - 28} {cy + r - 4} v24 h24"/>
        <path d="M{cx + r + 28} {cy + r - 4} v24 h-24"/>
        <animate attributeName="opacity" values="0.9;0.35;0.9" dur="2.8s" repeatCount="indefinite"/>
      </g>

      <text x="{cx}" y="{cy + r + 44}" text-anchor="middle" class="tick">&#9672; PROFILE ONLINE &#9672;</text>
    </g>

    <!-- Right: identity readout -->
    <text x="320" y="64" class="name">Om Prafull Dhoble</text>
    <text x="322" y="86" class="role">FULL STACK &#183; MOBILE &#183; FINTECH &#183; BACKEND</text>

{chr(10).join(readout)}

{chr(10).join(chips)}

    <!-- Animated underline -->
    <rect x="322" y="286" width="490" height="2" rx="1" fill="{TEAL}" fill-opacity="0.22"/>
    <rect y="286" width="130" height="2" rx="1" fill="url(#edge)">
      <animate attributeName="x" values="322;682;322" dur="4.6s"
               keyTimes="0;0.5;1" calcMode="spline"
               keySplines="0.45 0 0.55 1;0.45 0 0.55 1" repeatCount="indefinite"/>
    </rect>

    <rect x="1" y="1" width="858" height="318" rx="19" fill="none"
          stroke="url(#edge)" stroke-opacity="0.42" stroke-width="2"/>
  </g>
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(fetch_avatar_data_uri()), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
