#!/usr/bin/env python3
import os
import sys
import traceback

log_path = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test\test_log.txt"

with open(log_path, "w") as log:
    log.write("Starting test\n")
    log.flush()

    base_path = r"C:\Users\robdl\Documents\AI Faceless Youtube\bible\style-test"
    output_path = os.path.join(base_path, "contact-sheet-2.png")

    try:
        from PIL import Image, ImageDraw, ImageFont
        log.write("PIL imported OK\n")
        log.flush()
    except Exception as e:
        log.write(f"PIL import failed: {e}\n")
        traceback.print_exc(file=log)
        log.flush()
        sys.exit(1)

    styles = ['G', 'H', 'I', 'J', 'K']
    shots = [1, 2, 3, 4]

    for style in styles:
        for shot in shots:
            path = os.path.join(base_path, style, f"shot-{shot}.png")
            if os.path.exists(path):
                log.write(f"Found: {path}\n")
            else:
                log.write(f"MISSING: {path}\n")
            log.flush()

    log.write("All checks passed, creating contact sheet...\n")
    log.flush()

    cell_width = 400
    cell_height = 225
    margin = 10
    label_height = 30
    cols = 4
    rows = 5

    sheet_width = cols * cell_width + (cols + 1) * margin
    sheet_height = rows * (cell_height + label_height) + (rows + 1) * margin

    log.write(f"Sheet size: {sheet_width}x{sheet_height}\n")
    log.flush()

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
            log.write(f"Loading {img_path}\n")
            log.flush()
            img = Image.open(img_path)
            img_resized = img.resize((cell_width, cell_height), Image.Resampling.LANCZOS)
            sheet.paste(img_resized, (x, y + label_height))
            log.write(f"Pasted {style}-{shot}\n")
            log.flush()

    sheet.save(output_path, quality=95)
    log.write(f"Saved to {output_path}\n")
    log.write("DONE\n")
    log.flush()