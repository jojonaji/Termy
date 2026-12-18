"""Swap the old outline icons for the Nourico-style solid set inside built HTML (canvas boards, mobile site).
Idempotent: only svgs that still match an old outline icon are rewritten.
Usage: python3 -I apply.py [--write] file...   (needs app/base.py importable for the old outline paths)
"""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'app'))
import base
N = json.load(open(os.path.join(HERE, 'icons.json')))
REV = {}
for k, v in base.I.items():
    if k in N:
        REV.setdefault(v, k)
PAT = re.compile(r'<svg\b([^>]*?)>(.*?)</svg>', re.S)
DROP = re.compile(r'\s(?:fill|stroke|stroke-width|stroke-linecap|stroke-linejoin)="[^"]*"')


def swap(text):
    n = [0]
    def rep(m):
        attrs, inner = m.group(1), m.group(2)
        if 'viewBox="0 0 24 24"' not in attrs or 'fill="none"' not in attrs:
            return m.group(0)
        k = REV.get(inner)
        if not k:
            return m.group(0)
        n[0] += 1
        a = DROP.sub('', ' ' + attrs).rstrip()
        if ' class="' in a:
            a = a.replace(' class="', ' class="nico ', 1)
        else:
            a += ' class="nico"'
        return '<svg%s fill="currentColor">%s</svg>' % (a, N[k])
    return PAT.sub(rep, text), n[0]


if __name__ == '__main__':
    write = '--write' in sys.argv
    for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
        t = open(f).read()
        t2, n = swap(t)
        if n and write:
            open(f, 'w').write(t2)
        print(f, n)
