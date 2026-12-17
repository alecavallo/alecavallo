#!/usr/bin/env python3
"""Generate light/dark profile assets: banner and proof strip (text is converted to paths with Inkscape)."""
import subprocess, os

BASE = "/root/work/github-profile/assets"

THEMES = {
    "dark": dict(bg="#0A0E14", grid="#1A2330", ink="#F5F7FA", slate="#8A97A8", accent="#2DD4BF",
                 ghost="#1A2330", card="#0E141C", card_border="#1E2938"),
    "light": dict(bg="#F6F5F1", grid="#E4E1D8", ink="#0A0E14", slate="#5A6572", accent="#0F766E",
                  ghost="#DEDBD1", card="#FFFFFF", card_border="#E2DFD5"),
}

W, H = 1280, 320


def dots(t, w, h, step=32):
    return "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="{t["grid"]}"/>' for x in range(0, w, step) for y in range(0, h, step))


def banner(t):
    h = 320
    light = t["bg"].startswith("#F")
    stroke_ghost = t["ghost"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{h}" viewBox="0 0 1280 {h}">
  <rect width="1280" height="{h}" fill="{t['bg']}"/>
  <g opacity="0.6">{dots(t, 1280, h)}</g>
  <text x="1230" y="252" text-anchor="end" font-family="Inter Display, Inter, sans-serif" font-weight="800" font-size="270" fill="none" stroke="{stroke_ghost}" stroke-width="2">22</text>
  <text x="1230" y="292" text-anchor="end" font-family="DejaVu Sans Mono, monospace" font-size="15" letter-spacing="4" fill="{t['slate']}">YEARS IN PRODUCTION</text>
  <rect x="64" y="86" width="4" height="148" rx="2" fill="{t['accent']}"/>
  <text x="96" y="112" font-family="DejaVu Sans Mono, monospace" font-size="15" letter-spacing="3.2" fill="{t['accent']}">SITE RELIABILITY · PLATFORM · CLOUD</text>
  <text x="94" y="192" font-family="Inter Display, Inter, sans-serif" font-weight="800" font-size="76" letter-spacing="-1.5" fill="{t['ink']}">Alejandro Cavallo</text>
  <text x="96" y="234" font-family="Inter, sans-serif" font-weight="400" font-size="23" fill="{t['slate']}">Payments-grade infrastructure, run without drama.</text>
  <text x="96" y="286" font-family="DejaVu Sans Mono, monospace" font-size="14" letter-spacing="2" fill="{t['slate']}">SANTA FE, AR · UTC-3 · REMOTE FOR US · EU · LATAM</text>
  <rect x="0" y="{h-4}" width="1280" height="4" fill="{t['accent']}"/>
</svg>'''


def proof(t):
    w, h = 1280, 150
    cards = [
        ("22 years", "IN PRODUCTION INFRASTRUCTURE"),
        ("Venmo + Form3", "PAYMENTS PLATFORMS AT SCALE"),
        ("12s → 1s", "LEGACY APP LOAD TIME"),
        ("~40%", "LESS DEPLOY TIME AND ERRORS"),
    ]
    cw, gap, x0 = 289, 20, 32
    y0, ch = 20, 108
    parts = [f'<rect width="{w}" height="{h}" fill="none"/>']
    for i, (val, lab) in enumerate(cards):
        x = x0 + i * (cw + gap)
        parts.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="12" fill="{t["card"]}" stroke="{t["card_border"]}" stroke-width="1.5"/>')
        parts.append(f'<rect x="{x}" y="{y0+22}" width="3" height="64" rx="1.5" fill="{t["accent"]}"/>')
        parts.append(f'<text x="{x+24}" y="{y0+58}" font-family="Inter Display, Inter, sans-serif" font-weight="700" font-size="30" letter-spacing="-0.5" fill="{t["ink"]}">{val}</text>')
        parts.append(f'<text x="{x+24}" y="{y0+86}" font-family="DejaVu Sans Mono, monospace" font-size="11.5" letter-spacing="1.2" fill="{t["slate"]}">{lab}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(parts) + "</svg>"


def to_paths(svg_text, out_name):
    src = os.path.join(BASE, out_name.replace(".svg", ".source.svg"))
    dst = os.path.join(BASE, out_name)
    with open(src, "w") as f:
        f.write(svg_text)
    subprocess.run(["inkscape", src, "--export-text-to-path", "--export-plain-svg", f"--export-filename={dst}"],
                   check=True, stderr=subprocess.DEVNULL)
    os.remove(src)


for name, t in THEMES.items():
    to_paths(banner(t), f"banner-{name}.svg")
    to_paths(proof(t), f"proof-{name}.svg")
    print("wrote", name)
