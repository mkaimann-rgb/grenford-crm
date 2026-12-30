"""URLs, Bilder und responsive Varianten für den Build.

Alle Pfade im HTML sind relativ zur jeweiligen Seite. Dadurch läuft dist/ auf jedem
Webserver, in einem Unterordner und als lokale Vorschau.
"""
from pathlib import Path
import html, json

ROOT = Path(__file__).parent
ASSETS = ROOT / 'static' / 'assets'
SITE = json.loads((ROOT / 'site.json').read_text(encoding='utf-8'))
WIDTHS = (800, 1280, 1600)  # zusätzliche Breiten für srcset; das Original bleibt die größte Stufe

_prefix = ''
pretty = True          # False = Links mit index.html (für Vorschau ohne Verzeichnis-Index)
missing = set()        # Bilder, die in static/assets fehlen
used = set()           # Bilder, die tatsächlich eingebunden werden
skipped_heroes = set() # Hero-Originale, die in static/assets fehlen
alias = {}             # Seiten, die auf eine andere zeigen (Version 2: property → investment)
lang = 'de'            # 'en' beim Bau der englischen Fassung unter en/
EN_KEYS = {'home', 'investment', 'property', 'projects', 'bewerten', 'ueber-grenford', 'ratgeber', 'markt', 'imprint', 'privacy', 'photo-credits'}  # Seiten (und Unterseiten) mit englischer Fassung


def set_page(depth):
    global _prefix
    _prefix = '../' * depth


def set_root_absolute():
    """Für die 404-Seite: Links und Dateien ab der Wurzel der Domain („/…“)."""
    global _prefix
    _prefix = '/'


def page(key):
    """Link auf eine Seite: 'home', 'investment', 'property', 'projects'."""
    key = alias.get(key, key)  # Version 2: Property liegt auf der gemeinsamen Seite mit Investment
    target = '' if key == 'home' else key + '/'
    if lang == 'en' and key.split('/')[0] in EN_KEYS:
        target = 'en/' + target
    url = _prefix + target
    if not pretty:
        url += 'index.html'
    return url or './'


def at(path):
    """Link auf einen Pfad ab der Wurzel der Ausgabe ('' = Startseite, 'en/investment/')."""
    url = _prefix + path
    if not pretty and (not path or path.endswith('/')):
        url += 'index.html'
    return url or './'


def root(name):
    """Datei im Wurzelordner der Ausgabe (site.css, app.js, ux.js)."""
    return _prefix + name


def asset(name):
    if not (ASSETS / name).is_file():
        missing.add(name)
        return _prefix + 'assets/placeholder.svg'
    used.add(name)
    return _prefix + 'assets/' + name


def absolute(path=''):
    return SITE['siteUrl'].rstrip('/') + '/' + path.lstrip('/')


def _size(name):
    try:
        from PIL import Image
        with Image.open(ASSETS / name) as im:
            return im.size
    except Exception:
        return None


def img(name, alt='', sizes='100vw', attrs=''):
    """<img> mit srcset, width/height und Ersatzbild für fehlende Dateien."""
    src = asset(name)
    alt = html.escape(alt, quote=True)
    if name in missing:
        return f'<img src="{src}" alt="{alt}" data-missing="{html.escape(name)}" {attrs}>'
    size = _size(name)
    wh = f' width="{size[0]}" height="{size[1]}"' if size else ''
    srcset = ''
    if size:
        steps = [w for w in WIDTHS if w < size[0] * 0.9]
        if steps:
            parts = [f'{_prefix}assets/w{w}/{name} {w}w' for w in steps] + [f'{src} {size[0]}w']
            srcset = f' srcset="{", ".join(parts)}" sizes="{sizes}"'
    return f'<img src="{src}"{srcset} alt="{alt}"{wh} {attrs}>'.replace('  ', ' ').replace(' >', '>')
