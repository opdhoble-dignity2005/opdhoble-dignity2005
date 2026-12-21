#!/usr/bin/env python3
"""Shared helpers for Om's README asset generators: GitHub API access & SVG utilities."""

import html
import http.client
import json
import os
import time
import urllib.error
import urllib.request

USER = "opdhoble-dignity2005"

# Cohesive Emerald-Teal + Cyan + Midnight Slate palette
BG0, BG1 = "#0D1117", "#131C22"
LINE = "#25343C"
TEXT, MUTED, DIM = "#E6EDF3", "#8B949E", "#5E6E78"
TEAL, EMERALD, CYAN, MINT, AMBER = "#14B8A6", "#10B981", "#38BDF8", "#5EEAD4", "#F59E0B"

LANG_COLOURS = {
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "Dart": "#00B4AB",
    "Java": "#B07219",
    "Python": "#3572A5",
    "CSS": "#563D7C",
    "HTML": "#E34C26",
    "SQL": "#336791",
    "Shell": "#89E051",
    "Kotlin": "#A97BFF",
    "Swift": "#F05138",
    "C++": "#F34B7D",
    "C": "#555555",
    "CMake": "#DA3434",
    "Objective-C": "#438EFF",
    "Dockerfile": "#384D54",
    "PowerShell": "#012456",
}
FALLBACK_COLOUR = "#8B949E"


def _request(url: str, data: bytes | None = None, extra: dict | None = None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "om-readme-builder",
        **(extra or {}),
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return urllib.request.Request(url, data=data, headers=headers)


def _send(req, attempts: int = 4):
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, http.client.HTTPException, OSError):
            if attempt == attempts - 1:
                raise
            time.sleep(2 * (attempt + 1))


def api(path: str):
    """GET a GitHub REST API endpoint, e.g. api('repos/owner/name')."""
    return _send(_request(f"https://api.github.com/{path}"))


def graphql(query: str, variables: dict):
    """POST a GitHub GraphQL query."""
    payload = json.dumps({"query": query, "variables": variables}).encode()
    data = _send(
        _request(
            "https://api.github.com/graphql",
            data=payload,
            extra={"Content-Type": "application/json"},
        )
    )
    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")
    return data["data"]


def lang_colour(name: str) -> str:
    return LANG_COLOURS.get(name, FALLBACK_COLOUR)


def esc(text: str) -> str:
    """Escape text for embedding inside an SVG text node."""
    return html.escape(str(text), quote=True)


def wrap(text: str, width_px: float, font_px: float) -> list[str]:
    """Greedy word wrap using average glyph-width estimate."""
    limit = max(int(width_px / (font_px * 0.52)), 10)
    lines, line = [], ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if len(candidate) <= limit:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines
