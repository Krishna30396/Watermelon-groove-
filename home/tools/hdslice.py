"""Builds a sharp watermelon slice (site/img/slice-hd.webp, twice the size of slice-big.webp).
The film zooms into the same slice, so later frames hold finer real detail. Each is lined up with
the whole slice, and only its fine detail is added. Color and light stay from the whole slice.
Run in home/tools: python hdslice.py"""
import glob, numpy as np, torch, torch.nn.functional as F
from PIL import Image
torch.set_num_threads(4)
FS = sorted(glob.glob('../../pack/frames_a/6 watermelon slice/*.webp'))
T = lambda im: torch.from_numpy(np.asarray(im, np.float32) / 255).permute(2, 0, 1)[None]
base = T(Image.open('../site/img/slice-big.webp').convert('RGBA')); a0 = base[:, 3:]; base = base[:, :3]
_, _, h, w = base.shape
def blur(x, s):
    r = int(3 * s) + 1; k = torch.exp(-torch.arange(-r, r + 1.) ** 2 / (2 * s * s)); k = (k / k.sum())
    c = x.shape[1]; x = F.conv2d(F.pad(x, (r, r, 0, 0), 'replicate'), k.view(1, 1, 1, -1).repeat(c, 1, 1, 1), groups=c)
    return F.conv2d(F.pad(x, (0, 0, r, r), 'replicate'), k.view(1, 1, -1, 1).repeat(c, 1, 1, 1), groups=c)
def grid(H, W):  # slice pixels, centred, in units of half its width
    y, x = torch.meshgrid((torch.arange(H) + .5) / H * h - h / 2, (torch.arange(W) + .5) / W * w - w / 2, indexing='ij'); return x / (w / 2), y / (w / 2)
def place(P, D, H, W):
    x, y = grid(H, W); u = P[0] * x + P[1] * y + P[2]; v = P[3] * x + P[4] * y + P[5]
    g = torch.stack([u, v * 1280 / 716], -1)[None]
    if D is not None: g = g + F.interpolate(D, (H, W), mode='bicubic', align_corners=True).permute(0, 2, 3, 1)
    return g
def fit(frame, P, steps, D=None, lr=.004, scale=3, bl=2.):
    H, W = h // scale, w // scale; A = F.interpolate(a0, (H, W), mode='area'); hp = lambda q: q - blur(q, 9)
    B = blur(F.interpolate(base, (H, W), mode='area'), bl / 2); fr = blur(frame, bl)
    P = P.clone().requires_grad_(True); par = [{'params': [P], 'lr': lr}]
    if D is not None: D = D.clone().requires_grad_(True); par = [{'params': [P], 'lr': lr / 5}, {'params': [D], 'lr': lr / 3}]
    o = torch.optim.Adam(par)
    for i in range(steps):
        g = place(P, D, H, W); S = F.grid_sample(fr, g, align_corners=False, padding_mode='border')
        ok = ((g.abs() < .99).all(-1)[:, None]) * (A > .98); e = (hp(S) - hp(B)).abs().mean(1, keepdim=True) + .3 * (S - B).abs().mean(1, keepdim=True)
        L = ((e / (e + .08)) * ok).sum() / ok.sum()
        if D is not None: L = L + 40 * ((D[..., 1:] - D[..., :-1]) ** 2).mean() + 40 * ((D[..., 1:, :] - D[..., :-1, :]) ** 2).mean()
        o.zero_grad(); L.backward(); o.step()
    return P.detach(), (D.detach() if D is not None else None), float(L)
# Frame 36: whole slice, before the zoom. Start from its size on screen, then follow the zoom frame by frame
P = torch.tensor([.65, 0, 0, 0, .65, .1]); best = None
f = T(Image.open(FS[37]).convert('RGB'))
for s in (.6, .66, .72, .78):
    for ty in (-.03, .04, .11):
        q = fit(f, torch.tensor([s, 0, .02, 0, s, ty]), 25, scale=8, bl=5., lr=.01)
        if best is None or q[2] < best[2]: best = q
P = best[0]; got = {}
for k in range(37, 63):
    f = T(Image.open(FS[k]).convert('RGB')); P, _, L = fit(f, P, 45 if k > 37 else 90, scale=4)
    sharp = float((f - blur(f, 1.5)).abs().mean()); print(k, 'width', round(float(P[0]) * 1280), 'fit', round(L, 3), 'detail', round(sharp * 1000, 2)); got[k] = P
torch.save(got, 'hdslice.tmp')
# Combine: base color and light, fine detail from frames 46, 51, 55 and 59 where they match it
got = torch.load('hdslice.tmp'); H, W = 2 * h, 2 * w
up = lambda x: F.interpolate(x, (H, W), mode='bicubic', align_corners=False).clamp(0, 1)
B, Al = up(base), up(a0); low = blur(B, 5); num = 0; den = 1e-6; views = {}
for k, val in ((46, .6), (51, 1.), (55, 1.6), (59, 1.6)):
    f = T(Image.open(FS[k]).convert('RGB')); D = torch.zeros(1, 2, 9, 15)
    P, D, L = fit(f, got[k], 50, D, scale=3); g = place(P, D, H, W); S = F.grid_sample(f, g, mode='bicubic', align_corners=False, padding_mode='border').clamp(0, 1)
    inside = blur(((g.abs() < .985).all(-1)[:, None]).float(), 10); inside = ((inside - .6) / .4).clamp(0, 1)
    Sl = blur(S, 5); off = blur((blur(S, 3) - blur(B, 3)).abs().mean(1, keepdim=True), 6)          # the bite, drops and shifted parts differ from the whole slice
    off2 = blur(((blur(S, 1.6) - blur(S, 5)) - (blur(B, 1.6) - blur(B, 5))).abs().mean(1, keepdim=True), 9)
    m = inside * (1 - ((off - .05) / .05).clamp(0, 1)) * (1 - ((off2 - .016) / .02).clamp(0, 1)) * val
    num = num + (S - Sl) * m; den = den + m; views[k] = (S, m)
cover = blur((den / 1.).clamp(0, 1), 4); det = num / den; own = (B - low) * 1.25
# Weighting in favor of the sharpest view keeps fibers crisp instead of averaging them away
out = low + det * cover * 1.18 + own * (1 - cover)
out = out + (out - blur(out, 1.1)) * .55
grain = torch.randn(1, 1, H, W, generator=torch.Generator().manual_seed(3)); out = out + (blur(grain, .7)) * .012
edge = ((Al - .5) * 1.7 + .5).clamp(0, 1)
rgba = torch.cat([out.clamp(0, 1), edge], 1)[0].permute(1, 2, 0).numpy()
im = Image.fromarray((rgba * 255 + .5).astype('uint8'), 'RGBA'); im.save('../site/img/slice-hd.webp', quality=88, method=6, alpha_quality=95)
print(im.size, 'covered', round(float((cover * Al).sum() / Al.sum()), 2))
if __import__('sys').argv[1:]:
    p = __import__('sys').argv[1]; q = lambda t: Image.fromarray((t[0].permute(1, 2, 0).clamp(0, 1).numpy() * 255).astype('uint8'))
    s = Image.new('RGB', (1720, 1230), '#F8C1C3'); s.paste(im.resize((860, 421), 3), (0, 0), im.resize((860, 421), 3)); s.paste(q(cover.repeat(1, 3, 1, 1)).resize((430, 210)), (880, 0))
    for i, k in enumerate((51, 59)): s.paste(q(views[k][1].repeat(1, 3, 1, 1)).resize((400, 196)), (880 + i * 410, 216))
    for i, (x, y) in enumerate(((330, 150), (800, 330), (880, 20))):
        c = (x, y, x + 565, y + 390)
        s.paste(q(B).crop(c), (i * 573, 430)); s.paste(im.crop(c), (i * 573, 828), im.crop(c))
    s.save(p)
