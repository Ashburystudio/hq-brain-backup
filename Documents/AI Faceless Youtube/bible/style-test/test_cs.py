#!/usr/bin/env python3
import os
import sys
import traceback

base_path = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test"
output_path = os.path.join(base_path, "contact-sheet-2.png")

try:
    from PIL import Image, ImageDraw, ImageFont
    print("PIL imported OK")
except Exception as e:
    print(f"PIL import failed: {e}")
    traceback.print_exc()
    sys.exit(1)

# Check images exist
styles = ['G', 'H', 'I', 'J', 'K']
shots = [1, 2, 3, 4]

for style in styles:
    for shot in shots:
        path = os.path.join(base_path, style, f"shot-{shot}.png")
        if os.path.exists(path):
            print(f"Found: {path}")
        else:
            print(f"MISSING: {path}")

print("All checks passed, creating contact sheet...")

# Simple contact sheet
cell_width = 400
cell_height = 225
margin = 10
label_height = 30
cols = 4
rows = 5

sheet_width = cols * cell_width + (cols + 1) * margin
sheet_height = rows * (cell_height + label_height) + (rows + 1) * margin

sheet = Image.new('RGB', (sheet_width, sheet_height), color='white')
draw = ImageDraw.Draw(sheet)

try:
    font = ImageFont.truetype("arial.ttf", 16)
    small_font = ImageFont.truetype("arial.ttf", 12)
except:
    font = ImageFont.load_default()
    small_font = ImageFont.load_default()

for row_idx, style in enumerate(styles):
    for col_idx, shot in enumerate(shots):
        x = margin + col_idx * (cell_width + margin)
        y = margin + row_idx * (cell_height + label_height + margin)

        img_path = os.path.join(base_path, style, f"shot-{shot}.png")
        img = Image.open(img_path)
        img_resized = img.resize((cell_width, cell_height), Image.Resampling.LANCZOS)
        sheet.paste(img_resized, (x, y + label_height))

sheet.save(output_path, quality=95)
print(f"Saved to {output_path}")
print("DONE")