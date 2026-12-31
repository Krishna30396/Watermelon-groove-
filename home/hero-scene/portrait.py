# Lifts the real portrait off its white studio background. Only the background goes; the person is not altered.
# python portrait.py in.jpg out.png look.jpg
import sys, numpy as np; from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(np.float32); W = im.width; mn = a.min(-1)
pad = Image.new('L', (W + 2, W + 2), 255); pad.paste(Image.fromarray(((mn >= 249) * 255).astype('uint8')), (1, 1)); ImageDraw.Draw(pad).line([(0, W + 1), (W + 1, W + 1)], fill=0)
ImageDraw.floodfill(pad, (0, 0), 128); m = np.asarray(pad)[1:-1, 1:-1] != 128
Y, X = np.mgrid[:W, :W]; m &= ~((X > 612) & (Y > 560))  # a stray bit of sleeve, cut off from the body
A = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9))).astype(np.float32) / 255
near = np.asarray(Image.fromarray(((~m) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(45))) > 0
hair = near & ((Y < 425) | (X > 520))  # beside the hair, how dark a pixel is says how much hair it holds
A = np.where(hair, np.clip((246 - mn) / 150, 0, 1) * (np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0), A)
c = np.where(A[..., None] > .03, np.clip((a - 255 * (1 - A[..., None])) / np.maximum(A[..., None], .03), 0, 255), 0)
o = Image.fromarray(np.dstack([c, A * 255]).astype('uint8'), 'RGBA'); o.save(sys.argv[2]); b = Image.new('RGBA', o.size, '#E4698A'); b.alpha_composite(o); b.convert('RGB').save(sys.argv[3], quality=93)
