import sys, urllib.request, os
B = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
pairs = [("oswald/Oswald%5Bwght%5D.ttf", "Oswald[wght].ttf"),
         ("oswald/OFL.txt", "OFL-Oswald.txt"),
         ("librecaslontext/LibreCaslonText%5Bwght%5D.ttf", "LibreCaslonText[wght].ttf"),
         ("librecaslontext/LibreCaslonText-Italic%5Bwght%5D.ttf", "LibreCaslonText-Italic[wght].ttf"),
         ("librecaslontext/OFL.txt", "OFL-LibreCaslonText.txt")]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for src, name in pairs:
    data = urllib.request.urlopen(urllib.request.Request(B + src, headers={"User-Agent": "font-fetch"}), timeout=60).read()
    if name.endswith(".ttf") and data[:4] not in (b"\x00\x01\x00\x00", b"true", b"OTTO"):
        sys.exit(f"not a font: {name}")
    open(os.path.join(out, name), "wb").write(data); print(name, len(data))
