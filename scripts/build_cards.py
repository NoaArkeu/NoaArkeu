#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from pathlib import Path
import requests

USERNAME = os.getenv("USERNAME", "NoaArkeu")
TOKEN = os.getenv("GITHUB_TOKEN", "")
API = "https://api.github.com"

HEADERS = {"Accept": "application/vnd.github+json"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

ROOT = Path(__file__).resolve().parents[1]
CARDS_DIR = ROOT / "assets" / "cards"
CARDS_DIR.mkdir(parents=True, exist_ok=True)
README_PATH = ROOT / "README.md"


def esc(s: str) -> str:
    return (s.replace("&", "&amp;")
             .replace("<", "&lt;")
             .replace(">", "&gt;")
             .replace('"', "&quot;"))


def gh_repos(username: str, per_page=20):
    url = f"{API}/users/{username}/repos"
    params = {"sort": "pushed", "per_page": per_page, "type": "owner"}
    r = requests.get(url, headers=HEADERS, params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def shell(title: str, body: str, w=760, h=230):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bg" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#f7fbf9"/>
      <stop offset="100%" stop-color="#e8f5ef"/>
    </linearGradient>
    <linearGradient id="mint" x1="0" x2="1">
      <stop offset="0%" stop-color="#8adbc8"/>
      <stop offset="100%" stop-color="#6ec6b4"/>
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#1f5a4e" flood-opacity="0.12"/>
    </filter>
  </defs>

  <rect x="10" y="10" rx="24" ry="24" width="{w-20}" height="{h-20}" fill="url(#bg)" stroke="#ffffff" filter="url(#shadow)"/>
  <rect x="28" y="28" rx="10" ry="10" width="10" height="28" fill="url(#mint)"/>
  <text x="48" y="49" font-size="24" font-family="Segoe UI, Arial, sans-serif" fill="#2f3b3a" font-weight="700">{esc(title)}</text>
  {body}
</svg>"""


def card_projects(repos):
    repos = [r for r in repos if not r.get("fork")]
    repos = [r for r in repos if r.get("name", "").lower() != USERNAME.lower()]
    top = repos[:3]

    y = 94
    lines = []
    for r in top:
        name = r.get("name", "unknown")
        lang = r.get("language") or "Unknown"
        stars = r.get("stargazers_count", 0)
        updated = (r.get("pushed_at") or "")[:10]
        lines.append(
            f'<text x="48" y="{y}" font-size="15" font-family="Segoe UI, Arial" fill="#334240">• {esc(name)} · {esc(lang)} · ★{stars} · {updated}</text>'
        )
        y += 34

    if not lines:
        lines = ['<text x="48" y="95" font-size="15" font-family="Segoe UI, Arial" fill="#6b807c">No public projects yet</text>']

    body = "\n  ".join(lines) + """
  <rect x="540" y="78" rx="12" ry="12" width="180" height="42" fill="#ffffff" stroke="#dff0ea"/>
  <text x="556" y="105" font-size="14" font-family="Segoe UI, Arial" fill="#3b9c87">Data: GitHub API</text>
"""
    return shell("📦 Recent Projects", body, h=230)


def card_aesthetic():
    return """<svg xmlns="http://www.w3.org/2000/svg" width="760" height="210" viewBox="0 0 760 210">
  <defs>
    <linearGradient id="bg" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#f8fcfa"/>
      <stop offset="55%" stop-color="#eef8f3"/>
      <stop offset="100%" stop-color="#e2f3ec"/>
    </linearGradient>
    <linearGradient id="mint" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#96e2d0"/>
      <stop offset="100%" stop-color="#64bfa9"/>
    </linearGradient>
    <linearGradient id="orbGrad" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#b7efe2" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#6ec6b4" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="waveBack" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0%" stop-color="#bfeadd" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#8adbc8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#6ec6b4" stop-opacity="0.3"/>
    </linearGradient>
    <linearGradient id="waveFront" x1="0" x2="1" y1="0" y2="0">
      <stop offset="0%" stop-color="#8adbc8" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#5bb5a2" stop-opacity="0.38"/>
    </linearGradient>
    <linearGradient id="glass" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.56"/>
    </linearGradient>
    <pattern id="dotGrid" x="0" y="0" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="#7fc7b6" fill-opacity="0.28"/>
    </pattern>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#1f5a4e" flood-opacity="0.12"/>
    </filter>
    <clipPath id="cardClip">
      <rect x="10" y="10" rx="24" ry="24" width="740" height="190"/>
    </clipPath>
  </defs>

  <rect x="10" y="10" rx="24" ry="24" width="740" height="190" fill="url(#bg)" stroke="#ffffff" stroke-width="1.5" filter="url(#shadow)"/>

  <g clip-path="url(#cardClip)">
    <rect x="24" y="20" width="320" height="110" fill="url(#dotGrid)"/>

    <path d="M 10 156 C 145 124, 275 186, 425 148 C 565 112, 660 164, 750 134 L 750 200 L 10 200 Z" fill="url(#waveBack)"/>
    <path d="M 10 172 C 175 194, 320 136, 485 168 C 595 190, 680 152, 750 162 L 750 200 L 10 200 Z" fill="url(#waveFront)"/>

    <g transform="translate(585, 105)">
      <circle r="76" fill="none" stroke="#8adbc8" stroke-width="1" stroke-dasharray="3 5" opacity="0.75"/>
      <circle r="54" fill="none" stroke="#6ec6b4" stroke-width="1.2" opacity="0.55"/>
      <circle r="34" fill="url(#orbGrad)"/>
      <circle cx="-10" cy="-10" r="10" fill="#ffffff" opacity="0.55"/>
      <circle cx="54" cy="0" r="4" fill="#64bfa9"/>
      <circle cx="-38" cy="-38" r="3" fill="#96e2d0" stroke="#ffffff" stroke-width="1.2"/>
      <circle cx="-26" cy="47" r="2.5" fill="#5bb5a2"/>
      <path d="M -68 -44 L -66 -38 L -60 -36 L -66 -34 L -68 -28 L -70 -34 L -76 -36 L -70 -38 Z" fill="#6ec6b4" opacity="0.85"/>
      <path d="M 74 -48 L 75.5 -44 L 79.5 -42.5 L 75.5 -41 L 74 -37 L 72.5 -41 L 68.5 -42.5 L 72.5 -44 Z" fill="#64bfa9" opacity="0.75"/>
      <path d="M 64 52 L 65.2 55 L 68.2 56.2 L 65.2 57.4 L 64 60.4 L 62.8 57.4 L 59.8 56.2 L 62.8 55 Z" fill="#8adbc8" opacity="0.9"/>
    </g>

    <rect x="34" y="32" rx="18" ry="18" width="416" height="146" fill="url(#glass)" stroke="#ffffff" stroke-width="1.5"/>

    <rect x="54" y="48" rx="10" ry="10" width="166" height="22" fill="#e6f6f0" stroke="#cdebe1" stroke-width="1"/>
    <circle cx="67" cy="59" r="3.5" fill="url(#mint)"/>
    <text x="77" y="63" font-size="10.2" font-family="Segoe UI, Arial, sans-serif" font-weight="700" letter-spacing="1.1" fill="#3f7c6e">DIGITAL ATELIER</text>

    <text x="54" y="99" font-size="19.5" font-family="Segoe UI, Arial, sans-serif" font-weight="700" fill="#2c3a38">Quietly crafting, endlessly curious.</text>
    <text x="54" y="123" font-size="12.8" font-family="Segoe UI, Arial, sans-serif" fill="#667d78">Simplicity · Aesthetics · Serene Digital Space</text>

    <g transform="translate(54, 144)">
      <rect x="0" y="0" rx="5" ry="5" width="22" height="10" fill="#64bfa9"/>
      <rect x="28" y="0" rx="5" ry="5" width="22" height="10" fill="#96e2d0"/>
      <rect x="56" y="0" rx="5" ry="5" width="22" height="10" fill="#c7efe5"/>
      <rect x="84" y="0" rx="5" ry="5" width="22" height="10" fill="#3c5a55"/>
      <path d="M 126 5 Q 136 0, 146 5 T 166 5 T 186 5" fill="none" stroke="#8adbc8" stroke-width="1.8" stroke-linecap="round"/>
    </g>
  </g>
</svg>
"""


def save(path: Path, text: str):
    path.write_text(text, encoding="utf-8")


def update_readme():
    block = """<!-- GENERATED_CARDS_START -->
<p align="center">
  <img src="./assets/cards/projects.svg" width="92%" />
</p>
<p align="center">
  <img src="./assets/cards/aesthetic.svg" width="92%" />
</p>
<!-- GENERATED_CARDS_END -->"""

    if not README_PATH.exists():
        README_PATH.write_text("# Hi, I'm NoaArkeu 👋\n\n" + block + "\n", encoding="utf-8")
        return

    content = README_PATH.read_text(encoding="utf-8")
    s, e = "<!-- GENERATED_CARDS_START -->", "<!-- GENERATED_CARDS_END -->"
    if s in content and e in content:
        pre = content.split(s)[0]
        post = content.split(e)[1]
        content = pre + block + post
    else:
        content = content.rstrip() + "\n\n" + block + "\n"
    README_PATH.write_text(content, encoding="utf-8")


def main():
    repos = gh_repos(USERNAME, per_page=20)
    save(CARDS_DIR / "projects.svg", card_projects(repos))
    save(CARDS_DIR / "aesthetic.svg", card_aesthetic())
    update_readme()
    print("Generated: projects.svg / aesthetic.svg + README updated.")


if __name__ == "__main__":
    main()
