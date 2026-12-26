"""Writes every app icon from a large transparent render of docs/logo.svg.

    python packaging/make-icons.py logo-1024.png   (needs Pillow)
"""
import sys
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
art = Image.open(sys.argv[1]).convert("RGBA")
art = art.crop(art.getbbox())


def icon(w, h, size):
    """The logo, `size` pixels at its longest side, centred on a transparent w x h canvas."""
    k = size / max(art.size)
    a = art.resize((max(1, round(art.width * k)), max(1, round(art.height * k))), Image.LANCZOS)
    out = Image.new("RGBA", (w, h))
    out.paste(a, ((w - a.width) // 2, (h - a.height) // 2))
    return out


def fill(s):
    return icon(s, s, s if s <= 32 else round(s * 0.97))


app = root / "src/BetterRedragonKing4KPro/Assets"
sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
fill(256).save(app / "app.ico", sizes=[(s, s) for s in sizes], append_images=[fill(s) for s in sizes[:-1]])
fill(256).save(app / "logo.png")
fill(512).save(root / "docs/logo.png")

pkg = root / "packaging/Assets"
for scale in (100, 200):
    q, k = ("" if scale == 100 else ".scale-200"), scale // 100
    icon(150 * k, 150 * k, 96 * k).save(pkg / f"Square150x150Logo{q}.png")
    icon(310 * k, 150 * k, 96 * k).save(pkg / f"Wide310x150Logo{q}.png")
    fill(50 * k).save(pkg / f"StoreLogo{q}.png")
    fill(44 * k).save(pkg / f"Square44x44Logo{q}.png")
# Taskbar, Start and Alt+Tab: exact sizes, drawn without a coloured plate behind them.
for s in (16, 24, 32, 48, 256):
    for form in ("", "_altform-unplated", "_altform-lightunplated"):
        fill(s).save(pkg / f"Square44x44Logo.targetsize-{s}{form}.png")
