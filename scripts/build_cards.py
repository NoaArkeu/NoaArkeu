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
    return """<svg xmlns="http://www.w3.org/2000/svg" width="760" height="220" viewBox="0 0 760 220">
  <defs>
    <linearGradient id="cardBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d1417"/>
      <stop offset="50%" stop-color="#111d20"/>
      <stop offset="100%" stop-color="#0c1719"/>
    </linearGradient>
    <linearGradient id="borderGlow" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#7ce0c8" stop-opacity="0.55"/>
      <stop offset="45%" stop-color="#2a4644" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#5eead4" stop-opacity="0.5"/>
    </linearGradient>
    <radialGradient id="auroraMint" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#6ec6b4" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#2dd4bf" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#0d1417" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="auroraCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.20"/>
      <stop offset="60%" stop-color="#0ea5e9" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#0d1417" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="coreOrb" cx="35%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#d5faf0"/>
      <stop offset="35%" stop-color="#6ec6b4"/>
      <stop offset="80%" stop-color="#1b5e54"/>
      <stop offset="100%" stop-color="#0e2926"/>
    </radialGradient>
    <linearGradient id="waveLine1" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#6ec6b4" stop-opacity="0"/>
      <stop offset="25%" stop-color="#7ce0c8" stop-opacity="0.85"/>
      <stop offset="75%" stop-color="#38bdf8" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#6ec6b4" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="waveLine2" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2dd4bf" stop-opacity="0"/>
      <stop offset="50%" stop-color="#a7f3d0" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#2dd4bf" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glassPanel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.02"/>
    </linearGradient>
    <pattern id="fineGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#6ec6b4" stroke-width="0.5" stroke-opacity="0.08"/>
    </pattern>
    <filter id="neonGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="roundClip">
      <rect x="6" y="6" width="748" height="208" rx="22" ry="22"/>
    </clipPath>
    <style>
      .spin-slow { transform-origin: 0px 0px; animation: spinCW 28s linear infinite; }
      .spin-reverse { transform-origin: 0px 0px; animation: spinCCW 18s linear infinite; }
      .pulse-glow { animation: breathe 4.5s ease-in-out infinite; }
      .float-particle { animation: floatY 3.6s ease-in-out infinite; }
      .float-particle-delay { animation: floatY 4.4s ease-in-out 1.4s infinite; }
      .eq-bar-1 { animation: eqPulse 1.8s ease-in-out infinite; transform-origin: center; }
      .eq-bar-2 { animation: eqPulse 1.4s ease-in-out 0.3s infinite; transform-origin: center; }
      .eq-bar-3 { animation: eqPulse 2.0s ease-in-out 0.6s infinite; transform-origin: center; }
      .eq-bar-4 { animation: eqPulse 1.5s ease-in-out 0.9s infinite; transform-origin: center; }
      .eq-bar-5 { animation: eqPulse 1.9s ease-in-out 0.2s infinite; transform-origin: center; }
      @keyframes spinCW { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
      @keyframes spinCCW { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }
      @keyframes breathe { 0%, 100% { opacity: 0.72; transform: scale(0.97); } 50% { opacity: 1; transform: scale(1.04); } }
      @keyframes floatY { 0%, 100% { transform: translateY(0px); opacity: 0.55; } 50% { transform: translateY(-6px); opacity: 1; } }
      @keyframes eqPulse { 0%, 100% { transform: scaleY(0.45); opacity: 0.55; } 50% { transform: scaleY(1); opacity: 1; } }
    </style>
  </defs>

  <rect x="6" y="6" width="748" height="208" rx="22" ry="22" fill="url(#cardBg)" stroke="url(#borderGlow)" stroke-width="1.4"/>

  <g clip-path="url(#roundClip)">
    <rect x="6" y="6" width="748" height="208" fill="url(#fineGrid)"/>
    <circle cx="585" cy="110" r="185" fill="url(#auroraMint)" class="pulse-glow"/>
    <circle cx="170" cy="40" r="160" fill="url(#auroraCyan)"/>

    <path d="M -20 164 C 130 118, 270 198, 430 146 C 570 100, 665 170, 780 132" fill="none" stroke="url(#waveLine1)" stroke-width="2" filter="url(#neonGlow)"/>
    <path d="M -20 176 C 165 204, 310 124, 485 168 C 600 196, 685 142, 780 158" fill="none" stroke="url(#waveLine2)" stroke-width="1.3"/>
    <path d="M -20 150 C 120 185, 290 112, 460 155 C 595 188, 690 125, 780 144" fill="none" stroke="#6ec6b4" stroke-opacity="0.16" stroke-width="1"/>

    <rect x="28" y="28" width="424" height="164" rx="18" ry="18" fill="url(#glassPanel)" stroke="#ffffff" stroke-opacity="0.12" stroke-width="1"/>
    <line x1="48" y1="28.5" x2="260" y2="28.5" stroke="#96e2d0" stroke-opacity="0.45" stroke-width="1.2"/>

    <rect x="48" y="46" width="134" height="22" rx="11" ry="11" fill="#6ec6b4" fill-opacity="0.14" stroke="#6ec6b4" stroke-opacity="0.35" stroke-width="0.9"/>
    <circle cx="62" cy="57" r="3.2" fill="#6ec6b4" filter="url(#neonGlow)"/>
    <text x="72" y="60.5" font-size="9.8" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-weight="700" letter-spacing="1.4" fill="#9be8d6">NOA · STUDIO</text>

    <text x="48" y="102" font-size="21" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-weight="700" letter-spacing="-0.3" fill="#f0fdf9">Aesthetics in Every Byte.</text>
    <text x="48" y="126" font-size="12.8" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" letter-spacing="0.4" fill="#8fb3ad">Minimalism  ·  Precision  ·  Visual Harmony</text>

    <g transform="translate(48, 152)">
      <rect x="0" y="3" width="26" height="6" rx="3" fill="#6ec6b4"/>
      <rect x="32" y="3" width="18" height="6" rx="3" fill="#38bdf8" fill-opacity="0.75"/>
      <rect x="56" y="3" width="12" height="6" rx="3" fill="#a7f3d0" fill-opacity="0.6"/>
      <rect x="74" y="3" width="6" height="6" rx="3" fill="#ffffff" fill-opacity="0.35"/>

      <g transform="translate(106, 0)">
        <rect x="0" y="0" width="2.5" height="12" rx="1.25" fill="#6ec6b4" class="eq-bar-1"/>
        <rect x="6" y="0" width="2.5" height="12" rx="1.25" fill="#7ce0c8" class="eq-bar-2"/>
        <rect x="12" y="0" width="2.5" height="12" rx="1.25" fill="#38bdf8" class="eq-bar-3"/>
        <rect x="18" y="0" width="2.5" height="12" rx="1.25" fill="#7ce0c8" class="eq-bar-4"/>
        <rect x="24" y="0" width="2.5" height="12" rx="1.25" fill="#6ec6b4" class="eq-bar-5"/>
      </g>
    </g>

    <g transform="translate(596, 110)">
      <g class="spin-slow">
        <circle r="80" fill="none" stroke="#6ec6b4" stroke-opacity="0.32" stroke-width="1" stroke-dasharray="4 6"/>
        <circle cx="80" cy="0" r="3.5" fill="#7ce0c8" filter="url(#neonGlow)"/>
        <circle cx="-80" cy="0" r="2.2" fill="#38bdf8"/>
      </g>
      <g class="spin-reverse">
        <circle r="56" fill="none" stroke="#9be8d6" stroke-opacity="0.4" stroke-width="1.2" stroke-dasharray="28 12 4 12"/>
        <circle cx="0" cy="-56" r="3" fill="#ffffff"/>
        <polygon points="0,50 4,58 -4,58" fill="#6ec6b4"/>
      </g>
      <circle r="38" fill="none" stroke="#6ec6b4" stroke-opacity="0.22" stroke-width="0.8"/>
      <circle r="26" fill="url(#coreOrb)" filter="url(#neonGlow)"/>
      <ellipse cx="-8" cy="-9" rx="8" ry="5" transform="rotate(-30 -8 -9)" fill="#ffffff" fill-opacity="0.45"/>

      <path d="M -92 -52 L -90 -46 L -84 -44 L -90 -42 L -92 -36 L -94 -42 L -100 -44 L -94 -46 Z" fill="#9be8d6" class="float-particle"/>
      <path d="M 88 -58 L 89.5 -53.5 L 94 -52 L 89.5 -50.5 L 88 -46 L 86.5 -50.5 L 82 -52 L 86.5 -53.5 Z" fill="#38bdf8" class="float-particle-delay"/>
      <path d="M 78 58 L 79.5 62 L 83.5 63.5 L 79.5 65 L 78 69 L 76.5 65 L 72.5 63.5 L 76.5 62 Z" fill="#6ec6b4" class="float-particle"/>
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
