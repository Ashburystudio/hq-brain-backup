#!/usr/bin/env python3
"""
Create a contact sheet for the G0 style test.
6 rows (styles A-F) x 4 columns (shots 1-4)
Each cell labeled with style code and shot number.
"""
import os
from PIL import Image, ImageDraw, ImageFont

base_path = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test"
output_path = os.path.join(base_path, "contact-sheet.png")

styles = ['A', 'B', 'C', 'D', 'E', 'F']
shots = [1, 2, 3, 4]

# Load all images
images = {}
for style in styles:
    for shot in shots:
        path = os.path.join(base_path, style, f"shot-{shot}.png")
        if os.path.exists(path):
            img = Image.open(path)
            images[(style, shot)] = img
        else:
            print(f"Missing: {path}")
            images[(style, shot)] = None

# Determine cell size - use the first image's size as reference
# but we'll resize to a consistent size
cell_width = 400
cell_height = 225  # 16:9 aspect

# Create contact sheet
cols = 4
rows = 6
margin = 10
label_height = 30

sheet_width = cols * cell_width + (cols + 1) * margin
sheet_height = rows * (cell_height + label_height) + (rows + 1) * margin

sheet = Image.new('RGB', (sheet_width, sheet_height), color='white')
draw = ImageDraw.Draw(sheet)

# Try to load a font
try:
    font = ImageFont.truetype("arial.ttf", 16)
    small_font = ImageFont.truetype("arial.ttf", 12)
except:
    font = ImageFont.load_default()
    small_font = ImageFont.load_default()

style_names = {
    'A': 'Ink noir',
    'B': 'Painted graphic novel',
    'C': 'Clean line',
    'D': 'Engraving',
    'E': 'Screenprint poster',
    'F': 'Cinematic digital comic'
}

shot_names = {
    1: 'Face',
    2: 'Scale',
    3: 'Crowd',
    4: 'Symbol'
}

for row_idx, style in enumerate(styles):
    for col_idx, shot in enumerate(shots):
        x = margin + col_idx * (cell_width + margin)
        y = margin + row_idx * (cell_height + label_height + margin)
        
        # Draw label background
        label_bg = Image.new('RGB', (cell_width, label_height), color='#f0f0f0')
        sheet.paste(label_bg, (x, y))
        
        # Draw label text
        label_text = f"{style} - Shot {shot}: {shot_names[shot]}"
        style_text = f"Style {style}: {style_names[style]}"
        
        # Center the text
        bbox = draw.textbbox((0, 0), label_text, font=font)
        text_w = bbox[2] - bbox[0]
        text_x = x + (cell_width - text_w) // 2
        draw.text((text_x, y + 5), label_text, fill='black', font=font)
        
        # Draw style name smaller
        bbox2 = draw.textbbox((0, 0), style_text, font=small_font)
        text_w2 = bbox2[2] - bbox2[0]
        text_x2 = x + (cell_width - text_w2) // 2
        draw.text((text_x2, y + 22), style_text, fill='gray', font=small_font)
        
        # Paste image
        img = images.get((style, shot))
        if img:
            # Resize to fit cell maintaining aspect ratio
            img_resized = img.resize((cell_width, cell_height), Image.Resampling.LANCZOS)
            sheet.paste(img_resized, (x, y + label_height))

# Save
sheet.save(output_path, quality=95)
print(f"Contact sheet saved to {output_path}")
print(f"Size: {sheet_width}x{sheet_height}")