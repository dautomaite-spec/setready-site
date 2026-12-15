"""Kopieert de screenshots uit setready/docs/verkoop/beeld en zet ze om naar webp voor de site.

Gebruik: python scripts/beeld.py [pad-naar-beeldmap]
"""
import sys
from pathlib import Path

from PIL import Image

SITE = Path(__file__).resolve().parent.parent
BRON = Path(sys.argv[1]) if len(sys.argv) > 1 else SITE.parent / "setready" / "docs" / "verkoop" / "beeld"
DOEL = SITE / "img" / "schermen"
MAX_KB = 200

BREEDTE = {
    "01-figurant-start": 560,
    "03-figurant-quitclaim": 560,
    "04-figurant-tekenen": 560,
    "05-figurant-klaar": 560,
    "06-aftekenlijst-desktop": 1280,
    "08-quitclaims": 1280,
    "10-inzagelog": 1280,
    "15-tablet-scherm": 1280,
}

DOEL.mkdir(parents=True, exist_ok=True)
for naam, breedte in BREEDTE.items():
    bron = BRON / f"{naam}.png"
    doel = DOEL / f"{naam}.webp"
    with Image.open(bron) as im:
        im = im.convert("RGB")
        if im.width > breedte:
            im = im.resize((breedte, round(im.height * breedte / im.width)), Image.LANCZOS)
        kwaliteit = 82
        while True:
            im.save(doel, "WEBP", quality=kwaliteit, method=6)
            kb = doel.stat().st_size / 1024
            if kb <= MAX_KB or kwaliteit <= 50:
                break
            kwaliteit -= 8
    print(f"{doel.name:32} {im.width}x{im.height}  {kb:6.1f} KB  q{kwaliteit}")

# Uitsneden voor smalle schermen: het belangrijkste deel van een desktopscherm, zodat de tekst op een telefoon leesbaar blijft.
SNEDEN = {
    "06-aftekenlijst-desktop": (276, 100, 1056, 600),
    "08-quitclaims": (276, 100, 1100, 640),
    "10-inzagelog": (276, 100, 1180, 460),
    "15-tablet-scherm": (0, 160, 1470, 1300),
}
for naam, vak in SNEDEN.items():
    doel = DOEL / f"{naam}-m.webp"
    with Image.open(BRON / f"{naam}.png") as im:
        im = im.convert("RGB").crop(vak)
        if im.width > 720:
            im = im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS)
        im.save(doel, "WEBP", quality=82, method=6)
    print(f"{doel.name:32} {im.width}x{im.height}  {doel.stat().st_size/1024:6.1f} KB")
print("Let op: wijkt de verhouding af, pas dan width/height in index.html aan.")
