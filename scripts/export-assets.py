#!/usr/bin/env python3
"""Export brand assets embedded in public/index.html into real files.

- public/assets/svg/<id>.svg   : every asset in the page's #dA data block
- public/assets/favicon.svg    : favicon
- public/assets/png/...        : a few PNGs the page links to directly
                                  (favicon, apple-touch-icon, og:image)
- public/assets/logo-email.png : logo for the email signature (360 px wide)

PNGs are rendered with headless Chrome. Run:  python3 scripts/export-assets.py
"""
import json, os, re, shutil, subprocess, sys, tempfile, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CHROME = os.environ.get("CHROME") or next(
    (p for p in [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        shutil.which("google-chrome") or "", shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ] if p and os.path.exists(p)), None)

# (asset id, width px, output path relative to public/)
PNGS = [
    ("jarvis_favicon", 32, "assets/png/jarvis_favicon_32px.png"),
    ("jarvis_app_icon_gradient", 180, "assets/png/jarvis_app_icon_gradient_180px.png"),
    ("jarvis_slide_chia_chuong_16x9", 1920, "assets/png/jarvis_slide_chia_chuong_16x9_1920px.png"),
    ("jarvis_logo_ngang_circle", 360, "assets/logo-email.png"),
]


def load_assets():
    html = (PUB / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="dA">(.*?)</script>', html, re.S)
    return {a["id"]: a for a in json.loads(m.group(1))}


def size(svg):
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1).split()
    return float(vb[2]), float(vb[3])


def render_png(svg, width, out):
    vw, vh = size(svg)
    h = round(width * vh / vw)
    with tempfile.TemporaryDirectory() as td:
        (pathlib.Path(td) / "a.svg").write_text(svg, encoding="utf-8")
        page = pathlib.Path(td) / "p.html"
        page.write_text(
            f'<html><body style="margin:0;background:transparent">'
            f'<img src="a.svg" style="display:block;width:{width}px;height:{h}px"></body></html>',
            encoding="utf-8")
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--default-background-color=00000000", f"--window-size={width},{h}",
            f"--user-data-dir={td}/profile", f"--screenshot={out}", page.as_uri(),
        ], check=True, capture_output=True, timeout=60)


def main():
    assets = load_assets()
    svg_dir = PUB / "assets" / "svg"
    svg_dir.mkdir(parents=True, exist_ok=True)
    for a in assets.values():
        (svg_dir / f"{a['id']}.svg").write_text(a["svg"], encoding="utf-8")
    (PUB / "assets" / "favicon.svg").write_text(assets["jarvis_favicon"]["svg"], encoding="utf-8")
    print(f"SVG: {len(assets)} files -> {svg_dir.relative_to(ROOT)}")

    if not CHROME:
        sys.exit("Chrome/Chromium not found (set CHROME=/path/to/chrome) - PNGs skipped")
    for aid, w, rel in PNGS:
        render_png(assets[aid]["svg"], w, PUB / rel)
        print(f"PNG: {rel}")


if __name__ == "__main__":
    main()
