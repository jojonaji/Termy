"""Builds the Nourico-style icon set (solid, rounded, chunky; real cut-outs, no colour tricks).

Run:  PYTHONPATH=<dir with shapely+svgelements> python3 build.py
Writes: <key>.svg per icon, icons.json (key -> <path> markup for a 24x24 viewBox, fill=currentColor),
        sheet.html (contact sheet).
Each icon is a list of ops applied in order: ('+', shape) adds, ('-', shape) cuts a hole.
"""
import json, math, os, io
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
from svgelements import Path as SPath

HERE = os.path.dirname(os.path.abspath(__file__))
RES = 12


def rr(x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    return box(x + r, y + r, x + w - r, y + h - r).buffer(r, resolution=RES)


def circ(cx, cy, r):
    return Point(cx, cy).buffer(r, resolution=RES * 2)


def line(pts, w):
    return LineString(pts).buffer(w / 2, resolution=RES, cap_style='round', join_style='round')


def poly(pts, r=0.0):
    g = Polygon(pts)
    return g.buffer(-r, resolution=RES).buffer(r, resolution=RES) if r else g


def dpath(d):
    p = SPath(d)
    pts = []
    for seg in p.segments():
        n = 1 if seg.__class__.__name__ == 'Line' else 24
        for i in range(n + 1):
            q = seg.point(i / n)
            if not pts or abs(pts[-1][0] - q.x) + abs(pts[-1][1] - q.y) > 1e-6:
                pts.append((q.x, q.y))
    return Polygon(pts).buffer(0)


def fat(g, e=0.7):
    return g.buffer(e, resolution=RES)


def arc(cx, cy, r, a0, a1, w, n=24):
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return line(pts, w)


def ellipse_ring(cx, cy, rx, ry, w):
    pts = [(cx + rx * math.cos(2 * math.pi * i / 48), cy + ry * math.sin(2 * math.pi * i / 48)) for i in range(48)]
    return LineString(pts + [pts[0]]).buffer(w / 2, resolution=RES)


def rot(g, a, c=(12, 12)):
    return affinity.rotate(g, a, origin=c)


ICONS = {}

ICONS['home'] = [('+', fat(dpath('M12 3.4 4 10.1c-.4.3-.2 1 .4 1H5.4V18.5A2.5 2.5 0 0 0 7.9 21h8.2a2.5 2.5 0 0 0 2.5-2.5V11.1h1c.6 0 .8-.7.4-1z'))),
                 ('-', rr(10, 14, 4, 10, 1.6))]
ICONS['check'] = [('+', fat(rr(3.8, 3.8, 16.4, 16.4, 5))), ('-', line([(8.6, 12.4), (11.1, 14.9), (15.5, 9.7)], 2.4))]
ICONS['grade'] = [('+', fat(rr(4, 3.5, 16, 17, 4.5))), ('-', line([(8, 9), (16, 9)], 2)), ('-', line([(8, 13), (16, 13)], 2)), ('-', line([(8, 17), (12.5, 17)], 2))]
ICONS['file'] = [('+', fat(dpath('M7.2 3.4h6.1l5.7 5.7V17.6a3.2 3.2 0 0 1-3.2 3.2H7.2A3.2 3.2 0 0 1 4 17.6V6.6a3.2 3.2 0 0 1 3.2-3.2z'))),
                 ('-', line([(8, 12.4), (16, 12.4)], 2)), ('-', line([(8, 16.2), (13.4, 16.2)], 2))]
ICONS['users'] = [('+', fat(circ(9, 8, 3.6) )),
                  ('+', fat(dpath('M2.8 19.6c0-3.4 2.7-5.4 6.2-5.4s6.2 2 6.2 5.4c0 .6-.5 1-1 1H3.8c-.5 0-1-.4-1-1z'))),
                  ('-', circ(17.4, 9, 3.4)),
                  ('+', circ(17.4, 9, 2.4)),
                  ('+', fat(dpath('M16.8 14.4c2.6 0 4.6 1.6 4.6 4.3 0 .5-.4.9-.9.9h-3.2c.1-.4.1-.8.1-1.2 0-1.5-.5-2.9-1.3-3.9.2-.1.4-.1.7-.1z')))]
ICONS['bell'] = [('+', fat(dpath('M12 3a6 6 0 0 0-6 6v3.2c0 .9-.3 1.6-.9 2.2l-.8.9c-.6.7-.1 1.8.8 1.8h13.8c.9 0 1.4-1.1.8-1.8l-.8-.9c-.6-.6-.9-1.3-.9-2.2V9a6 6 0 0 0-6-6z'))),
                 ('+', fat(dpath('M9.4 20h5.2a2.6 2.6 0 0 1-5.2 0z')))]
ICONS['chart'] = [('+', rr(3.6, 12, 4.6, 8.8, 2)), ('+', rr(9.7, 3.4, 4.6, 17.4, 2)), ('+', rr(15.8, 8.2, 4.6, 12.6, 2))]
ICONS['card'] = [('+', fat(rr(2.6, 4.8, 18.8, 14.4, 4.6))), ('-', circ(8.2, 10.6, 2)),
                 ('-', dpath('M5.4 16.8c.4-1.2 1.4-1.8 2.8-1.8s2.4.6 2.8 1.8z')),
                 ('-', line([(13, 9.6), (17.6, 9.6)], 1.9)), ('-', line([(13, 13.4), (16, 13.4)], 1.9))]
ICONS['help'] = [('+', circ(12, 12, 9.8)), ('-', line([(9.4, 9.6), (9.6, 8.8), (10.6, 7.9), (12, 7.6), (13.4, 7.9), (14.4, 8.9), (14.6, 10.4), (14, 11.6), (12.8, 12.6), (12, 14.2)], 2.2)), ('-', circ(12, 17.2, 1.3))]
_gear = unary_union([circ(12, 12, 6.6)] + [rot(line([(12, 3.8), (12, 20.2)], 3.2), a) for a in (0, 45, 90, 135)])
ICONS['gear'] = [('+', _gear), ('-', circ(12, 12, 2.8))]
ICONS['more'] = [('+', circ(5.4, 12, 3.2)), ('+', circ(12, 12, 3.2)), ('+', circ(18.6, 12, 3.2))]
ICONS['cal'] = [('+', rr(3.4, 6.6, 17.2, 14.4, 4.8)), ('+', rr(7, 2.4, 2.8, 4.6, 1.4)), ('+', rr(14.2, 2.4, 2.8, 4.6, 1.4)),
                ('-', line([(2, 11.2), (22, 11.2)], 1.7)),
                ('-', circ(8.4, 14.8, 1.15)), ('-', circ(12, 14.8, 1.15)), ('-', circ(15.6, 14.8, 1.15)),
                ('-', circ(8.4, 18, 1.15)), ('-', circ(12, 18, 1.15))]
ICONS['class'] = [('+', rr(3, 10.4, 18, 10.8, 2.6)), ('+', poly([(12, 2.6), (21.4, 11.2), (2.6, 11.2)], 1.2)),
                  ('-', rr(10, 15, 4, 10, 1.6)), ('-', rr(5.4, 13.4, 2.6, 2.6, .8)), ('-', rr(16, 13.4, 2.6, 2.6, .8)), ('-', circ(12, 8, 1.5))]
ICONS['clock'] = [('+', circ(12, 12, 9.8)), ('-', line([(12, 7), (12, 12), (15.6, 14.2)], 2.2))]
ICONS['alert'] = [('+', poly([(12, 2.8), (22, 20.4), (2, 20.4)], 2.4)), ('-', line([(12, 9.6), (12, 13.4)], 2.3)), ('-', circ(12, 17, 1.3))]
ICONS['import'] = [('+', rr(3.4, 17.6, 17.2, 3.4, 1.7)), ('+', line([(12, 3.6), (12, 12.2)], 3)), ('+', poly([(6.4, 10.4), (17.6, 10.4), (12, 16.4)], 1.1))]
ICONS['sheet'] = [('+', rr(3.4, 3.4, 17.2, 17.2, 4.4)), ('-', line([(2, 9.6), (22, 9.6)], 1.6)), ('-', line([(2, 14.9), (22, 14.9)], 1.6)), ('-', line([(9.6, 9.6), (9.6, 22)], 1.6))]
ICONS['user'] = [('+', circ(12, 8, 4.3)), ('+', dpath('M4.4 20.4c0-3.6 3.2-5.9 7.6-5.9s7.6 2.3 7.6 5.9c0 .7-.5 1.2-1.2 1.2H5.6c-.7 0-1.2-.5-1.2-1.2z'))]
ICONS['uplus'] = [('+', circ(9, 8, 3.8)), ('+', dpath('M2.2 20.4c0-3.4 2.9-5.6 6.8-5.6s6.8 2.2 6.8 5.6c0 .7-.5 1.2-1.2 1.2H3.4c-.7 0-1.2-.5-1.2-1.2z')),
                  ('-', circ(18, 16.4, 4.8)), ('+', line([(18, 13.4), (18, 19.4)], 2.2)), ('+', line([(15, 16.4), (21, 16.4)], 2.2))]
ICONS['msg'] = [('+', rr(3, 3.4, 18, 14, 4.8)), ('+', poly([(4.6, 14), (4.6, 21.2), (11.6, 16.8)], 1)),
                ('-', line([(8, 8.4), (16, 8.4)], 1.9)), ('-', line([(8, 12.2), (13, 12.2)], 1.9))]
_pen = unary_union([rr(9.4, 2.4, 5.2, 13.4, 1.6), poly([(9.4, 14.6), (14.6, 14.6), (12, 21.8)], .9)])
_pen = affinity.rotate(_pen.difference(line([(8, 6.4), (16, 6.4)], 1.2)), 40, origin=(12, 12))
ICONS['pen'] = [('+', _pen)]
ICONS['print'] = [('+', rr(2.6, 8.6, 18.8, 10, 3.4)), ('+', rr(6.4, 2.6, 11.2, 7.6, 1.8)), ('-', rr(6.6, 13.2, 10.8, 9, 1.3)), ('+', rr(8.2, 14.8, 7.6, 5.6, .8))]
ICONS['phone'] = [('+', rr(6.4, 2.2, 11.2, 19.6, 3.4)), ('-', line([(10.2, 18.4), (13.8, 18.4)], 1.8))]
ICONS['swap'] = [('+', line([(4.2, 8), (17, 8)], 2.8)), ('+', poly([(15, 3.4), (21.2, 8), (15, 12.6)], 1)),
                 ('+', line([(7, 16), (19.8, 16)], 2.8)), ('+', poly([(9, 11.4), (2.8, 16), (9, 20.6)], 1))]
ICONS['wifi'] = [('+', arc(12, 19.2, 13, -138, -42, 2.6)), ('+', arc(12, 19.2, 8.8, -138, -42, 2.6)), ('+', arc(12, 19.2, 4.6, -138, -42, 2.6)), ('+', circ(12, 19.2, 1.7))]
ICONS['globe'] = [('+', circ(12, 12, 9.8)), ('-', line([(1, 12), (23, 12)], 1.6)), ('-', ellipse_ring(12, 12, 4.4, 10, 1.6))]
_arrow = unary_union([line([(14.2, 12), (20.6, 12)], 2.8), poly([(15.4, 6.6), (22, 12), (15.4, 17.4)], 1.1)])
ICONS['out'] = [('+', rr(2.4, 3, 9.2, 18, 3.2)), ('+', _arrow)]


def build(ops):
    g = Polygon()
    for op, s in ops:
        g = g.union(s) if op == '+' else g.difference(s)
    return g


def fmt(v):
    s = ('%.2f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def to_d(g):
    g = g.simplify(0.015, preserve_topology=True)
    polys = list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]
    out = []
    for p in polys:
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)[:-1]
            out.append('M' + 'L'.join(fmt(x) + ' ' + fmt(y) for x, y in c) + 'Z')
    return ''.join(out)


def main():
    data = {}
    for k, ops in ICONS.items():
        g = build(ops)
        data[k] = '<path fill-rule="evenodd" d="%s"/>' % to_d(g)
        open(os.path.join(HERE, k + '.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">%s</svg>\n' % data[k])
    json.dump(data, open(os.path.join(HERE, 'icons.json'), 'w'), separators=(',', ':'))
    cells = ''.join('<div class="c"><svg width="48" height="48" viewBox="0 0 24 24" fill="currentColor">%s</svg><span class="chip"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor">%s</svg></span><span class="chip b"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor">%s</svg></span><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">%s</svg><b>%s</b></div>' % (v, v, v, v, k) for k, v in data.items())
    open(os.path.join(HERE, 'sheet.html'), 'w').write('<!doctype html><meta charset=utf-8><style>body{margin:0;padding:24px;background:#f3f6fd;font:12px system-ui;color:#0d1330}.g{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}.c{background:#fff;border-radius:14px;padding:12px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}.chip{width:34px;height:34px;border-radius:10px;background:#e9edff;color:#2746fb;display:flex;align-items:center;justify-content:center}.chip.b{background:#2746fb;color:#fff}b{width:100%%;font-size:11px;color:#5b6670;text-transform:uppercase}</style><div class=g>%s</div>' % cells)
    print(len(data), 'icons', sum(len(v) for v in data.values()), 'bytes')


if __name__ == '__main__':
    main()
