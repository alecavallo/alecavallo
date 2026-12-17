#!/usr/bin/env python3
"""Generate the profile README banner as a static SVG (text converted to paths via Inkscape)."""

W, H = 1280, 320
BG = "#0A0E14"
GRID = "#1A2330"
WHITE = "#F5F7FA"
SLATE = "#8A97A8"
ACCENT = "#2DD4BF"

def grid():
    parts = []
    for x in range(0, W, 32):
        for y in range(0, H, 32):
            parts.append(f'<circle cx="{x}" cy="{y}" r="1" fill="{GRID}"/>')
    return "".join(parts)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Alejandro Cavallo, platform, site reliability and cloud engineer">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g opacity="0.55">{grid()}</g>

  <!-- ghost numeral -->
  <text x="1230" y="252" text-anchor="end" font-family="Inter Display, Inter, sans-serif" font-weight="800" font-size="270" fill="none" stroke="{GRID}" stroke-width="2">22</text>
  <text x="1230" y="292" text-anchor="end" font-family="DejaVu Sans Mono, monospace" font-size="15" letter-spacing="4" fill="{SLATE}">YEARS IN PRODUCTION</text>

  <!-- left accent bar -->
  <rect x="64" y="86" width="4" height="148" rx="2" fill="{ACCENT}"/>

  <text x="96" y="112" font-family="DejaVu Sans Mono, monospace" font-size="15" letter-spacing="3.2" fill="{ACCENT}">SITE RELIABILITY · PLATFORM · CLOUD</text>
  <text x="94" y="192" font-family="Inter Display, Inter, sans-serif" font-weight="800" font-size="76" letter-spacing="-1.5" fill="{WHITE}">Alejandro Cavallo</text>
  <text x="96" y="234" font-family="Inter, sans-serif" font-weight="400" font-size="23" fill="{SLATE}">Payments-grade infrastructure, run without drama.</text>

  <text x="96" y="286" font-family="DejaVu Sans Mono, monospace" font-size="14" letter-spacing="2" fill="{SLATE}">SANTA FE, AR · UTC-3 · REMOTE FOR US · EU · LATAM</text>

  <rect x="0" y="{H-4}" width="{W}" height="4" fill="{ACCENT}"/>
</svg>
'''

with open("/root/work/github-profile/assets/banner.source.svg", "w") as f:
    f.write(svg)
print("wrote banner.svg")
