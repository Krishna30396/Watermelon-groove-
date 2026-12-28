# Draws the still map and works out the markers, from OpenStreetMap files (roads, green, dent .json). python -I home/tools/map.py <folder>
import json, sys, math, os
S, N, W, E = 29.535, 29.670, -95.755, -95.560; K = math.cos(math.radians(29.6)); WD = 1000; HT = round(WD * (N - S) / ((E - W) * K))
US = (29.5936, -95.6533)  # approximate: placed by house numbers along New Territory Blvd. To be confirmed
load = lambda f: json.load(open(os.path.join(sys.argv[1], f + '.json'), encoding='utf8'))['elements']
xy = lambda a, o: ((o - W) / (E - W) * WD, (N - a) / (N - S) * HT)
def thin(p, t):  # fewer points, same line
    if len(p) < 3: return p
    (x0, y0), (x1, y1) = p[0], p[-1]; L = math.hypot(x1 - x0, y1 - y0); far = lambda q: abs((x1 - x0) * (y0 - q[1]) - (x0 - q[0]) * (y1 - y0)) / L if L > 1e-6 else math.hypot(q[0] - x0, q[1] - y0)
    d, i = max((far(q), i) for i, q in enumerate(p[1:-1], 1)); return [p[0], p[-1]] if d < t else thin(p[:i + 1], t)[:-1] + thin(p[i:], t)
def path(g, t, close=False):
    p = [xy(q['lat'], q['lon']) for q in g if q]; half = len(p) // 2; p = thin(p[:half + 1], t)[:-1] + thin(p[half:], t) if close else thin(p, t)
    out, last = '', None
    for x, y in p:
        c = (round(x), round(y)) if close and t > .9 else (round(x, 1), round(y, 1))
        if c != last: out += ('L' if out else 'M') + f'{c[0]:g} {c[1]:g}'; last = c
    return out + ('Z' if close else '') if 'L' in out else ''
def area(g): p = [xy(q['lat'], q['lon']) for q in g if q]; return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2
def rings(e):  # joins the pieces of a large lake or park
    if e['type'] == 'way': return [e['geometry']]
    parts = [m['geometry'] for m in e['members'] if m.get('role') != 'inner' and m.get('geometry')]; out = []
    while parts:
        r = list(parts.pop(0)); more = True
        while more and r[0] != r[-1]:
            more = False
            for i, q in enumerate(parts):
                if q[0] == r[-1]: r += q[1:]
                elif q[-1] == r[-1]: r += q[::-1][1:]
                else: continue
                parts.pop(i); more = True; break
        out.append(r)
    return out
roads, green, dent = load('roads'), load('green'), load('dent'); water = park = river = ''
for e in green:
    t = e['tags']
    if 'waterway' in t: river += path(e['geometry'], .5) if t['waterway'] == 'river' else ''; continue
    for r in rings(e):
        if area(r) < 14: continue
        if t.get('natural') == 'water': water += path(r, .5, True)
        else: park += path(r, .7, True)
lines = lambda *k: ''.join(path(w['geometry'], .45) for w in roads if w['tags']['highway'] in k)
big, mid, low = lines('motorway', 'trunk'), lines('primary', 'secondary'), lines('tertiary')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WD} {HT}"><path fill="#F1E8D9" d="M0 0h{WD}v{HT}H0z"/><path fill="#DDE3C8" d="{park}"/><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path stroke="#BBD3D9" stroke-width="6" d="{river}"/></g><path fill="#BBD3D9" d="{water}"/><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path stroke="#FFFCF6" stroke-width="1.5" d="{low}"/><path stroke="#FFFCF6" stroke-width="3" d="{mid}"/><path stroke="#DCC6A2" stroke-width="6.4" d="{big}"/><path stroke="#FBF1DD" stroke-width="4" d="{big}"/></g></svg>'
open('home/site/img/map.svg', 'w', encoding='utf8', newline='\n').write(svg)
# Markers: only a place and which weekend days its listed hours mention. No names are kept
def days(h):
    sat = sun = False
    for r in (h or '').split(';'):
        if 'off' in r.split('"')[0]: continue
        if 'Sa' in r: sat = True
        if 'Su' in r: sun = True
    return sat, sun
M = []
for e in dent:
    c = e.get('center', e); x, y = xy(c['lat'], c['lon'])
    if 24 < x < WD - 20 and 14 < y < HT - 14: M.append([x, y, *days(e['tags'].get('opening_hours'))])
ux, uy = xy(*US)
for _ in range(400):  # neighbours in one building are nudged apart so each can be seen
    for i, a in enumerate(M):
        for b in M[i + 1:]:
            dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy)
            if d < 27: k = (27 - d) / 4; dx, dy = (dx / d, dy / d) if d > .01 else (math.cos(i), math.sin(i)); a[0] -= dx * k; a[1] -= dy * k; b[0] += dx * k; b[1] += dy * k
        d = math.hypot(a[0] - ux, a[1] - uy)
        if d < 40: a[0] += (a[0] - ux) / d * 2; a[1] += (a[1] - uy) / d * 2
json.dump({'us': [round(ux / WD * 100, 2), round(uy / HT * 100, 2)], 'w': WD, 'h': HT, 'others': [[round(x / WD * 100, 2), round(y / HT * 100, 2), int(a), int(b)] for x, y, a, b in M]}, open('home/site/src/map.json', 'w', newline='\n'))
print(WD, HT, 'svg KB', len(svg) // 1024, 'markers', len(M), 'saturday', sum(m[2] for m in M), 'sunday', sum(m[3] for m in M), 'us', ux, uy)
