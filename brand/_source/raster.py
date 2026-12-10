"""Rasterise The Doron logo to PNG with Pillow (same geometry as make_logo.py). Usage: python raster.py OUTDIR"""
import sys, os, math
from PIL import Image, ImageDraw, ImageChops

OUT = sys.argv[1]
INK, CREAM, BRICK, DARK, EMBER, WHITE = (20, 18, 16), (238, 234, 228), (200, 55, 30), (18, 16, 14), (255, 122, 82), (255, 255, 255)
NODES = [(54 + 35 * math.cos(math.radians(a)), 64 + 35 * math.sin(math.radians(a))) for a in (-52, 0, 52)]
SS = 4  # supersampling


class Canvas:
    def __init__(self, w, h, scale, ox=0, oy=0):
        self.k = scale * SS
        self.ox, self.oy = ox, oy
        self.size = (round(w * self.k), round(h * self.k))
        self.img = Image.new('RGBA', self.size, (0, 0, 0, 0))

    def P(self, x, y):
        return ((x - self.ox) * self.k, (y - self.oy) * self.k)

    def mask(self):
        return Image.new('L', self.size, 0)

    def rect(self, m, x0, y0, x1, y1, v=255):
        ImageDraw.Draw(m).rectangle([self.P(x0, y0), self.P(x1, y1)], fill=v)

    def circle(self, m, cx, cy, r, v=255):
        ImageDraw.Draw(m).ellipse([self.P(cx - r, cy - r), self.P(cx + r, cy + r)], fill=v)

    def halfdisk(self, m, cx, cy, r, v=255):  # right half
        ImageDraw.Draw(m).pieslice([self.P(cx - r, cy - r), self.P(cx + r, cy + r)], -90, 90, fill=v)

    def poly(self, m, pts, v=255):
        ImageDraw.Draw(m).polygon([self.P(*p) for p in pts], fill=v)

    def line(self, m, a, b, w, v=255):
        ImageDraw.Draw(m).line([self.P(*a), self.P(*b)], fill=v, width=max(1, round(w * self.k)))
        for p in (a, b):  # round caps
            self.circle(m, p[0], p[1], w / 2, v)

    def paint(self, m, color):
        layer = Image.new('RGBA', self.size, color + (255,))
        self.img.paste(layer, (0, 0), m)

    def save(self, name, bg=None):
        im = self.img.resize((self.size[0] // SS, self.size[1] // SS), Image.LANCZOS)
        if bg:
            base = Image.new('RGBA', im.size, bg + (255,))
            base.alpha_composite(im); im = base
        im.save(os.path.join(OUT, name))
        print(name, im.size)


def mark(c, fg, accent, dx=0, dy=0):
    m = c.mask()
    c.rect(m, 30 + dx, 22 + dy, 54 + dx, 106 + dy); c.halfdisk(m, 54 + dx, 64 + dy, 42)
    c.rect(m, 44 + dx, 36 + dy, 54 + dx, 92 + dy, 0); c.halfdisk(m, 54 + dx, 64 + dy, 28, 0)
    for x, y in NODES: c.circle(m, x + dx, y + dy, 11, 0)
    c.paint(m, fg)
    a = c.mask()
    for x, y in NODES:
        c.line(a, (56 + dx, 64 + dy), (x + dx, y + dy), 4.5)
        c.circle(a, x + dx, y + dy, 7)
    c.circle(a, 56 + dx, 64 + dy, 10)
    c.paint(a, accent)


def wordmark(c, fg, accent, x0, y0):
    m = c.mask(); dot = c.mask()
    xs = [0, 63, 136, 199, 272]
    # D
    x = x0 + xs[0]
    c.rect(m, x, y0, x + 22, y0 + 64); c.halfdisk(m, x + 22, y0 + 32, 32)
    c.rect(m, x + 14, y0 + 14, x + 22, y0 + 50, 0); c.halfdisk(m, x + 22, y0 + 32, 18, 0)
    # O, O
    for i in (1, 3):
        cx = x0 + xs[i] + 32
        o = c.mask(); c.circle(o, cx, y0 + 32, 32); c.circle(o, cx, y0 + 32, 18, 0)
        m = ImageChops.lighter(m, o)
    c.circle(dot, x0 + xs[1] + 32, y0 + 32, 8)
    # R
    x = x0 + xs[2]
    r = c.mask()
    c.rect(r, x, y0, x + 25, y0 + 38); c.halfdisk(r, x + 25, y0 + 19, 19); c.rect(r, x, y0 + 38, x + 14, y0 + 64)
    c.rect(r, x + 14, y0 + 13, x + 25, y0 + 25, 0); c.halfdisk(r, x + 25, y0 + 19, 6, 0)
    c.poly(r, [(x + 22, y0 + 33), (x + 37, y0 + 33), (x + 54, y0 + 64), (x + 38, y0 + 64)])
    m = ImageChops.lighter(m, r)
    # N
    x = x0 + xs[4]
    c.poly(m, [(x, y0 + 64), (x, y0), (x + 14, y0), (x + 40, y0 + 38), (x + 40, y0), (x + 54, y0), (x + 54, y0 + 64), (x + 40, y0 + 64), (x + 14, y0 + 26), (x + 14, y0 + 64)])
    c.paint(m, fg); c.paint(dot, accent)


def the(c, fg, x, y):
    m = c.mask()
    def seg(a, b): c.rect(m, min(a[0], b[0]) - 2 + x, min(a[1], b[1]) - 2 + y, max(a[0], b[0]) + 2 + x, max(a[1], b[1]) + 2 + y)
    for a, b in [((0, 0), (12, 0)), ((6, 0), (6, 14)), ((20, 0), (20, 14)), ((31, 0), (31, 14)), ((20, 7), (31, 7)),
                 ((39, 0), (39, 14)), ((39, 0), (49, 0)), ((39, 7), (47, 7)), ((39, 14), (49, 14))]:
        seg(a, b)
    c.paint(m, fg)


def icon(name, bg, fg, accent, px):
    c = Canvas(128, 128, px / 128)
    m = c.mask(); ImageDraw.Draw(m).rounded_rectangle([c.P(0, 0), c.P(128, 128)], radius=28 * c.k, fill=255); c.paint(m, bg)
    mark(c, fg, accent); c.save(name)


def lockup(name, fg, accent, px_w, bg=None):
    W = 452 - 24; c = Canvas(W, 128, px_w / W, ox=24)
    mark(c, fg, accent); the(c, fg, 124, 22); wordmark(c, fg, accent, 122, 44); c.save(name, bg)


def stacked(name, fg, accent, px_w):
    c = Canvas(326, 240, px_w / 326)
    mark(c, fg, accent, dx=99); the(c, fg, (326 - 49) / 2, 146); wordmark(c, fg, accent, 0, 176); c.save(name)


os.makedirs(OUT, exist_ok=True)
icon('doron-icon-512.png', DARK, CREAM, BRICK, 512)
icon('doron-icon-brick-512.png', BRICK, WHITE, DARK, 512)
icon('favicon-32.png', DARK, CREAM, BRICK, 32)
icon('apple-touch-icon-180.png', DARK, CREAM, BRICK, 180)
lockup('doron-logo.png', INK, BRICK, 2000)
lockup('doron-logo-white.png', CREAM, EMBER, 2000)
lockup('doron-logo-on-white.png', INK, BRICK, 2000, bg=WHITE)
stacked('doron-logo-stacked.png', INK, BRICK, 1200)
