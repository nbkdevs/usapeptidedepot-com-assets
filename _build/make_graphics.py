#!/usr/bin/env python3
"""Generate crisp icons, store tiles, and screenshots using Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path("/workspace/softrank/peptides-bulk/usapeptidedepot.com")
SCR = BASE / "screenshots"
KIT = BASE / "browser-kits"
SCR.mkdir(parents=True, exist_ok=True)
KIT.mkdir(parents=True, exist_ok=True)

def get_font(size):
    for p in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def get_reg_font(size):
    for p in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_icon(path: Path, size: int, bg1, bg2, badge_text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (size, size), bg1)
    d = ImageDraw.Draw(img)
    for y in range(size):
        t = y / max(1, size - 1)
        r = int(bg1[0] * (1 - t) + bg2[0] * t)
        g = int(bg1[1] * (1 - t) + bg2[1] * t)
        b = int(bg1[2] * (1 - t) + bg2[2] * t)
        d.line([(0, y), (size, y)], fill=(r, g, b))
    pad = max(2, size // 10)
    d.rounded_rectangle([pad, pad, size - pad, size - pad], radius=max(3, size // 5), outline=(255, 255, 255), width=max(1, size // 32))
    f = get_font(max(8, int(size * 0.34)))
    bbox = d.textbbox((0, 0), badge_text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((size - tw) / 2, (size - th) / 2 - bbox[1] / 2), badge_text, fill=(255, 255, 255), font=f)
    img.save(path, "PNG")

def draw_card_screen(path: Path, w: int, h: int, title: str, subtitle: str, rows: list, accent=(56, 189, 248)):
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (w, h), (15, 23, 42))
    d = ImageDraw.Draw(img)
    margin = int(w * 0.06)
    d.rounded_rectangle([margin, int(h * 0.06), w - margin, h - int(h * 0.06)], radius=24, fill=(30, 41, 59), outline=(51, 65, 85), width=3)
    d.rectangle([margin, int(h * 0.06), w - margin, int(h * 0.06) + 12], fill=accent)
    f_title = get_font(max(22, int(min(w, h) * 0.052)))
    f_sub = get_reg_font(max(15, int(min(w, h) * 0.028)))
    f_k = get_reg_font(max(16, int(min(w, h) * 0.028)))
    f_v = get_font(max(20, int(min(w, h) * 0.036)))
    y = int(h * 0.12)
    d.text((margin + 36, y), title, fill=(248, 250, 252), font=f_title)
    y += int(min(w, h) * 0.075)
    d.text((margin + 36, y), subtitle, fill=(148, 163, 184), font=f_sub)
    y += int(min(w, h) * 0.07)
    box_h = max(64, int((h * 0.60) / max(1, len(rows))) - 14)
    for k, v in rows:
        d.rounded_rectangle([margin + 36, y, w - margin - 36, y + box_h], radius=14, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
        d.rectangle([margin + 36, y + 10, margin + 44, y + box_h - 10], fill=accent)
        d.text((margin + 60, y + 12), k, fill=(148, 163, 184), font=f_k)
        d.text((margin + 60, y + int(box_h * 0.45)), v, fill=(241, 245, 249), font=f_v)
        y += box_h + 14
    d.text((margin + 36, h - int(h * 0.11)), "For laboratory research use only. Not medical advice.", fill=(100, 116, 139), font=f_sub)
    img.save(path, "PNG")

# 1. Extension & VS Code icons
for sz in (16, 48, 128):
    draw_icon(BASE / f"vial-dilution-bench/extensions/firefox/icons/icon{sz}.png", sz, (14, 116, 144), (15, 23, 42), "VB")
    draw_icon(BASE / f"coldchain-vial-tracker/extensions/edge/icons/icon{sz}.png", sz, (2, 132, 199), (15, 23, 42), "CC")
draw_icon(BASE / "coa-lot-verifier/extensions/vscode/icon.png", 128, (37, 99, 235), (15, 23, 42), "QA")

# 2. Edge Store graphics
draw_icon(SCR / "edge-logo-300x300.png", 300, (2, 132, 199), (15, 23, 42), "CC")
draw_card_screen(SCR / "edge-tile-440x280.png", 440, 280, "Cold-Chain Vial Log", "2-8C & -20C Excursion Checker", [("Band", "2 to 8 °C Refrigerated"), ("Status", "OK · 0 Excursions")], (56, 189, 248))
draw_card_screen(SCR / "edge-screenshot-1-1280x800.png", 1280, 800, "Cold-Chain Vial Storage Log", "Offline temperature excursion checker for laboratory freezers & refrigerators", [
    ("Storage Band", "Refrigerated Stock (2.0 to 8.0 °C)"),
    ("Logged Readings", "4.2 °C (12 h) · 5.1 °C (8 h) · 9.4 °C (2 h)"),
    ("Excursion Audit", "Status: WATCH — 1 excursion (2.0 h total)"),
    ("Estimated Retention Window", "26 days remaining under standard lab protocol"),
], (56, 189, 248))
draw_card_screen(SCR / "edge-screenshot-2-1280x800.png", 1280, 800, "Lyophilized Freezer Band (-20 °C)", "Evaluate -25 to -15 °C long-term storage logs with zero network permissions", [
    ("Storage Band", "Lyophilized Freezer (-25.0 to -15.0 °C)"),
    ("Logged Readings", "-20.1 °C (48 h) · -19.4 °C (48 h)"),
    ("Excursion Audit", "Status: OK — 0 excursions detected"),
    ("Estimated Retention Window", "365 days nominal stability window"),
], (45, 212, 191))

# 3. Firefox AMO graphics
draw_card_screen(SCR / "firefox-screenshot-1-1280x800.png", 1280, 800, "Vial Dilution & Stock Bench", "Offline stock concentration & micro-tube aliquot planner", [
    ("Lyophilized Mass / Solvent", "10.0 mg in 2.0 mL solvent"),
    ("Stock Concentration", "5.0 mg/mL (5.0 µg/µL)"),
    ("Aliquot Plan (250 µL tubes)", "8 full aliquot tubes · 0 µL remainder"),
    ("Mass per Tube & Molarity", "1250 µg / tube · 3522.37 µM (at 1419.5 Da)"),
], (56, 189, 248))

# 4. Amazon Appstore graphics
draw_icon(SCR / "amazon-icon-114x114.png", 114, (14, 116, 144), (15, 23, 42), "VB")
draw_icon(SCR / "amazon-icon-512x512.png", 512, (14, 116, 144), (15, 23, 42), "VB")
draw_card_screen(SCR / "amazon-feature-1024x500.png", 1024, 500, "Vial Dilution & Stock Bench", "Offline laboratory concentration & micro-tube aliquot planner", [
    ("Stock Concentration", "5.0 mg/mL · 5.0 µg/µL"),
    ("Micro-Tube Aliquots", "8 full tubes (250 µL each) · 1250 µg / tube"),
], (45, 212, 191))
draw_card_screen(SCR / "amazon-phone-1-1080x1920.png", 1080, 1920, "Vial Dilution Bench", "Stock Concentration Calculator", [
    ("Vial Mass", "10.0 mg lyophilized powder"),
    ("Solvent Volume", "2.0 mL analytical diluent"),
    ("Concentration", "5.0 mg/mL (5.0 µg/µL)"),
    ("Molarity (1419.5 Da)", "3.5224 mM (3522.37 µM)"),
], (45, 212, 191))
draw_card_screen(SCR / "amazon-phone-2-1080x1920.png", 1080, 1920, "Aliquot Split Planner", "Equal micro-tube distribution", [
    ("Total Stock Volume", "2000 µL"),
    ("Tube Size", "250 µL micro-centrifuge tubes"),
    ("Full Aliquot Count", "8 tubes · 0 µL remainder"),
    ("Mass per Tube", "1250 µg per aliquot"),
], (56, 189, 248))
draw_card_screen(SCR / "amazon-phone-3-1080x1920.png", 1080, 1920, "Bench Reference", "Offline in-vitro lab helper", [
    ("Permissions", "None — 100% offline math"),
    ("Unit Conversions", "mg/mL · µg/µL · mM · µM"),
    ("Use Scope", "Analytical laboratory research only"),
], (99, 102, 241))

# 5. Product Hunt / Peerlist / Indie Hackers (Tool A)
draw_icon(SCR / "producthunt-icon-240x240.png", 240, (30, 64, 175), (15, 23, 42), "LM")
draw_card_screen(SCR / "producthunt-gallery-1270x760.png", 1270, 760, "Lab Solution Molarity & Dilution Calculator", "Open-source Go, npm & Python toolkit for analytical solution prep", [
    ("Molarity Engine", "10 mg / 2 mL at 1419.5 Da → 3.5224 mM (3522.37 µM)"),
    ("Serial Dilution (C1V1 = C2V2)", "5 mM → 0.5 mM in 1000 µL → 100 µL stock + 900 µL diluent"),
    ("Sequence MW & Hydropathy", "GHK → 340.38 Da · Net charge +1.1 · Basic solubility class"),
], (56, 189, 248))

print("All graphics generated in", SCR)
