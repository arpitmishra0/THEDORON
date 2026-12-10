"""Generate The Doron logo SVGs. Usage: python make_logo.py OUTDIR"""
import sys, os

out = sys.argv[1]
os.makedirs(out, exist_ok=True)

INK, CREAM, BRICK, DARK = "#141210", "#eeeae4", "#c8371e", "#12100e"

# ---- symbol: a D whose bowl holds a small network (core + two nodes) ----
def mark(fg, accent, gap=None):
    """128x128 symbol: a D whose bowl holds a small network. Nodes are cut out of the D with a mask."""
    NODES = ((75.5, 36.4), (89.0, 64.0), (75.5, 91.6))
    cut = ''.join('<circle cx="%s" cy="%s" r="11" fill="#000"/>' % n for n in NODES)
    m = ('<defs><mask id="dcut" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">'
         '<rect width="128" height="128" fill="#fff"/>%s</mask></defs>' % cut)
    d = ('<path mask="url(#dcut)" fill-rule="evenodd" fill="%s" d="M30 22H54A42 42 0 0 1 54 106H30Z '
         'M44 36H54A28 28 0 0 1 54 92H44Z"/>' % fg)
    wires = ('<path d="%s" stroke="%s" stroke-width="4.5" stroke-linecap="round" fill="none"/>'
             % (''.join('M56 64L%s %s' % n for n in NODES), accent))
    nodes = ''.join('<circle cx="%s" cy="%s" r="7" fill="%s"/>' % (x, y, accent) for x, y in NODES)
    core = '<circle cx="56" cy="64" r="10" fill="%s"/>' % accent
    return m + d + wires + nodes + core

def tile(bg, fg, accent, size=128):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="%d" height="%d">'
            '<rect width="128" height="128" rx="28" fill="%s"/>%s</svg>' % (size, size, bg, mark(fg, accent, bg)))

# ---- wordmark: hand-built geometric capitals, cap height 64, stroke 14 ----
def D(x): return ('<path fill-rule="evenodd" d="M{0} 0H{1}A32 32 0 0 1 {1} 64H{0}Z M{2} 14H{1}A18 18 0 0 1 {1} 50H{2}Z"/>'
                  .format(x, x + 22, x + 14))
def O(x, dot=None):
    c = x + 32
    s = '<path fill-rule="evenodd" d="M{0} 32a32 32 0 1 0 64 0a32 32 0 1 0 -64 0Z M{1} 32a18 18 0 1 0 36 0a18 18 0 1 0 -36 0Z"/>'.format(x, x + 14)
    if dot: s += '<circle cx="%d" cy="32" r="8" fill="%s"/>' % (c, dot)
    return s
def R(x): return ('<path fill-rule="evenodd" d="M{0} 0H{1}A19 19 0 0 1 {1} 38H{2}V64H{0}Z M{2} 13H{1}A6 6 0 0 1 {1} 25H{2}Z"/>'
                  '<path d="M{3} 33H{4}L{5} 64H{6}Z"/>').format(x, x + 25, x + 14, x + 22, x + 37, x + 54, x + 38)
def N(x): return ('<path d="M{0} 64V0H{1}L{2} 38V0H{3}V64H{2}L{1} 26V64Z"/>'.format(x, x + 14, x + 40, x + 54))

def wordmark(accent):
    # D 54, O 64, R 54, O 64, N 54, gap 9
    g = 9; xs = [0]
    for w in (54, 64, 54, 64): xs.append(xs[-1] + w + g)
    body = D(xs[0]) + O(xs[1], accent) + R(xs[2]) + O(xs[3]) + N(xs[4])
    return body, xs[4] + 54  # width

def the(x, y, color):
    # small "THE" drawn with strokes, height 14
    return ('<g fill="none" stroke="%s" stroke-width="4" stroke-linecap="square" transform="translate(%s %s)">'
            '<path d="M0 0H12M6 0V14"/><path d="M20 0V14M31 0V14M20 7H31"/>'
            '<path d="M39 0V14M39 0H49M39 7H47M39 14H49"/></g>' % (color, x, y))

def lockup(fg, accent, gapcol, with_bg=None):
    wm, ww = wordmark(accent)
    # symbol 128 tall; wordmark block = THE(14) + 10 + 64 = 88, centred vertically
    sx = 0; tx = 122; top = 20
    W = tx + ww + 4; H = 128
    bg = '<rect width="%d" height="%d" fill="%s"/>' % (W + 64, H + 64, with_bg) if with_bg else ''
    pad = 32 if with_bg else 0
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%d %d %d %d" width="%d" height="%d">%s'
           '<g>%s</g>%s<g fill="%s" transform="translate(%d %d)">%s</g></svg>'
           % (24 - pad, -pad, W - 24 + 2 * pad, H + 2 * pad, W - 24 + 2 * pad, H + 2 * pad,
              bg.replace('<rect ', '<rect x="%d" y="%d" ' % (-pad, -pad)) if bg else '',
              mark(fg, accent, gapcol), the(tx + 2, top + 2, fg), fg, tx, top + 24, wm))
    return svg

def stacked(fg, accent, gapcol):
    wm, ww = wordmark(accent)
    W = max(ww, 128); mx = (W - 128) / 2
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 240" width="%d" height="240">'
            '<g transform="translate(%s 0)">%s</g>%s<g fill="%s" transform="translate(0 176)">%s</g></svg>'
            % (W, W, mx, mark(fg, accent, gapcol), the((W - 49) / 2, 146, fg), fg, wm))

files = {
    'doron-icon.svg': tile(DARK, CREAM, BRICK),
    'doron-icon-brick.svg': tile(BRICK, '#ffffff', DARK),
    'doron-logo.svg': lockup(INK, BRICK, '#ffffff'),
    'doron-logo-white.svg': lockup(CREAM, '#ff7a52', DARK),
    'doron-logo-stacked.svg': stacked(INK, BRICK, '#ffffff'),
    'doron-symbol.svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 12 88 104" width="88" height="104">%s</svg>' % mark(INK, BRICK, '#ffffff'),
}
for n, s in files.items():
    open(os.path.join(out, n), 'w', encoding='utf-8').write(s)
print('\n'.join(files))
