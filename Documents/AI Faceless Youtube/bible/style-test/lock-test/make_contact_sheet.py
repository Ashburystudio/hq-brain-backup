#!/usr/bin/env python3
"""Create contact sheet: one row per style (I, A, F, G), 4 columns: sheet, shot-1, shot-3, exec-cutout"""
from PIL import Image
import os

STYLES = ['I', 'A', 'F', 'G']
COLUMNS = ['sheet', 'shot-1', 'shot-3', 'exec-cutout']
BASE = r'C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test\lock-test'
OUT = os.path.join(BASE, 'contact-sheet.png')

# Open all images
rows = []
for style in STYLES:
    row_imgs = []
    for col in COLUMNS:
        path = os.path.join(BASE, style, f'{col}.png')
        if not os.path.exists(path):
            # placeholder
            img = Image.new('RGBA', (512, 512), (200, 200, 200, 255))
        else:
            img = Image.open(path).convert('RGBA')
        # Resize to uniform height
        target_h = 512
        aspect = img.width / img.height
        target_w = int(target_h * aspect)
        img = img.resize((target_w, target_h), Image.LANCZOS)
        row_imgs.append(img)
    rows.append(row_imgs)

# Calculate sheet dimensions
col_widths = [max(row[i].width for row in rows) for i in range(len(COLUMNS))]
row_height = max(row[0].height for row in rows)
sheet_w = sum(col_widths) + 20 * (len(COLUMNS) + 1)
sheet_h = row_height * len(STYLES) + 20 * (len(STYLES) + 1) + 40  # extra for labels

sheet = Image.new('RGBA', (sheet_w, sheet_h), (255, 255, 255, 255))

# Paste images
for r, row_imgs in enumerate(rows):
    y = 20 + 40 + r * (row_height + 20)
    x = 20
    for c, img in enumerate(row_imgs):
        # Center in column
        cx = x + (col_widths[c] - img.width) // 2
        sheet.paste(img, (cx, y), img)
        x += col_widths[c] + 20

# Add labels
from PIL import ImageDraw, ImageFont
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("arial.ttf", 24)
    font_small = ImageFont.truetype("arial.ttf", 18)
except:
    font = ImageFont.load_default()
    font_small = ImageFont.load_default()

# Column headers
x = 20
for c, col in enumerate(COLUMNS):
    cx = x + (col_widths[c] - draw.textlength(col, font=font_small)) // 2
    draw.text((cx, 20), col, fill=(0, 0, 0), font=font_small)
    x += col_widths[c] + 20

# Row labels (style codes)
for r, style in enumerate(STYLES):
    y = 20 + 40 + r * (row_height + 20) + row_height // 2
    draw.text((5, y - 12), style, fill=(0, 0, 0), font=font)

sheet.save(OUT)
print(f"Contact sheet saved to {OUT}")
print(f"Dimensions: {sheet_w}x{sheet_h}")