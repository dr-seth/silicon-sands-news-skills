#!/usr/bin/env python3
"""
Silicon Sands News — Branded Cover Image Generator

Generates a 1080x1080 branded cover image matching the Silicon Sands visual identity.
Uses Playwright to render an HTML template to PNG.

Usage:
    python generate_cover.py --title "Main Title" --subtitle "Subtitle Text"
    python generate_cover.py --title "TECH-EXTRA: World Models" --subtitle "Who is building them" --tech-extra

A weekly cover is a pine background with a mint card. A TECH-EXTRA cover is the
same layout with the colours inverted: mint background, pine card, light text.

Output:
    cover.png in the same directory as this script (or --output to specify path)
"""

import argparse
import os
import html as html_module
from pathlib import Path


COVER_HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    width: 1080px;
    height: 1080px;
    background: #0f3d3e;
    font-family: Arial, Helvetica, sans-serif;
    position: relative;
    overflow: hidden;
  }}
  .card {{
    position: absolute;
    top: 30px;
    left: 100px;
    right: 10px;
    bottom: 30px;
    background: #7fd1ae;
    border: 4px solid #5fb893;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 70px 60px;
    overflow: hidden;
  }}
  .bg-bars {{
    position: absolute;
    right: 30px;
    bottom: 0;
    display: flex;
    align-items: flex-end;
    gap: 8px;
    opacity: 0.22;
  }}
  .bg-bars .bar {{
    width: 56px;
    background: #3f9c78;
    border-radius: 0;
  }}
  .arrows {{
    position: absolute;
    right: 50px;
    top: 100px;
    opacity: 0.15;
  }}
  .arrows svg {{
    width: 280px;
    height: 280px;
  }}
  .title {{
    font-size: 88px;
    font-weight: 900;
    color: #000;
    line-height: 1.05;
    letter-spacing: -2px;
    position: relative;
    z-index: 2;
  }}
  .subtitle {{
    font-size: 52px;
    font-weight: 700;
    color: #0f3d3e;
    line-height: 1.15;
    margin-top: 20px;
    position: relative;
    z-index: 2;
  }}
  .brand {{
    position: absolute;
    bottom: 40px;
    right: 50px;
    font-size: 36px;
    font-weight: 400;
    color: #2f7f66;
    letter-spacing: 4px;
    z-index: 2;
  }}
</style>
</head>
<body>
  <div class="card">
    <div class="bg-bars">
      <div class="bar" style="height: 180px;"></div>
      <div class="bar" style="height: 240px;"></div>
      <div class="bar" style="height: 210px;"></div>
      <div class="bar" style="height: 300px;"></div>
      <div class="bar" style="height: 340px;"></div>
      <div class="bar" style="height: 280px;"></div>
      <div class="bar" style="height: 370px;"></div>
      <div class="bar" style="height: 420px;"></div>
      <div class="bar" style="height: 390px;"></div>
      <div class="bar" style="height: 470px;"></div>
      <div class="bar" style="height: 510px;"></div>
      <div class="bar" style="height: 480px;"></div>
      <div class="bar" style="height: 560px;"></div>
      <div class="bar" style="height: 600px;"></div>
    </div>
    <div class="arrows">
      <svg viewBox="0 0 300 300" fill="none" stroke="#0f3d3e" stroke-width="3">
        <line x1="20" y1="280" x2="140" y2="80"/>
        <polygon points="135,70 145,90 130,88" fill="#0f3d3e" stroke="none"/>
        <line x1="80" y1="280" x2="200" y2="60"/>
        <polygon points="195,50 205,70 190,68" fill="#0f3d3e" stroke="none"/>
        <line x1="140" y1="280" x2="260" y2="40"/>
        <polygon points="255,30 265,50 250,48" fill="#0f3d3e" stroke="none"/>
      </svg>
    </div>
    <div class="title">{title}</div>
    <div class="subtitle">{subtitle}</div>
    <div class="brand">SILICON SANDS</div>
  </div>
</body>
</html>"""


# TECH-EXTRA covers invert the weekly palette. Each pair is (weekly value, TECH-EXTRA value).
TECH_EXTRA_INVERSION = [
    ("#0f3d3e", "#7fd1ae"),            # pine and mint swap: background, card, subtitle, arrows
    ("color: #000;", "color: #ffffff;"),   # title: black on mint becomes white on pine
    ("#5fb893", "#0a2c2d"),            # card border
    ("#3f9c78", "#2a6b6c"),            # bar motif
    ("#2f7f66", "#b9c4c0"),            # SILICON SANDS mark
]


def cover_html(title: str, subtitle: str, tech_extra: bool = False) -> str:
    """Return the cover HTML. Pass tech_extra=True for the inverted TECH-EXTRA cover."""
    template = COVER_HTML_TEMPLATE
    if tech_extra:
        pine, mint = TECH_EXTRA_INVERSION[0]
        template = template.replace(pine, "@@PINE@@").replace(mint, pine).replace("@@PINE@@", mint)
        for weekly, inverted in TECH_EXTRA_INVERSION[1:]:
            template = template.replace(weekly, inverted)
    # Escape HTML entities in user-provided text
    safe_title = html_module.escape(title)
    # Convert newlines or | to <br> for subtitle formatting
    safe_subtitle = html_module.escape(subtitle).replace("\\n", "<br>").replace("|", "<br>")
    return template.format(title=safe_title, subtitle=safe_subtitle)


def generate_cover(title: str, subtitle: str, output_path: str = None, tech_extra: bool = False):
    """Generate a Silicon Sands branded cover image."""
    from playwright.sync_api import sync_playwright

    html_content = cover_html(title, subtitle, tech_extra)

    script_dir = Path(__file__).parent.resolve()
    html_path = script_dir / "cover_temp.html"

    if output_path is None:
        output_path = str(script_dir.parent / "cover.png")

    # Write temp HTML
    with open(html_path, "w") as f:
        f.write(html_content)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 1080, "height": 1080})
            page.goto(f"file://{html_path}")
            page.wait_for_timeout(500)
            page.screenshot(
                path=output_path,
                clip={"x": 0, "y": 0, "width": 1080, "height": 1080}
            )
            print(f"Cover image saved to: {output_path}")
            browser.close()
    finally:
        html_path.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Silicon Sands cover image")
    parser.add_argument("--title", required=True, help="Main title text")
    parser.add_argument("--subtitle", required=True, help="Subtitle text (use | or \\n for line breaks)")
    parser.add_argument("--output", default=None, help="Output PNG path (default: cover.png in skill dir)")
    parser.add_argument("--tech-extra", action="store_true",
                        help="Inverted colours for a TECH-EXTRA: mint background, pine card, light text")
    args = parser.parse_args()

    generate_cover(args.title, args.subtitle, args.output, args.tech_extra)
