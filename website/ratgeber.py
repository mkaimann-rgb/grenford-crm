"""GRENFORD Ratgeber: Übersicht /ratgeber/ und Beiträge /ratgeber/<slug>/.

Status je Beitrag:
  'entwurf'     erscheint nur im Vorschau-Build (build.py --preview) mit Entwurfs-Hinweis und noindex.
  'freigegeben' wird veröffentlicht, auf der Übersicht verlinkt und in die Sitemap aufgenommen.
Links auf Beiträge, die in der jeweiligen Fassung nicht erscheinen, werden als normaler Text ausgegeben.

Beiträge sind Fließtext (ratgeber_artikel.py, deutsch und englisch an einer Stelle). Die Bausteine
list, checklist, table, flow, example und note bleiben für Sonderfälle wie die Marktseite erhalten.
"""
import html, re
from datetime import date
from paths import page, img, asset
from ratgeber_artikel import ARTICLES as PROSE, EN_TEXTS

E = html.escape
SHOW_DRAFTS = False  # build.py setzt True im Vorschau-Build

AREAS = {
    'property': {'label': 'Property', 'topic': 'Wohnimmobilien kaufen und verkaufen', 'question': 'Wie bereite ich Kauf oder Verkauf einer Wohnung vor?',
                 'text': 'Unterlagen, Rechte und Zustand einer Wohnung oder eines Hauses verstehen, bevor Sie verkaufen oder kaufen.'},
    'investment': {'label': 'Investment', 'topic': 'Transaktionen vorbereiten', 'question': 'Wie bereite ich eine Transaktion vor?',
                   'text': 'Vermarktungsweg, Käuferkreis und Unterlagen für Anlageimmobilien festlegen, bevor der erste Investor anfragt.'},
    'projects': {'label': 'Projects', 'topic': 'Sanierungen und Umbauten vorbereiten', 'question': 'Wie bereite ich einen Umbau vor?',
                 'text': 'Maßnahmen ordnen, Bauangebote vergleichbar machen und Kosten realistisch einschätzen, bevor Sie beauftragen.'},
}
AREAS['markt'] = {'label': 'Markt', 'topic': 'Marktanalyse', 'question': '', 'text': ''}
AREA_ORDER = ('investment', 'property', 'projects')
RESEARCH = '04.11.2026'  # Recherchestand der Marktzahlen
GD = 'Gutachterausschuss für Grundstückswerte in Berlin'
FEATURED = 'bauangebote-vergleichen'
PLANNED = [('property', 'Kaufangebote vergleichen: Preis, Bedingungen und Sicherheit der Finanzierung'),
           ('investment', 'Ankaufunterlagen: Was eine erste Ankaufprüfung braucht')]


ARTICLES = PROSE + [
 {
  'slug': 'markt', 'path': 'markt', 'areas': ['markt'], 'status': 'entwurf', 'published': '2026-11-04', 'updated': None,
  'title': 'Immobilienmarkt Deutschland und Berlin',
  'meta_title': 'Immobilienmarkt Deutschland und Berlin: Preise, Kauffälle, Umsatz | GRENFORD',
  'description': 'Bundesweiter Wohnimmobilienpreisindex und Berliner Kauffälle getrennt dargestellt, Geldumsatz als eigene Kennzahl, Teilmärkte eingeordnet. Mit datierter GRENFORD-Einschätzung für 6 bis 12 Monate.',
  'lead': 'Bundesweit steigen die Preise für Wohnimmobilien wieder leicht, in Berlin wurden 2025 deutlich mehr Immobilien verkauft als im Vorjahr. Was die amtlichen Zahlen zeigen, was sie nicht zeigen und was das für Verkauf und Kauf in den nächsten Monaten bedeutet.',
  'key': ['Bundesweit: Preise im 2. Quartal 2026 nur noch leicht über dem Vorjahr, Werte vorläufig.',
          'Berlin 2025: mehr Kauffälle und höherer Geldumsatz; 2026 ruhiger.',
          'Teilmärkte entwickeln sich unterschiedlich: Wohnungen, Mietwohnhäuser und Bauland getrennt betrachten.'],
  'next': ('Wert Ihrer Immobilie einordnen lassen', 'bewerten', '#bewertung', 'Marktzahlen sind Durchschnitte. Was sie für Ihre Immobilie bedeuten, ordnet GRENFORD persönlich ein, heute und nach einer Sanierung.'),
  'related': ['off-market-oder-oeffentlich', 'vor-dem-verkauf-sanieren', 'kaufpreisfaktor-mehrfamilienhaus'],
  'review': [f'Alle Kennzahlen stammen aus Suchergebnissen mit Recherchestand {RESEARCH}, die amtliche Veröffentlichungen zitieren. Vor Freigabe jede Zahl am Original (Destatis-Pressemitteilung, Immobilienmarktbericht Berlin) prüfen.',
             'Vor Freigabe prüfen, ob neuere Datenstände vorliegen (Destatis 3. Quartal 2026, Berlin Jahresbericht 2026).',
             'Teilmarktzahlen Berlin (Wohnungseigentum, bebaute und unbebaute Grundstücke) nur aus Zweitquellen; Abgrenzung im Bericht klären.',
             'GRENFORD-Einschätzung ist eine Meinung, keine Prognose; Formulierung freigeben.'],
  'blocks': [
   ('h2', 'deutschland', 'Deutschland: Preise für Wohnimmobilien'),
   ('p', 'Das Statistische Bundesamt misst mit dem Häuserpreisindex, wie sich die Preise für Wohnimmobilien entwickeln, auf Grundlage notariell beurkundeter Kaufverträge. Seit Juni 2026 ist das Basisjahr 2025. Die Werte ab dem 1. Quartal 2026 sind vorläufig und werden mit der nächsten Veröffentlichung oft noch korrigiert.'),
   ('bars', 'Häuserpreisindex Deutschland: Veränderung zum Vorjahresquartal', [
     ('4. Quartal 2025', 2.6, '+2,6 %', 'revidiert'), ('1. Quartal 2026', 1.2, '+1,2 %', 'revidiert, vorläufig'), ('2. Quartal 2026', 0.6, '+0,6 %', 'vorläufig')],
    'Statistisches Bundesamt (Destatis), Häuserpreisindex, Pressemitteilungen Nr. 101, 219 und 336/2026',
    'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_336_61262.html'),
   ('kpis', [
     {'label': 'Häuserpreisindex Deutschland', 'value': '100,6', 'unit': 'Index, 2025 = 100', 'period': '2. Quartal 2026', 'change': '+0,6 % zum Vorjahresquartal, +0,3 % zum Vorquartal',
      'source': 'Destatis, Pressemitteilung Nr. 336 vom 24.09.2026', 'url': 'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_336_61262.html', 'status': 'vorläufig'},
     {'label': 'Eigentumswohnungen in den 7 größten Metropolen', 'value': '−0,4 %', 'unit': 'Veränderung zum Vorjahresquartal', 'period': '2. Quartal 2026', 'change': 'Ein- und Zweifamilienhäuser dort: +0,7 %',
      'source': 'Destatis, Pressemitteilung Nr. 336 vom 24.09.2026', 'url': 'https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/09/PD26_336_61262.html', 'status': 'vorläufig'}]),
   ('h2', 'berlin', 'Berlin: Kauffälle und Geldumsatz'),
   ('p', 'Der Gutachterausschuss für Grundstückswerte in Berlin wertet alle notariell beurkundeten Kaufverträge aus. Die Anzahl der Kauffälle zeigt, wie viel gehandelt wird; der Geldumsatz zeigt, wie viel Geld dabei bewegt wird. Beides ist kein Preisindex: Werden mehr teure Objekte verkauft, steigt der Umsatz, auch wenn die Preise gleich bleiben.'),
   ('bars', 'Berlin 2025: Kauffälle nach Teilmarkt', [
     ('Wohnungs- und Teileigentum', 18303, '18.303', '+10 %'), ('Bebaute Grundstücke', 3754, '3.754', '+11 %'), ('Unbebaute Grundstücke', 855, '855', '+9 %')],
    f'{GD}, Immobilienmarktbericht Berlin 2025/2026; Teilmarktzahlen aus Zweitquellen',
    'https://www.berlin.de/gutachterausschuss/_assets/amarktinformationen/amarktanalyse/04-03-010-2500.pdf'),
   ('kpis', [
     {'label': 'Kauffälle Berlin, alle Teilmärkte', 'value': '22.912', 'unit': 'Kauffälle', 'period': 'Kalenderjahr 2025', 'change': 'rund +10 % zum Vorjahr',
      'source': f'{GD}, Immobilienmarktbericht 2025/2026', 'url': 'https://www.berlin.de/gutachterausschuss/_assets/amarktinformationen/amarktanalyse/04-03-010-2500.pdf', 'status': 'endgültig; vorläufiger Wert war 22.696'},
     {'label': 'Geldumsatz Berlin, alle Teilmärkte', 'value': 'rund 16,1', 'unit': 'Mrd. €', 'period': 'Kalenderjahr 2025', 'change': 'rund +8 % zum Vorjahr',
      'source': f'{GD}, Immobilienmarktbericht 2025/2026', 'url': 'https://www.berlin.de/gutachterausschuss/_assets/amarktinformationen/amarktanalyse/04-03-010-2500.pdf', 'status': 'endgültig; vorläufiger Wert war 15,86 Mrd. €'}]),
   ('h2', 'teilmaerkte', 'Teilmärkte in Berlin'),
   ('table', 'Einordnung nach Objektart', ['Teilmarkt', 'Kennzahl', 'Zeitraum', 'Quelle und Stand'], [
     ['Eigentumswohnungen', 'mittlerer Kaufpreis 5.511 €/m² Wohnfläche; Anzahl der Verkäufe 1. Halbjahr 2026: −3 % zum Vorjahreszeitraum', '2025; 1. Hj. 2026',
      'Gutachterausschuss Berlin, Marktbericht 2025/2026 und Halbjahresbericht 2026; Halbjahr vorläufig'],
     ['Mehrfamilienhäuser (Mietwohnhäuser)', 'Mietwohnhäuser mit Gewerbeanteil 2025: Verkäufe +16 %, Geldumsatz −11 %; reine Mietwohnhäuser 1. Hj. 2026: Verkäufe −12 %, Geldumsatz −4 %', '2025; 1. Hj. 2026',
      'Gutachterausschuss Berlin; 2025 aus vorläufiger Fassung, Halbjahr vorläufig'],
     ['Baugrundstücke (unbebaut)', '855 Kauffälle, Geldumsatz rund 1,5 Mrd. €', '2025',
      'Zweitquelle zum Marktbericht 2025/2026; widersprüchliche Angaben, Abgrenzung prüfen']],
    f'Recherchestand {RESEARCH}. Werte aus Suchergebnissen, die die amtlichen Berichte zitieren; vor Freigabe am Original prüfen. Der Umsatz eines Teilmarkts hängt stark davon ab, welche Objekte verkauft wurden.'),
   ('h2', 'einschaetzung', 'GRENFORD-Einschätzung für die nächsten 6 bis 12 Monate'),
   ('p', 'Stand 4. November 2026. Diese Einschätzung ist eine Meinung von Marco Kaimann auf Grundlage der Zahlen oben und der eigenen Mandate, keine Prognose. Sie wird überprüft, sobald neue amtliche Daten vorliegen.'),
   ('scenarios', [
     ('base', 'Basisszenario', 'Preise im Durchschnitt seitwärts bis leicht steigend, mit deutlichen Unterschieden nach Lage und Zustand. Gut gepflegte, energetisch ordentliche Objekte verkaufen sich weiter zügig; Objekte mit Sanierungsbedarf brauchen eine klare Kostenaussage, um nicht mit hohen Abschlägen gehandelt zu werden.'),
     ('up', 'Positive Treiber', 'Sinkende oder stabile Finanzierungszinsen; anhaltend knappes Angebot an Wohnungen in Berlin; Investoren, die nach einer Phase der Zurückhaltung wieder Mietwohnhäuser kaufen.'),
     ('down', 'Negative Treiber', 'Steigende Zinsen; schwächere Konjunktur und Unsicherheit bei Einkommen; Kosten und Vorgaben für energetische Sanierung, die Käufer bei älteren Gebäuden einpreisen.')]),
   ('h2', 'bedeutung', 'Was das für Ihren Verkauf bedeutet'),
   ('p', 'In einem ruhigeren Markt zählt der Weg zum Käufer mehr als der Zeitpunkt. Wann eine diskrete Ansprache sinnvoll ist, zeigt [[off-market-oder-oeffentlich|Off-Market oder öffentlich verkaufen?]]. Ob sich eine Maßnahme vorher rechnet, klärt [[vor-dem-verkauf-sanieren|Vor dem Verkauf sanieren?]].'),
  ],
 },
]
BY_SLUG = {a['slug']: a for a in ARTICLES}

# Englische Fassung der Fließtexte an i18n übergeben (Schlüssel: deutscher Text wie im Textknoten)
try:
    import i18n
    i18n.EN.update(EN_TEXTS)
    i18n._DONE.update(EN_TEXTS.values())
except ImportError:
    pass

def visible():
    return [a for a in ARTICLES if a['status'] == 'freigegeben' or SHOW_DRAFTS]


def published():
    return [a for a in ARTICLES if a['status'] == 'freigegeben']


def article_path(a):
    return a.get('path', 'ratgeber/' + a['slug'])


def article_url(slug):
    return page(article_path(BY_SLUG[slug]) if slug in BY_SLUG else 'ratgeber/' + slug)


def _is_visible(slug):
    a = BY_SLUG.get(slug)
    return bool(a) and (a['status'] == 'freigegeben' or SHOW_DRAFTS)


def inline(text):
    """[[slug|Text]] wird zum Link, wenn der Beitrag in dieser Fassung erscheint; sonst bleibt nur der Text."""
    return re.sub(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]',
                  lambda m: f'<a href="{article_url(m.group(1))}">{m.group(2)}</a>' if _is_visible(m.group(1)) else m.group(2), text)


def _date(iso):
    d = date.fromisoformat(iso)
    months = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember']
    return f'{d.day}. {months[d.month - 1]} {d.year}'


def _words(a):
    parts = [a['title'], a['lead']] + a['key']
    for b in a['blocks']:
        parts.append(re.sub(r'<[^>]+>', ' ', str(b[1:])))
    return len(re.sub(r'\s+', ' ', ' '.join(parts)).split())


def reading_time(a):
    return max(3, -(-_words(a) // 170))  # rund 170 Wörter je Minute für Fachtexte, aufgerundet


def _labels(a, dark=False):
    return ''.join(f'<span class="rg-label area-{k}{" on-dark" if dark else ""}">{AREAS[k]["label"]}</span>' for k in a['areas'])


# ---------------------------------------------------------------- Bausteine

def _table(caption, head, rows, note):
    th = ''.join(f'<th scope="col">{E(h)}</th>' for h in head)
    body = ''
    for r in rows:
        cells = f'<th scope="row">{r[0]}</th>' + ''.join(f'<td data-label="{E(head[i + 1], quote=True)}">{c}</td>' for i, c in enumerate(r[1:]))
        body += f'<tr>{cells}</tr>'
    fict = ' is-fictional' if 'Fiktiv' in caption else ''
    return (f'<figure class="rg-table-wrap{fict}"><table class="rg-table"><caption>{E(caption)}</caption><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
            + (f'<figcaption>{E(note)}</figcaption>' if note else '') + '</figure>')


def _flow(steps):
    items = ''.join(f'<li><span class="rg-flow-n">{i:02d}</span><div><h3>{E(t)}</h3><p>{E(x)}</p></div></li>' for i, (t, x) in enumerate(steps, 1))
    return f'<ol class="rg-flow">{items}</ol>'


def _checklist(title, items):
    lis = ''.join(f'<li><span aria-hidden="true"></span>{E(x)}</li>' for x in items)
    return f'<div class="rg-checklist"><h3>{E(title)}</h3><ul>{lis}</ul></div>'


def _plan(svg, legend, caption):
    leg = ''.join(f'<li><span class="pl-key{" is-check" if k == "!" else ""}">{E(k)}</span>{E(t)}</li>' for k, t in legend)
    return (f'<figure class="rg-plan-wrap"><span class="rg-stamp">Schematisches Beispiel</span>{svg}'
            f'<figcaption><ul class="rg-legend">{leg}</ul><small>{E(caption)}</small></figcaption></figure>')


def _example(title, body):
    return f'<aside class="rg-example"><span class="rg-stamp">Fiktives Beispiel</span><h3>{E(title)}</h3>{body}</aside>'


def _bars(title, rows, source, url):
    top = max(v for _, v, _, _ in rows)
    items = ''.join(f'<li><span class="rg-bar-l">{E(l)}</span><span class="rg-bar-t"><i style="width:{v / top * 100:.1f}%"></i></span>'
                    f'<strong>{E(d)}</strong><small>{E(n)}</small></li>' for l, v, d, n in rows)
    return (f'<figure class="rg-bars"><figcaption class="rg-bars-t">{E(title)}</figcaption><ul>{items}</ul>'
            f'<p class="rg-src">Quelle: <a href="{E(url, quote=True)}" target="_blank" rel="noopener">{E(source)} ↗</a> · Recherchestand {RESEARCH}, am Original prüfen</p></figure>')


def _kpis(items):
    cards = ''.join(
        f'<div class="rg-kpi"><p class="rg-kpi-l">{E(k["label"])}</p><p class="rg-kpi-v">{E(k["value"])} <span>{E(k["unit"])}</span></p>'
        f'<p class="rg-kpi-c">{E(k["change"])}</p><dl><div><dt>Zeitraum</dt><dd>{E(k["period"])}</dd></div><div><dt>Stand</dt><dd>{E(k["status"])}</dd></div>'
        f'<div><dt>Quelle</dt><dd><a href="{E(k["url"], quote=True)}" target="_blank" rel="noopener">{E(k["source"])} ↗</a></dd></div></dl></div>' for k in items)
    return f'<div class="rg-kpis">{cards}</div>'


def _scenarios(items):
    cards = ''.join(f'<div class="rg-scn is-{c}"><h3>{E(t)}</h3><p>{E(x)}</p></div>' for c, t, x in items)
    return f'<div class="rg-scns">{cards}</div>'


def render_blocks(blocks):
    out = ''
    for b in blocks:
        kind = b[0]
        if kind == 'h2':
            out += f'<h2 id="{b[1]}">{E(b[2])}</h2>'
        elif kind == 'p':
            out += f'<p>{inline(b[1])}</p>'
        elif kind == 'list':
            out += '<ul class="rg-list">' + ''.join(f'<li>{x}</li>' for x in b[1]) + '</ul>'
        elif kind == 'checklist':
            out += _checklist(b[1], b[2])
        elif kind == 'table':
            out += _table(*b[1:])
        elif kind == 'flow':
            out += _flow(b[1])
        elif kind == 'plan':
            out += _plan(*b[1:])
        elif kind == 'example':
            out += _example(b[1], b[2])
        elif kind == 'note':
            out += f'<aside class="rg-note"><span class="rg-stamp">Hinweis</span><p>{b[1]}</p></aside>'
        elif kind == 'bars':
            out += _bars(*b[1:])
        elif kind == 'kpis':
            out += _kpis(b[1])
        elif kind == 'scenarios':
            out += _scenarios(b[1])
    return out


# ---------------------------------------------------------------- Seiten

def _card(a, cls='rg-card'):
    return (f'<article class="{cls}"><div class="rg-card-top">{_labels(a)}<span class="rg-time">{reading_time(a)} Min. Lesezeit</span>'
            + ('<span class="rg-draft-tag">Entwurf</span>' if a['status'] != 'freigegeben' else '') + '</div>'
            f'<h3><a href="{article_url(a["slug"])}">{E(a["title"])}</a></h3><p>{E(a["description"])}</p>'
            f'<a class="text-link" href="{article_url(a["slug"])}" aria-hidden="true" tabindex="-1">Beitrag lesen ↗</a></article>')


def _featured_visual():
    """Vorschau auf die Vergleichsmatrix des hervorgehobenen Beitrags."""
    rows = [('Rückbau, Entsorgung', 'ok', 'no', 'ok'), ('Abdichtung', 'ok', 'ok', 'q'), ('Elektro', 'no', 'ok', 'ok'), ('Fliesen raumhoch', 'no', 'ok', 'ok')]
    sym = {'ok': '<i class="m-ok" aria-label="enthalten">✓</i>', 'no': '<i class="m-no" aria-label="nicht enthalten">–</i>', 'q': '<i class="m-q" aria-label="unklar">?</i>'}
    body = ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{sym[c]}</td>' for c in r[1:]) + '</tr>' for r in rows)
    return ('<div class="rg-matrix" aria-hidden="true"><table><thead><tr><th></th><th>A</th><th>B</th><th>C</th></tr></thead>'
            f'<tbody>{body}<tr class="m-sum"><th>Endsumme</th><td>38,4 T€</td><td>46,9 T€</td><td>52,3 T€</td></tr></tbody></table>'
            '<span class="rg-stamp">Fiktives Beispiel</span></div>')


def overview_body():
    arts = visible()
    # Jeder Beitrag erscheint nur einmal: im ersten seiner Bereiche, der hervorgehobene nur oben
    listed = [a for a in arts if a['slug'] != FEATURED]
    by_area = {k: [a for a in listed if a['areas'][0] == k] for k in AREA_ORDER}
    entries = '<nav class="rg-entries" id="themen" aria-label="Themenbereiche">' + ''.join(
        f'<a class="rg-entry area-{k}" href="#{k}"><span class="rg-label area-{k}">{AREAS[k]["label"]}</span>'
        f'<h2>{E(AREAS[k]["question"])}</h2><p>{E(AREAS[k]["text"])}</p>'
        f'<span class="rg-entry-more">{len(by_area[k])} {"Beitrag" if len(by_area[k]) == 1 else "Beiträge"} ↓</span></a>' for k in AREA_ORDER) + '</nav>'
    feat = ''
    f = BY_SLUG[FEATURED]
    if f in arts:
        feat = (f'<section class="rg-featured" aria-labelledby="rg-feat-t"><div class="rg-featured-text"><p class="rg-kicker">Hervorgehobener Beitrag</p>'
                f'<div class="rg-card-top">{_labels(f)}<span class="rg-time">{reading_time(f)} Min. Lesezeit</span>'
                + ('<span class="rg-draft-tag">Entwurf</span>' if f['status'] != 'freigegeben' else '') + '</div>'
                f'<h2 id="rg-feat-t"><a href="{article_url(f["slug"])}">{E(f["title"])}</a></h2><p>{E(f["lead"])}</p>'
                f'<a class="button" href="{article_url(f["slug"])}">Beitrag lesen <span aria-hidden="true">↗</span></a></div>'
                f'{_featured_visual()}</section>')
    sections = ''
    for k in AREA_ORDER:
        items = by_area[k]
        planned = [t for a, t in PLANNED if a == k] if SHOW_DRAFTS else []
        cards = ''.join(_card(a) for a in items) + ''.join(
            f'<article class="rg-card is-planned"><div class="rg-card-top"><span class="rg-label area-{k}">{AREAS[k]["label"]}</span><span class="rg-draft-tag">geplant</span></div>'
            f'<h3>{E(t)}</h3><p>Folgebeitrag, noch nicht geschrieben.</p></article>' for t in planned)
        if not cards:
            cards = '<p class="rg-empty-note">Beiträge zu diesem Thema erscheinen in Kürze.</p>'
        sections += (f'<section class="rg-area area-{k}" id="{k}"><div class="rg-area-head"><span class="rg-label area-{k}">{AREAS[k]["label"]}</span>'
                     f'<h2>{AREAS[k]["label"]} <span>— {E(AREAS[k]["topic"])}</span></h2></div>'
                     f'<div class="rg-grid">{cards}</div></section>')
    m = BY_SLUG['markt']
    if m in arts:
        sections += (f'<section class="rg-area rg-market" id="markt"><div class="rg-area-head"><span class="rg-label">Markt</span>'
                     f'<h2>Marktanalyse <span>— Deutschland und Berlin</span></h2><p>Preise, Kauffälle und Geldumsatz aus amtlichen Quellen, mit Stand und Quelle an jeder Zahl.</p></div>'
                     f'<div class="rg-grid">{_card(m)}</div></section>')
    note = ('<p class="rg-preview-note">Vorschau: Alle Beiträge sind Entwürfe und erscheinen erst nach Freigabe auf der Website.</p>'
            if SHOW_DRAFTS and any(a['status'] != 'freigegeben' for a in arts) else '')
    return entries + note + feat + sections


def article_body(a, author_img):
    h2s = [b for b in a['blocks'] if b[0] == 'h2']
    toc = ('<nav class="rg-toc" aria-label="Inhalt"><p>Inhalt</p><ol>' + ''.join(f'<li><a href="#{b[1]}">{E(b[2])}</a></li>' for b in h2s) + '</ol></nav>'
           if len(h2s) >= 4 else '')
    dates = f'<time datetime="{a["published"]}">{_date(a["published"])}</time>'
    if a.get('updated'):
        dates += f' · aktualisiert <time datetime="{a["updated"]}">{_date(a["updated"])}</time>'
    draft = ''
    if a['status'] != 'freigegeben':
        checks = ''.join(f'<li>{E(x)}</li>' for x in a.get('review', []))
        draft = (f'<div class="rg-draft"><strong>Entwurf, nicht veröffentlicht.</strong> Fachliche Aussagen vor Veröffentlichung prüfen'
                 + (f':<ul>{checks}</ul>' if checks else '.') + '</div>')
    head = (f'<header class="rg-article-head"><div class="rg-article-head-in">'
            f'<a class="rg-back" href="{page("ratgeber")}">← Ratgeber</a>'
            f'<div class="rg-card-top">{_labels(a, dark=True)}</div><h1>{E(a["title"])}</h1><p class="rg-lead">{E(a["lead"])}</p>'
            f'<div class="rg-byline">{author_img}<div><strong>Marco Kaimann</strong><span>Gründer von GRENFORD</span></div>'
            f'<div class="rg-meta">{dates} · {reading_time(a)} Min. Lesezeit</div></div></div></header>')
    key = '<aside class="rg-key"><h2>Das Wichtigste in Kürze</h2><ul>' + ''.join(f'<li>{E(x)}</li>' for x in a['key']) + '</ul></aside>'
    label, k, hash_, text = a['next']
    nxt = (f'<section class="rg-next area-{k if k in AREAS else "grenford"}"><p class="rg-kicker">Ihr nächster Schritt</p><h2>{E(label)}</h2><p>{E(text)}</p>'
           f'<a class="button" href="{page(k)}{hash_}">{E(label)} <span aria-hidden="true">↗</span></a></section>')
    rel = [BY_SLUG[s] for s in a.get('related', []) if _is_visible(s)]
    related = ('<section class="rg-related"><h2>Weiterlesen</h2><div class="rg-grid">' + ''.join(_card(r) for r in rel) + '</div></section>') if rel else ''
    stand = _date(a.get('updated') or a['published'])
    legal = (f'<p class="rg-legal">Stand: {stand}. Dieser Beitrag dient der allgemeinen Information und ersetzt keine Rechts-, Steuer- oder Finanzierungsberatung im Einzelfall. '
             'Gesetze, Verwaltungsvorschriften und Marktdaten können sich ändern; maßgeblich sind die verlinkten amtlichen Quellen.</p>')
    body = f'<div class="rg-article-body">{toc}<div class="rg-prose">{draft}{key}{render_blocks(a["blocks"])}{legal}{nxt}</div></div>'
    return f'<article class="rg-article area-{a["areas"][0]}">{head}{body}{related}</article>'
