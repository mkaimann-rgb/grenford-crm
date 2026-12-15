"""GRENFORD-Logo, Variante mit Schrift im STAYNAMIC-Stil (Jost Light, weit gesperrt).

Das GF-Monogramm ist unverändert aus dem Original-Logo (logo-boutique-dark.png) nachgezeichnet;
nur die Schrift von „GRENFORD“ und der Unterzeile ist auf Jost umgestellt.
Aufruf: python3 make.py   (braucht fontTools, potracer, Pillow, numpy)
"""
from pathlib import Path
import numpy as np
from PIL import Image
import potrace
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
ROOT = HERE.parent
FONTS = ROOT / 'staynamic-website' / 'brand' / 'fonts'
LIGHT = TTFont(FONTS / 'jost-300.ttf')
REG = TTFont(FONTS / 'jost-400.ttf')
SRC = ROOT / 'brochure-property' / 'images' / 'logo-boutique-dark.png'

COLORS = {'ink': ('#3A3D41', '#FAF6F2'), 'mokka': ('#7A6A52', '#FAF6F2'),
          'navy': ('#222E41', '#FAF6F2'), 'white': ('#FFFFFF', '#222E41')}
SUBS = {'boutique': 'BOUTIQUE REAL ESTATE ADVISORY', 'investment': 'INVESTMENT',
        'property': 'PROPERTY', 'projects': 'PROJECTS'}


def emblem():
    """Monogramm aus dem Original nachzeichnen. Ergebnis: Pfad in Pixeln des Originals (187 x 183), Ursprung oben links."""
    a = np.array(Image.open(SRC))[:, :, 3]
    crop = a[0:200, 350:555]
    ys, xs = np.where(crop > 40)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    crop = crop[y0:y1, x0:x1]
    k = 8
    big = Image.fromarray(crop).resize((crop.shape[1] * k, crop.shape[0] * k), Image.LANCZOS)
    bm = potrace.Bitmap(np.array(big) <= 127)
    plist = bm.trace(turdsize=20, alphamax=1.0, opticurve=True, opttolerance=0.2)
    d = []
    for curve in plist:
        sp = curve.start_point
        d.append(f'M{sp.x / k:.2f} {sp.y / k:.2f}')
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f'L{seg.c.x / k:.2f} {seg.c.y / k:.2f}L{seg.end_point.x / k:.2f} {seg.end_point.y / k:.2f}')
            else:
                d.append(f'C{seg.c1.x / k:.2f} {seg.c1.y / k:.2f} {seg.c2.x / k:.2f} {seg.c2.y / k:.2f} '
                         f'{seg.end_point.x / k:.2f} {seg.end_point.y / k:.2f}')
        d.append('Z')
    return ''.join(d), crop.shape[1], crop.shape[0]


EM, EW, EH = emblem()


def emblem_light(col, sw=4.6):
    """Monogramm mit gleicher Geometrie wie das Original, aber in feiner Linie (Strichstärke wie Jost Light).
    Koordinaten in Pixeln des Originals; translate(-9,-4) legt sie auf den Ursprung des nachgezeichneten Monogramms."""
    import math
    cx, cy, r = 102.5, 93.5, 89
    stem = 100.5
    a0 = math.acos((stem - sw / 2 - 3.2 - cx) / r)          # linkes Kreisende kurz vor dem Stamm
    a1 = math.acos((stem - cx) / r) + 2 * math.pi            # rechtes Ende trifft den Stamm
    p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0))
    p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
    return (f'<g transform="translate(-9,-4)" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="butt">'
            f'<path d="M{p0[0]:.2f} {p0[1]:.2f} A{r} {r} 0 1 1 {p1[0]:.2f} {p1[1]:.2f}"/>'
            '<path d="M146 56.5 H94 A36 36 0 0 0 94 128.5 H129"/>'
            '<path d="M89 94 H141"/>'
            f'<path d="M{stem} 94 V{cy + r + sw / 2:.2f}"/></g>')


def text_path(font, text, size, tracking):
    gs, cmap = font.getGlyphSet(), font.getBestCmap()
    scale = size / font['head'].unitsPerEm
    pen = SVGPathPen(gs)
    x = 0.0
    for i, ch in enumerate(text):
        g = gs[cmap[ord(ch)]]
        g.draw(TransformPen(pen, (scale, 0, 0, -scale, x, 0)))
        x += g.width * scale + (tracking * size if i < len(text) - 1 else 0)
    return pen.getCommands(), x


def svg(w, h, body, bg, label):
    rect = f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-label="{label}"><title>{label}</title>{rect}{body}</svg>\n')


def stacked(col, sub, bg=None, light=False):
    word, ww = text_path(LIGHT, 'GRENFORD', 120, 0.42)
    st, sw = text_path(REG, sub, 30, 0.36)
    pad = 40
    W = max(ww, sw) + 2 * pad
    cx = W / 2
    s = 175 / EH                                   # Monogramm 175 px hoch, wie die STAYNAMIC-Nadel
    tr = f'translate({cx - EW * s / 2:.1f},{pad}) scale({s:.4f})'
    mk = (f'<g transform="{tr}">{emblem_light(col)}</g>' if light
          else f'<path transform="{tr}" fill="{col}" d="{EM}"/>')
    base = pad + 175 + 36 + 86                     # Grundlinie GRENFORD (Versalhöhe Jost ≈ 0.7 em)
    rule_y = base + 30
    rule_w = ww * 0.82
    sub_base = rule_y + 50
    body = (mk + f'<path transform="translate({cx - ww / 2:.1f},{base})" fill="{col}" d="{word}"/>'
            f'<rect x="{cx - rule_w / 2:.1f}" y="{rule_y}" width="{rule_w:.1f}" height="2.2" fill="{col}"/>'
            f'<path transform="translate({cx - sw / 2:.1f},{sub_base})" fill="{col}" d="{st}"/>')
    return svg(W, sub_base + pad, body, bg, f'GRENFORD {sub.title()}' if sub != SUBS['boutique'] else 'GRENFORD')


def horizontal(col, sub, bg=None, light=False):
    word, ww = text_path(LIGHT, 'GRENFORD', 120, 0.42)
    st, sw = text_path(REG, sub, 30, 0.36)
    pad, mh = 40, 175
    s = mh / EH
    tr = f'translate({pad},{pad}) scale({s:.4f})'
    mk = (f'<g transform="{tr}">{emblem_light(col)}</g>' if light
          else f'<path transform="{tr}" fill="{col}" d="{EM}"/>')
    tx = pad + EW * s + 56
    base = pad + 98
    rule_y = base + 28
    sub_base = rule_y + 48
    W = tx + max(ww, sw) + pad
    H = max(sub_base, pad + mh) + pad
    body = (mk + f'<path transform="translate({tx:.1f},{base})" fill="{col}" d="{word}"/>'
            f'<rect x="{tx:.1f}" y="{rule_y}" width="{ww:.1f}" height="2.2" fill="{col}"/>'
            f'<path transform="translate({tx:.1f},{sub_base})" fill="{col}" d="{st}"/>')
    return svg(W, H, body, bg, 'GRENFORD')


out = HERE / 'svg'
for light, tag in ((False, ''), (True, '-fein')):
  for key, sub in SUBS.items():
    for cname, (fg, bg) in COLORS.items():
        (out / f'grenford{tag}-{key}-{cname}.svg').write_text(stacked(fg, sub, bg if cname == 'white' else None, light))
    (out / f'grenford{tag}-{key}-current.svg').write_text(stacked('currentColor', sub, None, light))
  for cname, (fg, bg) in COLORS.items():
    (out / f'grenford{tag}-horizontal-{cname}.svg').write_text(horizontal(fg, SUBS['boutique'], bg if cname == 'white' else None, light))
print('fertig', len(list(out.glob('*.svg'))), 'SVGs')
