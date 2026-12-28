# Lightens the rendered card pictures, saves them for the web and writes each card's own colour. python home/tools/cards.py <folder with PNGs>
import sys, json, os
from PIL import Image
P = 'home/site/src/panels.json'; data = json.load(open(P, encoding='utf8'))
def lum(c): f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4; r, g, b = [f(x / 255) for x in c]; return .2126 * r + .7152 * g + .0722 * b
def ratio(a, b): a, b = lum(a), lum(b); return (max(a, b) + .05) / (min(a, b) + .05)
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
for p in data:
    for c in p['cards']:
        if not c.get('pic'): continue
        im = Image.open(os.path.join(sys.argv[1], c['pic'] + '.png')).convert('RGB'); g = 1 if c.get('ink') else 1.55 if c['pic'] == 'married' else 1.22
        im = im.point([round(255 * (i / 255) ** (1 / g)) for i in range(256)] * 3); im.save(f"home/site/img/card-{c['pic']}.webp", quality=86, method=6)
        t = im.crop((60, 100, 480, 340)).resize((42, 24)); px = [t.getpixel((x, y)) for x in range(42) for y in range(24)]; ink = hx(c.get('ink', '#33291F'))
        c['color'] = '#%02X%02X%02X' % tuple(sum(q[i] for q in px) // len(px) for i in range(3)); print(c['pic'], c['color'], 'lowest contrast', round(min(ratio(q, ink) for q in px), 1))
json.dump(data, open(P, 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=1)
