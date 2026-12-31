# Same as portrait.py for the second portrait. Its white coat melts into the white background, so the coat's edge is traced by hand.
# python portrait-jude.py in.jpg out.png look.jpg
import sys, numpy as np; from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(np.float32); W = im.width; mn = a.min(-1); f8 = lambda m: Image.fromarray((m * 255).astype('uint8')); K = 4
COAT = [(0, 702), (0, 673), (11, 657), (11, 640), (28, 613), (49, 598), (62, 566), (69, 550), (83, 524), (102, 487), (125, 465), (146, 440), (160, 416), (172, 404), (200, 397), (235, 388), (262, 376), (281, 368), (300, 340), (440, 320), (471, 299), (478, 308), (484, 324), (490, 345), (498, 365), (522, 377), (545, 393), (570, 413), (591, 435), (606, 459), (617, 489), (624, 525), (625, 560), (623, 600), (617, 635), (606, 666), (596, 702)]
c = Image.new('L', (W * K, W * K)); ImageDraw.Draw(c).polygon([(x * K, y * K) for x, y in COAT], fill=255); coat = np.asarray(c.filter(ImageFilter.GaussianBlur(5)).resize((W, W), 3)).astype(np.float32) / 255
g = Image.new('L', (W + 2, W + 2), 255); g.paste(f8(mn >= 236), (1, 1)); ImageDraw.floodfill(g, (0, 0), 128); m = np.asarray(g)[1:-1, 1:-1] != 128  # head: everything the white cannot reach
near = np.asarray(f8(~m).filter(ImageFilter.MaxFilter(7))) > 0; head = np.where(near, np.clip((246 - mn) / 130, 0, 1), 1.) * (np.asarray(f8(m).filter(ImageFilter.MaxFilter(3))) > 0); head[372:] = 0
A = np.maximum(coat, head); hm = (head >= coat)[..., None]
o = np.where(hm & (A[..., None] > .03), np.clip((a - 252 * (1 - A[..., None])) / np.maximum(A[..., None], .03), 0, 255), a)
o = Image.fromarray(np.dstack([o, A * 255]).astype('uint8'), 'RGBA'); o.save(sys.argv[2]); b = Image.new('RGBA', o.size, '#E4698A'); b.alpha_composite(o); b.convert('RGB').save(sys.argv[3], quality=93)
