import sys
from PIL import Image
# recorta o elenco (fundo verde) à caixa do personagem e centraliza num quadrado de 1024, com margem
im = Image.open(sys.argv[1]).convert("RGB"); px = im.load(); w, h = im.size
xs = []; ys = []
for y in range(0, h, 2):
    for x in range(0, w, 2):
        r, g, b = px[x, y]
        if not (g > 120 and g > r * 1.4 and g > b * 1.4): xs.append(x); ys.append(y)
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); m = 12
im = im.crop((max(0, x0 - m), max(0, y0 - m), min(w, x1 + m), min(h, y1 + m)))
s = max(im.size); bgc = im.getpixel((2, 2)); out = Image.new("RGB", (s, s), bgc)
out.paste(im, ((s - im.width) // 2, s - im.height)); out.resize((1024, 1024)).save(sys.argv[2])
