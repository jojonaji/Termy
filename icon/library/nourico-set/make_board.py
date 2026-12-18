"""Rewrites canvas/project/NouricoIcons.dc.html from icons.json (current outline icon vs the solid set)."""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'app'))
import base
N = json.load(open(os.path.join(HERE, 'icons.json')))
LABEL = {'check': 'register', 'grade': 'grades', 'users': 'pupils', 'cal': 'timetable', 'file': 'exams', 'chart': 'stats', 'card': 'report cards', 'gear': 'settings', 'class': 'classes', 'import': 'import', 'sheet': 'sheet', 'uplus': 'add person', 'msg': 'message', 'pen': 'edit', 'out': 'sign out'}
def solid(v, s): return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>' % (s, s, v)
def old(k, s):
    inner = base.I.get(k, base.I.get('user') if k == 'uplus' else None)
    if k == 'more': inner = '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>'
    if not inner: return ''
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (s, s, inner)
cells = ''
for k, v in N.items():
    cells += '<div class="c"><div class="r"><span class="now">%s</span><span class="new">%s</span></div><div class="r2"><span class="chip">%s</span><span class="chip b">%s</span><span class="s">%s</span></div><b>%s</b></div>' % (old(k, 44), solid(v, 44), solid(v, 24), solid(v, 24), solid(v, 24), LABEL.get(k, k))
inner = '<h1>Nourico-style icon set (draft)</h1><p>Grey = icon now. Black = proposed solid, rounded, chunky version, with real cut-outs so it works on any colour. Below each: on a light chip, on the active blue chip, and at 24px. Arrows, chevrons, plus, tick and close stay as simple strokes.</p><div class="g">%s</div>' % cells
f = os.path.join(ROOT, 'canvas/project/NouricoIcons.dc.html')
t = open(f).read()
a = t.index('<div class="nico"'); a2 = t.index('>', a) + 1; b = t.index('</div>\n</x-dc>')
t = t[:a2] + inner + t[b:]
t = t.replace('grid-template-columns:repeat(4,1fr)', 'grid-template-columns:repeat(5,1fr)')
t = t.replace('"height":900', '"height":1180')
open(f, 'w').write(t)
print(len(t))
