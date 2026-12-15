"""Erzeugt das STAYNAMIC-Logo im GRENFORD-Stil als SVG (Schrift in Pfade umgewandelt).

Aufruf: python3 make.py   (braucht fontTools; Schrift Jost aus brand/fonts)
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
# Schrift wie im Website-Entwurf: Jost (Google Fonts, SIL Open Font License), liegt in brand/fonts
SERIF = TTFont(HERE / 'fonts' / 'jost-300.ttf')
SANS = TTFont(HERE / 'fonts' / 'jost-400.ttf')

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
    """Standortnadel mit Haus und Schornstein, in feinen Linien wie das GRENFORD-Monogramm.
    Nadel: Kreis um (100,90), r=72, Spitze bei (100,210). Umriss y 18..210, x 28..172."""
    return (f'<g fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="miter" stroke-miterlimit="10">'
            '<path d="M100 210 L42.4 133.2 A72 72 0 1 1 157.6 133.2 Z"/>'
            '<path d="M50 106 L100 56 L150 106"/>'
            '<path d="M124 80 V62 H136 V92"/>'
            '<path d="M66 90 V142 M134 90 V142"/>'
            '<path d="M90 142 V116 H110 V142"/>'
            '<path d="M60 142 H140"/>'
            '</g>')


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="STAYNAMIC by GRENFORD">'
            f'<title>STAYNAMIC by GRENFORD</title>{rect}{body}</svg>\n')


def stacked(col, bg=None):
    word, ww = text_path(SERIF, 'STAYNAMIC', 120, 0.42)
    sub, sw_ = text_path(SANS, 'BY GRENFORD', 30, 0.36)
    pad = 40
    W = ww + 2 * pad
    cx = W / 2
    s = 0.9                               # Nadel ~175 px hoch
    mk = f'<g transform="translate({cx - 100 * s:.1f},{pad - 15 * s:.1f}) scale({s})">{mark(col)}</g>'
    base = pad + 196 * s + 120            # Grundlinie STAYNAMIC
    rule_y = base + 30
    rule_w = ww * 0.82
    sub_base = rule_y + 50
    body = (mk +
            f'<path transform="translate({pad},{base:.1f})" fill="{col}" d="{word}"/>'
            f'<rect x="{cx - rule_w / 2:.1f}" y="{rule_y:.1f}" width="{rule_w:.1f}" height="2.2" fill="{col}"/>'
            f'<path transform="translate({cx - sw_ / 2:.1f},{sub_base:.1f})" fill="{col}" d="{sub}"/>')
    return svg(W, sub_base + pad, body, bg)


def horizontal(col, bg=None):
    word, ww = text_path(SERIF, 'STAYNAMIC', 120, 0.42)
    sub, sw_ = text_path(SANS, 'BY GRENFORD', 30, 0.36)
    pad = 40
    s = 0.9
    mh = 196 * s
    mk = f'<g transform="translate({pad - 25 * s:.1f},{pad - 15 * s:.1f}) scale({s})">{mark(col)}</g>'
    tx = pad + 150 * s + 50
    base = pad + 84 + (mh - 160) / 2      # Textblock mittig zur Nadel
    rule_y = base + 28
    sub_base = rule_y + 48
    W = tx + ww + pad
    H = max(sub_base, pad + mh) + pad
    body = (mk +
            f'<path transform="translate({tx:.1f},{base:.1f})" fill="{col}" d="{word}"/>'
            f'<rect x="{tx:.1f}" y="{rule_y:.1f}" width="{ww:.1f}" height="2.2" fill="{col}"/>'
            f'<path transform="translate({tx:.1f},{sub_base:.1f})" fill="{col}" d="{sub}"/>')
    return svg(W, H, body, bg)


def icon(col, bg=None):
    body = f'<g transform="translate(20,6)">{mark(col)}</g>'
    return svg(240, 240, body, bg)


def icon_app(fg, bg):
    """Quadratisches Profilbild / Favicon mit Fläche."""
    body = f'<g transform="translate(116,56) scale(1.4)">{mark(fg, 5)}</g>'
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
    (out / 'staynamic-favicon.svg').write_text(icon_app('#FAF6F2', '#222E41').replace('stroke-width="5"', 'stroke-width="10"'))
    # Für Inline-Einbau in die Website: Farbe folgt der Schriftfarbe (currentColor)
    (out / 'staynamic-stacked-current.svg').write_text(stacked('currentColor'))
    (out / 'staynamic-horizontal-current.svg').write_text(horizontal('currentColor'))
    print('ok', len(list(out.glob('*.svg'))))
