"""Make a font a little lighter: move every outline inwards by D units per 1000.
usage: thin.py in.woff2 out.woff2 D "New name" """
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
src, out, D, name = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
f = TTFont(src); gs = f.getGlyphSet(); D *= f['head'].unitsPerEm / 1000
assert 'glyf' in f
def rings(g):
    pen = DecomposingRecordingPen(gs); gs[g].draw(pen); r = []; cur = []
    for op, a in pen.value:
        if op == 'moveTo': cur = [a[0]]
        elif op == 'lineTo': cur.append(a[0])
        elif op == 'qCurveTo':
            off = list(a[:-1]); p0 = cur[-1]
            for i, c in enumerate(off):
                e = a[-1] if i == len(off) - 1 else ((c[0] + off[i+1][0]) / 2, (c[1] + off[i+1][1]) / 2)
                for k in range(1, 9):
                    t = k / 8; cur.append(tuple((1-t)**2 * p0[j] + 2*t*(1-t) * c[j] + t*t * e[j] for j in (0, 1)))
                p0 = e
            if not off: cur.append(a[-1])
        elif op in ('closePath', 'endPath') and len(cur) > 2: r.append(cur)
    return r
area = lambda r: sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(r, r[1:] + r[:1])) / 2
new = {}
for g in f.getGlyphOrder():
    shape = None
    R = sorted(rings(g), key=lambda r: -abs(area(r)))
    for r in R:                                # TrueType: outer rings run clockwise, holes the other way
        p = Polygon(r).buffer(0)
        shape = p if shape is None else (shape.union(p) if area(r) < 0 else shape.difference(p))
    pen = TTGlyphPen(None)
    if shape is not None:
        thin = shape.buffer(-D, quad_segs=6).simplify(.35)
        if thin.area < shape.area * .35: thin = shape   # too fine to take anything off
        for p in getattr(thin, 'geoms', [thin]):
            p = orient(p, -1)
            for ring in [p.exterior, *p.interiors]:
                c = [(round(x), round(y)) for x, y in ring.coords[:-1]]
                if len(c) < 3: continue
                pen.moveTo(c[0]); [pen.lineTo(q) for q in c[1:]]; pen.closePath()
    new[g] = pen.glyph()
for g, gl in new.items():
    f['glyf'][g] = gl; gl.recalcBounds(f['glyf'])
    adv, _ = f['hmtx'][g]; f['hmtx'][g] = (adv, getattr(gl, 'xMin', 0) if gl.numberOfContours else 0)
for t in ('fpgm', 'prep', 'cvt ', 'hdmx', 'VDMX', 'LTSH'):
    if t in f: del f[t]
for n in f['name'].names:                      # a changed OFL font must not keep its old name
    if n.nameID in (1, 3, 4, 16): n.string = name
    if n.nameID == 6: n.string = name.replace(' ', '')
f.flavor = 'woff2'; f.save(out)
