"""Six more logo concepts for The Doron + comparison page. Usage: python concepts.py LOGODIR"""
import sys, os
LOGO = sys.argv[1]
sys.argv = ['make_logo.py', LOGO]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_logo as ml  # regenerates the current logo files (unchanged)

INK, CREAM, BRICK, DARK, EMBER = '#141210', '#eeeae4', '#c8371e', '#12100e', '#ff7a52'
OUT = os.path.join(LOGO, 'concepts'); os.makedirs(OUT, exist_ok=True)

# each symbol: f(fg, accent, bg, uid) -> svg body in a 128x128 box
def s_network(fg, ac, bg, u):
    return ml.mark(fg, ac).replace('dcut', 'dcut' + u)

def s_door(fg, ac, bg, u):
    return ('<path fill-rule="evenodd" fill="%s" d="M30 22H54A42 42 0 0 1 54 106H30Z M44 36H54A28 28 0 0 1 54 92H44Z"/>'
            '<path fill="%s" d="M44 36H54A28 28 0 0 1 54 92H44Z"/>'
            '<path fill="%s" d="M44 36L66 46V102L44 92Z"/>'
            '<circle cx="61" cy="72" r="2.6" fill="%s"/>' % (fg, ac, fg, ac))

def s_pixel(fg, ac, bg, u):
    rows = ['XXXX.', 'X...X', 'X...X', 'X.o.X', 'X...X', 'X...X', 'XXXX.']
    cell, gap = 13, 3; x0, y0 = (128 - (5 * 16 - 3)) / 2, (128 - (7 * 16 - 3)) / 2
    out = ''
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == '.': continue
            out += '<rect x="%.1f" y="%.1f" width="13" height="13" rx="3.5" fill="%s"/>' % (x0 + c * 16, y0 + r * 16, ac if ch == 'o' else fg)
    return out

def s_circuit(fg, ac, bg, u):
    pad = lambda x, y: '<circle cx="%s" cy="%s" r="8.5" fill="%s"/><circle cx="%s" cy="%s" r="3.5" fill="%s"/>' % (x, y, fg, x, y, bg)
    return ('<path d="M38 50V100H58A36 36 0 0 0 58 28H38" fill="none" stroke="%s" stroke-width="10" stroke-linejoin="round"/>' % fg
            + '<path d="M38 64H56" stroke="%s" stroke-width="6"/>' % ac
            + '<rect x="56" y="54" width="20" height="20" rx="3" fill="%s"/>' % ac
            + '<path d="M61 50v4M71 50v4M61 74v4M71 74v4M76 59h4M76 69h4" stroke="%s" stroke-width="3"/>' % ac
            + pad(38, 28) + pad(38, 50))

def s_orbit(fg, ac, bg, u):
    return ('<g fill="none" stroke-linecap="round">'
            '<ellipse cx="60" cy="72" rx="50" ry="17" transform="rotate(-24 60 72)" stroke="%s" stroke-width="4"/>'
            '<circle cx="54" cy="74" r="22" stroke="%s" stroke-width="13"/>'
            '<path d="M82 18V96" stroke="%s" stroke-width="13"/>'
            '<path d="M18 92A50 17 -24 0 0 66 80" transform="rotate(0)" stroke="%s" stroke-width="0"/>'
            '</g><circle cx="105" cy="51" r="7" fill="%s"/>' % (ac, fg, fg, ac, ac))

def s_interlock(fg, ac, bg, u):
    D = 'M16 32H44A32 32 0 0 1 44 96H16Z M30 46H44A18 18 0 0 1 44 82H30Z'
    O = 'M54 64a28 28 0 1 0 56 0a28 28 0 1 0 -56 0Z M68 64a14 14 0 1 0 28 0a14 14 0 1 0 -28 0Z'
    return ('<defs><clipPath id="cd%s"><path clip-rule="evenodd" d="%s"/></clipPath></defs>'
            '<path fill-rule="evenodd" fill="%s" d="%s"/><path fill-rule="evenodd" fill="%s" d="%s"/>'
            '<path fill-rule="evenodd" fill="%s" clip-path="url(#cd%s)" d="%s"/>' % (u, D, fg, D, fg, O, ac, u, O))

def s_link(fg, ac, bg, u):
    return ('<g fill="none" stroke="%s" stroke-width="13"><circle cx="40" cy="64" r="22"/><circle cx="88" cy="64" r="22"/></g>'
            '<path d="M40 64H88" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
            '<circle cx="40" cy="64" r="8" fill="%s"/><circle cx="88" cy="64" r="8" fill="%s"/>' % (fg, ac, ac, ac))

def s_gift(fg, ac, bg, u):
    D = 'M30 30H54A40 40 0 0 1 54 110H30Z'
    return ('<defs><clipPath id="cg%s"><path d="%s"/></clipPath></defs>'
            '<path fill="%s" d="%s"/>'
            '<g clip-path="url(#cg%s)" fill="%s"><rect x="48" y="20" width="12" height="100"/><rect x="20" y="64" width="90" height="12"/></g>'
            '<g fill="none" stroke="%s" stroke-width="5" stroke-linejoin="round">'
            '<path d="M54 30C44 14 30 18 36 26C40 31 48 30 54 30Z"/><path d="M54 30C64 14 78 18 72 26C68 31 60 30 54 30Z"/></g>'
            '<circle cx="54" cy="30" r="5" fill="%s"/>' % (u, D, fg, D, u, ac, ac, ac))

def lower_wordmark(fg, ac):
    # lowercase "doron": x-height 48, stroke 12, baseline y=72, ascender from y=0
    st = 'fill="none" stroke="%s" stroke-width="12"' % fg
    return ('<g %s><circle cx="24" cy="48" r="18"/><path d="M42 0V72"/>'
            '<circle cx="82" cy="48" r="18"/>'
            '<path d="M122 24V72M122 52A24 24 0 0 1 148 28"/>'
            '<circle cx="182" cy="48" r="18"/>'
            '<path d="M222 24V72M222 72V48A20 20 0 0 1 262 48V72"/></g>'
            '<circle cx="82" cy="48" r="6" fill="%s"/><circle cx="182" cy="48" r="6" fill="%s"/>' % (st, ac, ac)), 268

C = [
    ('network', 'Network D', 'Current design. A D whose curve holds a small network: your business at the centre, wired to every system.', s_network, 'caps'),
    ('doorway', 'Open door', 'The D is a doorway with the door swung open and light spilling out: The Doron opens the door to growth.', s_door, 'caps'),
    ('pixel', 'Pixel D', 'A D built from rounded data blocks with one red block at its heart. Reads as software, data and automation.', s_pixel, 'caps'),
    ('circuit', 'Circuit D', 'One continuous circuit trace draws the D and feeds a red chip: hardware, automation and robotics in one line.', s_circuit, 'caps'),
    ('orbit', 'Orbit d', 'A lowercase d with a red orbit and satellite: cloud and AI circling your business. Friendly and modern.', s_orbit, 'caps'),
    ('interlock', 'D + O link', 'The D and the O of Doron interlock, and where they meet turns red: two parts joined into one system.', s_interlock, 'caps'),
    ('gift', 'Gift D', 'Doron means gift in Greek and Hebrew. The D is a wrapped present with a red ribbon: technology as a gift to your business.', s_gift, 'caps'),
    ('link', 'Linked oo', 'The two o\'s of doron become connected nodes. Pairs with a soft lowercase wordmark for an approachable feel.', s_link, 'lower'),
]

def tile(fn, bg, fg, ac, u):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><rect width="128" height="128" rx="28" fill="%s"/>%s</svg>' % (bg, fn(fg, ac, bg, u))

def lockup(fn, style, fg, ac, bg, u):
    sym = fn(fg, ac, bg, u)
    if style == 'caps':
        wm, ww = ml.wordmark(ac)
        body = '%s<g transform="translate(-6 0)">%s</g><g fill="%s" transform="translate(116 44)">%s</g>' % (
            '', '<g>%s</g>' % sym, fg, wm)
        body = '<g>%s</g>%s<g fill="%s" transform="translate(116 44)">%s</g>' % (sym, ml.the(118, 22, fg), fg, wm)
        W = 116 + ww + 8
    else:
        wm, ww = lower_wordmark(fg, ac)
        body = '<g>%s</g><g transform="translate(124 28)">%s</g>' % (sym, wm)
        W = 124 + ww + 8
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="12 0 %d 128">%s</svg>' % (W - 12, body)

cards = ''
for i, (key, name, why, fn, style) in enumerate(C):
    t = tile(fn, DARK, CREAM, BRICK, 't%d' % i)
    tb = tile(fn, BRICK, '#ffffff', DARK, 'b%d' % i)
    lk = lockup(fn, style, INK, BRICK, '#ffffff', 'l%d' % i)
    lkd = lockup(fn, style, CREAM, EMBER, DARK, 'd%d' % i)
    for suffix, s in (('icon', t), ('icon-brick', tb), ('logo', lk), ('logo-white', lkd)):
        open(os.path.join(OUT, '%s-%s.svg' % (key, suffix)), 'w', encoding='utf-8').write(s)
    cards += ('<article class="card" id="%s"><div class="row"><div class="ic">%s</div><div class="ic">%s</div>'
              '<div class="tx"><h2>%s</h2><p>%s</p></div></div>'
              '<div class="lk light">%s</div><div class="lk dark">%s</div></article>' % (key, t, tb, name, why, lk, lkd))

page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Doron logo concepts</title>
<meta name="claude:search" content="Eight logo concepts for The Doron, a technology company, side by side: network D, open door, pixel D, circuit D, orbit d, interlocking D and O, gift D and linked oo. Each shows app icons and the full logo on light and dark. A logo options and brand exploration board.">
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;800&display=swap" rel="stylesheet">
<style>
/* VOICE occasion: a studio presenting logo routes to a client
   IDEA a pin-up board of printed logo cards
   PICTURE every concept drawn large on its own colours
   COLOUR stone ground, white cards, warm black and brick
   TYPE Schibsted Grotesk
   LAYOUT title row, then two columns of concept cards; one column on phones */
:root{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--ink:light-dark(#141210,#eeeae4);--mute:light-dark(#5b5650,#a9a29a);--panel:light-dark(#fff,#211e1b);--line:light-dark(#cdc8c0,#3a3530)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}
h1,h2{margin:0;font-weight:800;letter-spacing:-.02em;line-height:1.1}
h1{font-size:clamp(32px,4vw,48px)}h2{font-size:22px;margin-bottom:6px}
p{margin:0;color:var(--mute)}
.band{padding:clamp(28px,5vw,64px) max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:12px 40px;margin-bottom:28px}
.top p{max-width:56ch}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:22px;padding:22px;display:grid;gap:14px;align-content:start}
.row{display:grid;grid-template-columns:96px 96px minmax(0,1fr);gap:14px;align-items:center}
.ic svg{display:block;width:96px;height:96px}
.lk{border-radius:16px;padding:28px 32px;display:grid;place-items:center}
.lk svg{width:100%;max-width:440px;height:auto}
.light{background:#fff;border:1px solid #e2ded8}
.dark{background:#12100e}
@media(max-width:900px){.grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.row{grid-template-columns:72px 72px}.row .tx{grid-column:1/-1}.ic svg{width:72px;height:72px}.lk{padding:20px}}
</style></head><body>
<section class="band"><div class="wrap">
<div class="top"><h1>The Doron logo concepts</h1><p>Eight directions, each shown as an app icon, a red social icon, and the full logo on light and dark. Tell me the name of the one you like, or two to combine.</p></div>
<div class="grid">%CARDS%</div>
</div></section></body></html>'''
open(os.path.join(LOGO, 'logo-concepts.html'), 'w', encoding='utf-8').write(page.replace('%CARDS%', cards))
print('ok', len(C))
