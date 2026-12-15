"""Erzeugt das STAYNAMIC-Logo im GRENFORD-Stil als SVG (Schrift in Pfade umgewandelt).

Aufruf: python3 make.py   (braucht fontTools; Schriften aus brochure-property/fonts)
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
FONTS = HERE.parent.parent / 'brochure-property' / 'fonts'
SERIF = TTFont(FONTS / 'texgyrepagella-regular.otf')
SANS = TTFont(FONTS / 'dm-sans-400.ttf')

COLORS = {
    'navy': ('#222E41', '#FAF6F2'),   # GRENFORD Property-Navy
    'ink': ('#3A3D41', '#FAF6F2'),    # GRENFORD Schwarz-Grau
    'mokka': ('#7A6A52', '#FAF6F2'),  # GRENFORD Dachmarke
    'white': ('#FFFFFF', '#222E41'),  # auf dunklem Grund
}


def text_path(font, text, size, tracking):
    """Pfad für eine Textzeile ab x=0, Grundlinie y=0. tracking in em."""
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font['head'].unitsPerEm
    pen = SVGPathPen(gs)
    x = 0.0
    for i, ch in enumerate(text):
        name = cmap[ord(ch)]
        g = gs[name]
        g.draw(TransformPen(pen, (scale, 0, 0, -scale, x, 0)))
        x += g.width * scale
        if i < len(text) - 1:
            x += tracking * size
    return pen.getCommands(), x


def mark(col, sw=5):
    """Kreis mit Haus und Schornstein; der Stiel unter dem Haus berührt den Kreis
    wie der F-Stiel im GRENFORD-Monogramm und deutet die Standortnadel an.
    Koordinaten: Kreis Mittelpunkt (100,100), r=80."""
    return (f'<g fill="none" stroke="{col}" stroke-width="{sw}">'
            '<circle cx="100" cy="100" r="80"/>'
            '<path d="M50 114 L100 64 L150 114"/>'
            '<path d="M127 91 V68 H139 V103"/>'
            '<path d="M66 98 V150 M134 98 V150"/>'
            '<path d="M88 150 V122 H112 V150"/>'
            '<path d="M60 150 H140"/>'
            '<path d="M100 150 V180"/>'
            '</g>')


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="STAYNAMIC by GRENFORD">'
            f'<title>STAYNAMIC by GRENFORD</title>{rect}{body}</svg>\n')


def stacked(col, bg=None):
    word, ww = text_path(SERIF, 'STAYNAMIC', 120, 0.12)
    sub, sw_ = text_path(SANS, 'BY GRENFORD', 30, 0.32)
    pad = 40
    W = ww + 2 * pad
    cx = W / 2
    # Mark 200x200 skaliert auf 1.0 (Kreis 160 px, wie das GRENFORD-Monogramm im Verhältnis)
    s = 1.0
    mk = f'<g transform="translate({cx - 100 * s:.1f},{pad}) scale({s})">{mark(col)}</g>'
    base = pad + 180 * s + 125          # Grundlinie STAYNAMIC
    rule_y = base + 30
    rule_w = ww * 0.82
    sub_base = rule_y + 50
    body = (mk +
            f'<path transform="translate({pad},{base:.1f})" fill="{col}" d="{word}"/>'
            f'<rect x="{cx - rule_w / 2:.1f}" y="{rule_y:.1f}" width="{rule_w:.1f}" height="2.2" fill="{col}"/>'
            f'<path transform="translate({cx - sw_ / 2:.1f},{sub_base:.1f})" fill="{col}" d="{sub}"/>')
    return svg(W, sub_base + pad, body, bg)


def horizontal(col, bg=None):
    word, ww = text_path(SERIF, 'STAYNAMIC', 120, 0.12)
    sub, sw_ = text_path(SANS, 'BY GRENFORD', 30, 0.32)
    pad = 40
    s = 0.95                              # Mark ~190 px hoch
    mk = f'<g transform="translate({pad - 20 * s:.1f},{pad - 20 * s:.1f}) scale({s})">{mark(col)}</g>'
    tx = pad + 160 * s + 56
    base = pad + 100                      # Grundlinie STAYNAMIC
    rule_y = base + 28
    sub_base = rule_y + 48
    W = tx + ww + pad
    H = max(sub_base, pad + 160 * s) + pad
    body = (mk +
            f'<path transform="translate({tx:.1f},{base:.1f})" fill="{col}" d="{word}"/>'
            f'<rect x="{tx:.1f}" y="{rule_y:.1f}" width="{ww:.1f}" height="2.2" fill="{col}"/>'
            f'<path transform="translate({tx:.1f},{sub_base:.1f})" fill="{col}" d="{sub}"/>')
    return svg(W, H, body, bg)


def icon(col, bg=None):
    body = f'<g transform="translate(20,20)">{mark(col)}</g>'
    return svg(240, 240, body, bg)


def icon_app(fg, bg):
    """Quadratisches Profilbild / Favicon mit Fläche."""
    body = f'<g transform="translate(56,56) scale(2)">{mark(fg, 4.2)}</g>'
    return svg(512, 512, body, bg)


if __name__ == '__main__':
    out = HERE / 'svg'
    out.mkdir(exist_ok=True)
    for name, (fg, _) in COLORS.items():
        (out / f'staynamic-stacked-{name}.svg').write_text(stacked(fg))
        (out / f'staynamic-horizontal-{name}.svg').write_text(horizontal(fg))
        (out / f'staynamic-icon-{name}.svg').write_text(icon(fg))
    (out / 'staynamic-profile-navy.svg').write_text(icon_app('#FAF6F2', '#222E41'))
    (out / 'staynamic-profile-paper.svg').write_text(icon_app('#222E41', '#FAF6F2'))
    # Favicon: dickere Linien, ohne Schornsteinfuge, ab 16 px lesbar
    (out / 'staynamic-favicon.svg').write_text(icon_app('#FAF6F2', '#222E41').replace('stroke-width="4.2"', 'stroke-width="9"'))
    print('ok', len(list(out.glob('*.svg'))))
