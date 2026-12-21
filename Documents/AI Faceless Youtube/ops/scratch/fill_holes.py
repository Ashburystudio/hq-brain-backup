import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
cut_p, rgb_p, out_p = sys.argv[1:4]
cut = Image.open(cut_p).convert('RGBA'); rgb = Image.open(rgb_p).convert('RGB')
assert cut.size == rgb.size
a = cut.getchannel('A')
b = a.point(lambda v: 255 if v >= 200 else 0)
W, H = b.size
pad = Image.new('L', (W+2, H+2), 0); pad.paste(b, (1, 1))
ImageDraw.floodfill(pad, (0, 0), 128)          # outside background -> 128
pad = pad.crop((1, 1, W+1, H+1))
holes = pad.point(lambda v: 255 if v == 0 else 0)  # enclosed, not opaque
hb = holes.getbbox(); n = sum(holes.histogram()[255:])
print('hole pixels', n, 'bbox', hb)
holes = holes.filter(ImageFilter.MaxFilter(5))
newa = ImageChops.lighter(a, holes)
out = Image.composite(rgb.convert('RGBA'), cut, holes)
out.putalpha(newa)
out.save(out_p, optimize=True)
print('saved', out_p, out.size, out.mode)
