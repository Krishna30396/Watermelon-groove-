"""Makes the film files in home/films from the numbered pictures in the website pack.
Run from the project folder:  python -I home/tools/encode-films.py pack home/films
full  = the supplied pictures, untouched (tablets and laptops)
phone = a crop that follows the subject, at the supplied detail (phones; opening film must stay under 4 MB)
"""
import sys, glob, io, os, json, shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
src, out = sys.argv[1:3]
fr = lambda p: sorted(glob.glob(os.path.join(src, p, '*.webp')))
clamp = lambda t: min(1, max(0, t))
def sm(a, b, v): t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t)
lamp, water, scan = fr('frames_a/1 lamp'), fr('frames_a/2 water to crown'), fr('frames_b/3 scan to glove')
FILMS = {  # name: frames, phone crop width, phone crop center, quality
  'crown': (lamp + water[1:] + scan, 620, lambda i: .325 + .175 * sm(24, 54, i), 60),
  'aligner': (fr('frames_b/4 aligner'), 540, lambda i: .5, 60),
  'guard': (fr('frames_b/5 night guard'), 540, lambda i: .5, 60),
  'slice': (fr('frames_a/6 watermelon slice'), 920, lambda i: .5, 60),
}
STILLS = {'lamp': ('crown', 0), 'water': ('crown', 150), 'scan': ('crown', 196), 'block': ('crown', 229), 'glove': ('crown', 318),
          'aligner': ('aligner', 83), 'moon': ('guard', 4), 'guard': ('guard', 95), 'slice': ('slice', 0)}
def crop(path, w, c, q):
    im = Image.open(path).convert('RGB'); x = int(min(1280 - w, max(0, c * 1280 - w / 2)))
    b = io.BytesIO(); im.crop((x, 0, x + w, 716)).save(b, 'WEBP', quality=q, method=6); return x, b.getvalue()
os.makedirs(out, exist_ok=True); index = {}
for name, (files, w, c, q) in FILMS.items():
    n = len(files)
    with ThreadPoolExecutor(6) as ex: ph = list(ex.map(lambda i: crop(files[i], w, c(i), q), range(n)))
    sets = {'full': [open(f, 'rb').read() for f in files], 'phone': [b for _, b in ph]}
    rough = [i for i in range(n) if i % 8 == 0 or i == n - 1]      # pack 0: the whole movement, coarsely
    even = [i for i in range(0, n, 2) if i not in rough]; odd = [i for i in range(1, n, 2) if i not in rough]
    packs = [rough] + [l[k:k + 24] for l in (even, odd) for k in range(0, len(l), 24)]
    index[name] = {'n': n, 'w': w, 'x': [x for x, _ in ph], 'packs': packs, 'size': {}}
    for s, data in sets.items():
        for k, p in enumerate(packs): open(f'{out}/{name}-{s}-{k}.bin', 'wb').write(b''.join(data[i] for i in p))
        index[name]['size'][s] = [len(b) for b in data]
        print(name, s, n, 'frames', round(sum(map(len, data)) / 1048576, 2), 'MB; first pack', round(sum(len(data[i]) for i in rough) / 1024), 'KB')
json.dump(index, open(f'{out}/index.json', 'w'), separators=(',', ':'))
for s, (f, i) in STILLS.items():
    files, w, c, _ = FILMS[f]; shutil.copyfile(files[i], f'{out}/still-{s}.webp')
    if s == 'slice': w = 740  # the still shows the whole slice
    open(f'{out}/still-{s}-phone.webp', 'wb').write(crop(files[i], w, c(i), 66)[1])
