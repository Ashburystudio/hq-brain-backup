# Printable poster (also the free preview): py poster.py <still.png> <out.jpg> "Names" "Subtitle" [focus x 0-1] [PREVIEW]
import sys
from PIL import Image, ImageDraw, ImageFont
src, out, names, sub = sys.argv[1:5]; fx = float(sys.argv[5]) if len(sys.argv) > 5 else .5
W, H, M = 2400, 3000, 130; bg, ink, red = '#fbf4ea', '#3a2322', '#b3323c'
im = Image.open(src).convert('RGB'); w, h = W-2*M, 2140; k = h/im.height; im = im.resize((round(im.width*k), h), Image.LANCZOS)
x = round((im.width-w)*fx); p = Image.new('RGB', (W, H), bg); p.paste(im.crop((x, 0, x+w, h)), (M, M)); d = ImageDraw.Draw(p)
f = lambda n, s: ImageFont.truetype(f'C:/Windows/Fonts/{n}.ttf', s)
d.text((W/2, 2480), names, font=f('palab', 210), fill=ink, anchor='mm'); d.text((W/2, 2680), sub, font=f('palai', 110), fill=red, anchor='mm')
if sys.argv[-1] == 'PREVIEW':
    t = Image.new('RGBA', (W*2, W*2), (0, 0, 0, 0)); e = ImageDraw.Draw(t)
    for y in range(0, W*2, 520):
        for q in range(0, W*2, 1500): e.text((q, y), 'PREVIEW', font=f('palab', 220), fill=(255, 255, 255, 105))
    t = t.rotate(30).crop((W//2, W//2, W//2+W, W//2+H)); p.paste(t, (0, 0), t)
p.save(out, quality=92, dpi=(300, 300))
