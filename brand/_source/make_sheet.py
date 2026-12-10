"""Build logo-sheet.html from the SVGs. Usage: python make_sheet.py LOGODIR"""
import re, sys, os
os.chdir(sys.argv[1])
_n = [0]
def svg(n, size=None):
    s = open(n, encoding='utf-8').read()
    s = re.sub(r' width="[^"]+" height="[^"]+"', '', s, count=1)
    _n[0] += 1
    s = s.replace('dcut', 'dcut%d' % _n[0])
    if size: s = s.replace('<svg ', '<svg width="%d" height="%d" ' % (size, size), 1)
    return s

html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheet_template.html'), encoding='utf-8').read() if False else None
T = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Doron logo</title>
<meta name="claude:search" content="Logo sheet for The Doron, a technology company. Shows the D symbol with a small network inside its bowl, the custom DORON lettering, light and dark versions, app icons at several sizes and the brand colours. A brand identity and logo guidelines page.">
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;800&display=swap" rel="stylesheet">
<style>
/* VOICE occasion: a brand reveal, quiet and confident
   IDEA a printed brand guidelines sheet
   PICTURE the logo itself, large, on its own colours
   COLOUR stone, warm black, brick, cream
   TYPE Schibsted Grotesk
   LAYOUT big lockup band, then dark/stacked/brick row, then icons, meaning and colours */
:root{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--ink:light-dark(#141210,#eeeae4);--mute:light-dark(#5b5650,#a9a29a);--panel:light-dark(#fff,#211e1b);--line:light-dark(#cdc8c0,#3a3530)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}
h1,h2{margin:0;font-weight:800;letter-spacing:-.02em;line-height:1.05}
h1{font-size:clamp(32px,4vw,48px)}h2{font-size:22px;margin-bottom:10px}
p{margin:0;color:var(--mute);max-width:62ch}
.band{padding:clamp(32px,5vw,72px) max(5vw,16px)}
.wrap{max-width:1180px;margin:0 auto}
.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:12px 40px;margin-bottom:28px}
.stage{border-radius:24px;display:grid;place-items:center;padding:clamp(28px,7vw,96px) clamp(20px,5vw,64px)}
.stage svg{width:100%;max-width:760px;height:auto}
.light{background:#fff;border:1px solid #e2ded8}
.dark{background:#12100e}
.brick{background:#c8371e}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:16px}
.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.cell{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:24px;display:grid;gap:14px;align-content:start}
.cell .stage{padding:32px 24px;border-radius:16px;min-height:200px}
.cell .stage svg{max-width:260px}
.cell .stage.brick svg{max-width:120px}
.sizes{display:flex;align-items:end;gap:18px;flex-wrap:wrap}
.sizes svg{display:block}
.sizes span{display:block;font-size:13px;color:var(--mute);text-align:center;margin-top:6px}
.sw{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.sw div{border-radius:14px;height:96px;padding:12px;display:flex;flex-direction:column;justify-content:end;font-size:14px;font-weight:600}
.sw small{font-weight:400;opacity:.8;font-size:13px}
.why{display:grid;grid-template-columns:minmax(0,140px) minmax(0,1fr);gap:28px;align-items:center}
.why .stage{padding:20px}
.lbl{font-size:14px;color:var(--mute)}
@media(max-width:860px){.grid,.two{grid-template-columns:minmax(0,1fr)}.sw{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head><body>
<section class="band"><div class="wrap">
  <div class="top"><h1>The Doron logo</h1><p>A D that holds a small network: your business at the centre, connected to the systems that run it.</p></div>
  <div class="stage light">{logo}</div>
  <div class="grid">
    <div class="cell"><div class="stage dark">{white}</div><span class="lbl">On dark backgrounds</span></div>
    <div class="cell"><div class="stage light">{stacked}</div><span class="lbl">Stacked, for square spaces</span></div>
    <div class="cell"><div class="stage brick">{icon_b}</div><span class="lbl">Brick icon, for social profiles</span></div>
  </div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap grid two" style="margin-top:0">
  <div class="cell"><h2>App icon and favicon</h2>
    <div class="sizes"><div>{i128}<span>128</span></div><div>{i64}<span>64</span></div><div>{i40}<span>40</span></div><div>{i24}<span>24</span></div><div>{i16}<span>16</span></div></div>
    <p>The symbol stays readable down to browser-tab size.</p></div>
  <div class="cell why"><div class="stage light">{symbol}</div><div><h2>What it means</h2><p>The upright stroke and bowl form the D of Doron. Inside, a brick-red core links to three nodes set into the bowl: one business wired to AI, cloud, automation and apps. The same red dot sits in the first O of the lettering.</p></div></div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap cell"><h2>Colours</h2>
  <div class="sw"><div style="background:#141210;color:#eeeae4">Warm black<small>#141210</small></div><div style="background:#c8371e;color:#fff">Brick<small>#c8371e</small></div><div style="background:#e7e4df;color:#141210;border:1px solid #cdc8c0">Stone<small>#e7e4df</small></div><div style="background:#ff7a52;color:#141210">Ember, on dark only<small>#ff7a52</small></div></div>
  <p>The lettering is custom drawn, not a font, so it looks the same everywhere. Leave clear space around the logo at least as wide as the D's upright stroke.</p>
</div></section>
</body></html>'''
d = dict(logo=svg('doron-logo.svg'), white=svg('doron-logo-white.svg'), stacked=svg('doron-logo-stacked.svg'),
         icon_b=svg('doron-icon-brick.svg'), i128=svg('doron-icon.svg', 128), i64=svg('doron-icon.svg', 64),
         i40=svg('doron-icon.svg', 40), i24=svg('doron-icon.svg', 24), i16=svg('doron-icon.svg', 16),
         symbol=svg('doron-symbol.svg'))
for k, v in d.items():
    T = T.replace('{' + k + '}', v)
open('logo-sheet.html', 'w', encoding='utf-8').write(T)
print('ok')
