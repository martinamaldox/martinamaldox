#!/usr/bin/env python3
"""Generates the SVG header and the project cards used in README.md.

Run from the repo root:   python3 scripts/build_assets.py
To change a card, edit PROJECTS below and run it again (standard library only).
"""
import random
import textwrap
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"

PROJECTS = [
    {
        "file": "grass",
        "kicker": "Space UPC Program · ERC",
        "title": "GRASS Rover",
        "desc": "Software for the GRASS planetary rover of Space UPC, built for the European Rover Challenge: ROS 2 nodes, telemetry and a web ground station.",
        "tags": ["ROS 2", "Python", "C++", "Foxglove"],
        "accent": "#ff7b54",
    },
    {
        "file": "talaia",
        "kicker": "PES · FIB-UPC · team project",
        "title": "Talaia",
        "desc": "Where and when to look at the sky in Catalonia: the best spot and moment for sunsets, the Moon and the stars.",
        "tags": ["JavaScript", "PostgreSQL", "Docker"],
        "accent": "#a78bfa",
    },
    {
        "file": "starfox",
        "kicker": "Videogames · FIB-UPC · Unity",
        "title": "Starfox 3D",
        "desc": "3D on-rails space shooter made in Unity. Scenes, prefabs and the whole level are generated from C# editor scripts.",
        "tags": ["Unity", "C#", "URP"],
        "accent": "#38bdf8",
    },
    {
        "file": "bomberman",
        "kicker": "Videogames · FIB-UPC · C++",
        "title": "Pocket Bomberman",
        "desc": "2D arcade game written from scratch in C++ and OpenGL: tile maps, enemies, bombs and power-ups.",
        "tags": ["C++", "OpenGL", "GLFW"],
        "accent": "#facc15",
    },
    {
        "file": "hackernews",
        "kicker": "ASW · FIB-UPC · team project",
        "title": "Hacker News clone",
        "desc": "Our own version of Hacker News built with Ruby on Rails and deployed on Render.",
        "tags": ["Ruby on Rails", "Docker", "Render"],
        "accent": "#f472b6",
    },
    {
        "file": "hackupc",
        "kicker": "HackUPC · hackathon",
        "title": "Creative Intelligence",
        "desc": "Ad-campaign creative analysis built in a weekend: Gemini extracts campaign data and XGBoost predicts how each creative will perform.",
        "tags": ["Python", "Gemini", "XGBoost"],
        "accent": "#34d399",
    },
]


def header():
    w, h = 1200, 320
    rnd = random.Random(7)  # fixed seed: the same stars on every run
    stars = "\n".join(
        f'<circle cx="{rnd.uniform(0, w):.0f}" cy="{rnd.uniform(0, h):.0f}" r="{rnd.choice([0.6, 0.9, 1.2, 1.6])}" '
        f'style="animation-duration:{rnd.uniform(2, 5):.1f}s;animation-delay:{rnd.uniform(0, 5):.1f}s"/>'
        for _ in range(90)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Martina Maldonado · Computer Engineering student at FIB, UPC">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#070b1f"/><stop offset=".55" stop-color="#1a1240"/><stop offset="1" stop-color="#3b1a4f"/>
  </linearGradient>
  <radialGradient id="mars" cx=".35" cy=".25" r=".8">
    <stop offset="0" stop-color="#ffb38a"/><stop offset=".45" stop-color="#e2582b"/><stop offset="1" stop-color="#5c1d0c"/>
  </radialGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#ff7b54" stop-opacity=".35"/><stop offset="1" stop-color="#ff7b54" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c4b5fd"/>
  </linearGradient>
  <linearGradient id="trail" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/>
  </linearGradient>
  <clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>
<style>
  .stars circle {{ fill: #fff; animation: twinkle ease-in-out infinite; }}
  @keyframes twinkle {{ 0%, 100% {{ opacity: .9; }} 50% {{ opacity: .15; }} }}
  .shoot {{ animation: shoot 7s linear 2s infinite; opacity: 0; }}
  @keyframes shoot {{ 0% {{ transform: translate(0, 0); opacity: 0; }} 2% {{ opacity: 1; }} 12% {{ transform: translate(420px, 170px); opacity: 0; }} 100% {{ opacity: 0; }} }}
  .rover {{ animation: bob 3s ease-in-out infinite; }}
  @keyframes bob {{ 50% {{ transform: translateY(-1.5px); }} }}
  .led {{ animation: blink 1.6s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: .2; }} }}
  .in {{ opacity: 0; animation: rise .9s ease-out forwards; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  text {{ font-family: {FONT}; }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; opacity: 1 !important; }} .shoot {{ opacity: 0 !important; }} }}
</style>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#sky)"/>
  <g class="stars">
{stars}
  </g>
  <g class="shoot"><line x1="380" y1="30" x2="470" y2="66" stroke="url(#trail)" stroke-width="2" stroke-linecap="round"/></g>
  <circle cx="1010" cy="430" r="330" fill="url(#glow)"/>
  <circle cx="1010" cy="420" r="260" fill="url(#mars)"/>
  <ellipse cx="930" cy="230" rx="26" ry="9" fill="#5c1d0c" opacity=".35"/>
  <ellipse cx="1090" cy="260" rx="40" ry="12" fill="#5c1d0c" opacity=".3"/>
  <ellipse cx="1000" cy="300" rx="18" ry="6" fill="#5c1d0c" opacity=".35"/>
  <g class="rover">
    <rect x="986" y="133" width="48" height="4" rx="1" fill="#60a5fa"/>
    <rect x="990" y="137" width="40" height="13" rx="3" fill="#e5e7eb"/>
    <line x1="1024" y1="137" x2="1024" y2="121" stroke="#e5e7eb" stroke-width="2.5"/>
    <rect x="1017" y="114" width="15" height="8" rx="2" fill="#e5e7eb"/>
    <circle cx="1028" cy="118" r="2" fill="#38bdf8"/>
    <line x1="996" y1="133" x2="993" y2="120" stroke="#e5e7eb" stroke-width="1.5"/>
    <circle class="led" cx="993" cy="119" r="2" fill="#f87171"/>
    <g fill="#1f2937" stroke="#9ca3af" stroke-width="1.5">
      <circle cx="995" cy="155" r="5"/><circle cx="1010" cy="155" r="5"/><circle cx="1025" cy="155" r="5"/>
    </g>
  </g>
  <text class="in" x="72" y="104" fill="#a5b4fc" font-size="16" font-weight="600" letter-spacing="4">HI THERE, I'M</text>
  <text class="in" x="68" y="172" fill="url(#name)" font-size="66" font-weight="700" style="animation-delay:.15s">Martina Maldonado</text>
  <text class="in" x="72" y="218" fill="#cbd5e1" font-size="23" style="animation-delay:.3s">Computer Engineering student · FIB, UPC</text>
  <text class="in" x="72" y="262" fill="#ffb38a" font-size="19" font-weight="600" letter-spacing="1" style="animation-delay:.45s">Rover software  ·  Videogames  ·  Web apps</text>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="22" fill="none" stroke="#fff" stroke-opacity=".08"/>
</svg>
"""


def card(p):
    w, h, pad = 420, 190, 24
    accent = p["accent"]
    lines = textwrap.wrap(p["desc"], 52)[:3]
    desc = "".join(
        f'<tspan x="{pad}" dy="{0 if i == 0 else 19}">{escape(line)}</tspan>' for i, line in enumerate(lines)
    )
    pills, x = [], pad
    for tag in p["tags"]:
        pw = 7 * len(tag) + 20  # rough text width: 7px per character at 11.5px
        pills.append(
            f'<g transform="translate({x} 150)"><rect width="{pw}" height="22" rx="11" fill="{accent}" fill-opacity=".14" '
            f'stroke="{accent}" stroke-opacity=".55"/><text x="{pw / 2}" y="15" text-anchor="middle" class="tag">{escape(tag)}</text></g>'
        )
        x += pw + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(p['title'])}: {escape(p['desc'])}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121733"/><stop offset="1" stop-color="#1e1539"/></linearGradient>
  <radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{accent}" stop-opacity=".35"/><stop offset=".6" stop-color="{accent}" stop-opacity="0"/></radialGradient>
</defs>
<style>
  text {{ font-family: {FONT}; }}
  .kicker {{ fill: {accent}; font-size: 11px; font-weight: 700; letter-spacing: 1.6px; }}
  .title {{ fill: #fff; font-size: 23px; font-weight: 700; }}
  .desc {{ fill: #c9d1d9; font-size: 13.5px; }}
  .tag {{ fill: #f0f6fc; font-size: 11.5px; font-weight: 600; }}
</style>
<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="16" fill="url(#glow)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="#fff" stroke-opacity=".1"/>
<circle cx="{pad + 4}" cy="31" r="4" fill="{accent}"/>
<text x="{pad + 14}" y="35" class="kicker">{escape(p['kicker'].upper())}</text>
<text x="{pad}" y="68" class="title">{escape(p['title'])}</text>
<text x="{pad}" y="96" class="desc">{desc}</text>
{''.join(pills)}
</svg>
"""


if __name__ == "__main__":
    (ASSETS / "cards").mkdir(parents=True, exist_ok=True)
    (ASSETS / "header.svg").write_text(header(), encoding="utf-8")
    for project in PROJECTS:
        (ASSETS / "cards" / f"{project['file']}.svg").write_text(card(project), encoding="utf-8")
    print(f"Generated header + {len(PROJECTS)} cards in {ASSETS}")
