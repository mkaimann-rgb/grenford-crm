"""STAYNAMIC Website, Entwurf 3 (Boutique-Hotel-Stil). Aufruf: python3 build.py"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Homemade+Apple&family=Jost:wght@200;300;400;500&display=swap">'
SEARCH = ('Website-Entwurf für STAYNAMIC by Grenford im Stil eines Boutique-Hotels: Vollbildfotos des Beach House Usedom, gesperrter Schriftzug, '
          'gedeckte Dünenfarben, handschriftliche Notiz des Gastgebers. Unterseiten für Geschichte, Pakete, Extras sowie Fragen und Kontakt, '
          'mit Presence-Paket und Eigentümer-Paket für Ferienhausvermieter.')
BRAND = HERE.parent / 'brand' / 'svg'


def logo_svg(kind, cls):
    """STAYNAMIC-Logo aus brand/svg inline, Farbe = currentColor, Größe per CSS."""
    t = (BRAND / f'staynamic-{kind}-current.svg').read_text().strip()
    t = re.sub(r' width="\d+" height="\d+"', '', t, count=1)
    return t.replace('<svg ', f'<svg class="{cls}" ', 1)


LOGO_H = logo_svg('horizontal', 'lg')
LOGO_S = logo_svg('stacked', 'lg')
BOOK = 'https://fischerdorfzirchow.de/'
MENU = [('STAYNAMIC', [('index.html', 'Start'), ('geschichte.html', 'Geschichte'), ('geschichte.html#beach-house', 'Beach House Usedom'), ('index.html#referenz', 'Referenz Auszeitfischer'), (BOOK, 'STAYNAMIC Booking')]),
        ('Pakete', [('pakete.html#einblick', 'So sieht es aus'), ('pakete.html#presence', 'Presence-Paket'), ('pakete.html#eigentuemer', 'Eigentümer-Paket'), ('pakete.html#agent', 'KI-Agent Verwaltung'), ('pakete.html#presence', 'Kostenlose Werbung auf Meta')]),
        ('Extras', [('extras.html#guide', 'Gästeguide einzeln'), ('extras.html#ki', 'KI-Agenten'), ('extras.html#musik', 'Musikpaket'), ('extras.html#weitere', 'Shopify-Kanal mit Fanartikeln'), ('extras.html#weitere', 'Raumduft und Features')]),
        ('Service', [('fragen.html', 'Häufige Fragen'), ('fragen.html#kontakt', 'Kontakt'), ('fragen.html#kontakt', 'Gespräch vereinbaren')])]

def ld(name):
    org = {'@type': 'Organization', '@id': '#org', 'name': 'STAYNAMIC by GRENFORD', 'parentOrganization': {'@type': 'Organization', 'name': 'GRENFORD'},
           'description': 'Digitale Gästekommunikation für Ferienhäuser und Ferienwohnungen: Landingpage mit Direktbuchung, digitaler Gästeguide, automatische Gästemails, KI-Agent Verwaltung.',
           'areaServed': 'DE', 'knowsAbout': ['Ferienhausvermietung', 'Direktbuchung', 'digitaler Gästeguide', 'Gästekommunikation', 'Ferienwohnung vermarkten']}
    off = lambda n, p, d, unit=None: {'@type': 'Offer', 'name': n, 'description': d, 'priceCurrency': 'EUR', 'price': p,
                                      **({'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': p, 'priceCurrency': 'EUR', 'unitText': unit, 'valueAddedTaxIncluded': False}} if unit else {})}
    svc = {'@type': 'Service', 'name': 'STAYNAMIC', 'serviceType': 'Vermarktung und Gästekommunikation für Ferienhäuser', 'provider': {'@id': '#org'}, 'areaServed': 'DE',
           'audience': {'@type': 'Audience', 'audienceType': 'Eigentümer und Vermieter von Ferienhäusern und Ferienwohnungen'},
           'offers': [off('Presence-Paket', '199', 'Eigene Landingpage, Listing auf STAYNAMIC Booking, kostenlose Werbung auf Meta. Auch mit Agentur buchbar.', 'Jahr'),
                      off('Eigentümer-Paket', '1290', 'Einmalige Einrichtung: Landingpage in 2 Sprachen, persönlicher Gästeguide, 8 automatische Mails, persönliche Einrichtung und Beratung.'),
                      off('KI-Agent Verwaltung', '55', 'KI-Agent für die Verwaltung der Ferienimmobilie, zusätzlich zum Eigentümer-Paket.', 'Monat'),
                      off('Gästeguide einzeln', '24', 'Digitaler Gästeguide per Link und QR-Code, auch mit Agentur buchbar.', 'Monat'),
                      off('Musikpaket', '149', '5 personalisierte Songs zum Ferienhaus auf Spotify, Apple Music und Amazon Music.')]}
    g = [org, svc]
    if name == 'index.html':
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in KURZ]})
    if name == 'fragen.html':
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in FAQ]})
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/')


def shell(name, title, body):
    cols = ''.join(f'<div><b>{h}</b>' + ''.join(f'<a href="{u}"' + (' target="_blank" rel="noopener"' if u.startswith('http') else '') + f'>{t}</a>' for u, t in xs) + '</div>' for h, xs in MENU)
    title, desc = SEO[name]
    doc = f'''<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="de_DE">
<script type="application/ld+json">{ld(name)}</script>
<meta name="claude:search" content="{SEARCH}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
{FONTS}<link rel="stylesheet" href="style.css">
<header class="top" id="top">
<div class="left"><button class="menu-btn" type="button" aria-expanded="false" aria-controls="overlay"><i></i>Menü</button><span class="lang">DE · EN</span></div>
<a class="logo" href="index.html" aria-label="STAYNAMIC by GRENFORD, Startseite">{LOGO_H}</a>
<div class="right"><a class="ghost hide-s" href="{BOOK}" target="_blank" rel="noopener">STAYNAMIC Booking</a><a class="ghost hide-s hide-m" href="pakete.html">Pakete</a><a class="ghost hide-s hide-m" href="extras.html">Extras</a><a class="ghost fill" href="fragen.html#kontakt">Anfragen</a></div>
</header>
<div class="overlay" id="overlay" hidden><div class="head"><span class="ologo">{LOGO_H}</span><button class="close" type="button" aria-label="Menü schließen">×</button></div>
<nav class="cols" aria-label="Hauptmenü">{cols}</nav>
<div class="addr"><span>STAYNAMIC by Grenford · Kurfürstendamm 96 · 10709 Berlin</span><a href="mailto:hello@staynamic.com">hello@staynamic.com</a><a href="https://wa.me/491724259087">WhatsApp +49 172 4259087</a></div></div>
<main>{body}</main>
<footer>
<div class="foot">
<div class="l"><span class="name">{LOGO_S}</span><p>Kurfürstendamm 96<br>10709 Berlin</p>
<p><a href="mailto:hello@staynamic.com">hello@staynamic.com</a><br>WhatsApp <a href="https://wa.me/491724259087">+49 172 4259087</a><br>Instagram <a href="https://www.instagram.com/staynamic/">@staynamic</a></p>
<p><a href="{BOOK}" target="_blank" rel="noopener">STAYNAMIC Booking</a></p></div>
<div class="r"><p class="hand">Sprechen wir über Ihr Haus.</p><p>Kostenlos, rund 15 Minuten, ohne Verkaufsdruck. Ein Vermieter antwortet Ihnen in der Regel innerhalb von 24 Stunden.</p><a class="ghost" href="fragen.html#kontakt">Gespräch vereinbaren</a></div>
</div>
<div class="legal"><span>© 2026 STAYNAMIC by Grenford · Alle Preise netto zuzüglich gesetzlicher Mehrwertsteuer</span><nav><a href="https://www.staynamic.com/legal#imprint">Impressum</a><a href="https://www.staynamic.com/legal#privacy">Datenschutz</a><a href="https://www.staynamic.com/legal#terms">AGB</a></nav></div>
</footer>
<script>
{{
  const sl = document.querySelector('[data-slider]');
  if (sl) {{
    const im = [...sl.querySelectorAll(':scope > img')], dots = [...sl.querySelectorAll('.sl-dots button')], cap = sl.querySelector('.sl-cap');
    let i = 0, t;
    const go = n => {{ im[i].classList.remove('on'); dots[i].removeAttribute('aria-current'); i = (n + im.length) % im.length; im[i].classList.add('on'); dots[i].setAttribute('aria-current', 'true'); cap.textContent = im[i].dataset.cap; }};
    const play = () => {{ clearInterval(t); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) t = setInterval(() => go(i + 1), 6000); }};
    dots.forEach((d, n) => d.addEventListener('click', () => {{ go(n); play(); }}));
    go(0); play();
  }}
  const top = document.getElementById('top'), ov = document.getElementById('overlay'), btn = top.querySelector('.menu-btn');
  const solid = () => top.classList.toggle('solid', window.scrollY > window.innerHeight * 0.6 || !document.querySelector('.stage'));
  window.addEventListener('scroll', solid, {{ passive: true }}); solid();
  const open = o => {{ ov.hidden = !o; btn.setAttribute('aria-expanded', String(o)); document.body.style.overflow = o ? 'hidden' : ''; if (o) ov.querySelector('.close').focus(); else btn.focus(); }};
  btn.addEventListener('click', () => open(true));
  ov.querySelector('.close').addEventListener('click', () => open(false));
  ov.addEventListener('click', e => {{ if (e.target.closest('a')) open(false); }});
  document.addEventListener('keydown', e => {{ if (e.key === 'Escape' && !ov.hidden) open(false); }});
  const f = document.getElementById('f');
  if (f) f.addEventListener('submit', e => {{
    e.preventDefault();
    const v = id => document.getElementById(id).value.trim();
    if (!v('f-name')) return document.getElementById('f-name').focus();
    if (!v('f-mail')) return document.getElementById('f-mail').focus();
    document.getElementById('f-ok').hidden = false;
    location.href = 'mailto:hello@staynamic.com?subject=' + encodeURIComponent('Anfrage STAYNAMIC: ' + v('f-paket')) + '&body=' + encodeURIComponent('Name: ' + v('f-name') + '\\nE-Mail: ' + v('f-mail') + '\\nInteresse: ' + v('f-paket') + '\\n\\n' + v('f-msg'));
  }});
}}
</script>
'''
    if name != 'index.html':
        doc = ('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
               + doc.replace('<header', '</head><body><header', 1) + '</body></html>')
    return doc


def stage(img, h1, line, short=True, pos='50% 55%', sr=''):
    return (f'<section class="stage{" short" if short else ""}"><img src="img/{img}" alt="{ALT.get(img, '')}" style="object-position:{pos}">'
            f'<div class="mark"><h1>{h1}' + (f'<span class="sr"> {sr}</span>' if sr else '') + f'</h1><p class="caps">{line}</p></div></section>')


JOURNEY = [('Buchung', 'Willkommen', 'Bestätigung in Ihrem Design, Zahlungsinformationen mit GiroCode, PDF zum Abheften.'),
           ('Vor der Anreise', 'Vorfreude', 'Anreise, Schlüssel, Parken und der Link zum Gästeguide, auf Deutsch oder Englisch.'),
           ('Ankunft', 'Ein QR-Code', 'Der Gästeguide öffnet sich im Browser: WLAN, Hausregeln, Sauna, Tipps für die Umgebung.'),
           ('Aufenthalt', 'Gut betreut', 'Steht etwas Besonderes an, geht die passende situationsabhängige Mail raus.'),
           ('Abreise', 'Danke', 'Check-out-Hinweise, ein persönlicher Gruß und die Bitte um eine Bewertung.'),
           ('Danach', 'Wiederkommen', 'Landingpage und STAYNAMIC-Kanäle halten Ihr Haus im Gedächtnis, direkt buchbar.')]
TICKS_P = ['Personalisierte eigene Landingpage', 'Listing auf <a href="https://fischerdorfzirchow.de/" target="_blank" rel="noopener">STAYNAMIC Booking</a>',
           'Kostenlose Werbung auf unseren Meta-Plattformen Instagram und Facebook, wöchentlich',
           'Auch buchbar, wenn Sie bei Ihrer Ferienvermietungsagentur bleiben']
P_TXT = 'Ihr Haus mit eigenem Auftritt, auch ohne Plattform gut zu finden: ein weiterer Einnahmekanal neben Ihrer Agentur oder den Portalen. Lassen Sie uns persönlich sprechen.'
P_PRICE = '<b><s>299 €</s> 199 €</b>Angebot, netto pro Jahr'
TICKS_E = ['Personalisierter Gästeguide per Link und QR-Code inklusive', 'Eigene personalisierte Landingpage',
           'Zwei Sprachen, Deutsch und Englisch, weitere Sprachen möglich', '8 Mails, voll automatisiert',
           '5 situationsabhängige Mailings', 'Bis zu 3 individuelle Zusatzmailings', 'Individuelles Corporate Design',
           'Personalisierte PDF-Vorlagen, GiroCodes und Zahlungsinformationen',
           'Listing auf <a href="https://fischerdorfzirchow.de/" target="_blank" rel="noopener">STAYNAMIC Booking</a>: im ersten Jahr kostenlos, ab dem zweiten Jahr 199 € netto Fixpreis pro Jahr',
           'Kostenlose Werbung auf unseren Meta-Plattformen', 'Persönliche Einrichtung, Testversand und Qualitätskontrolle',
           'Spezifische kostenlose Beratungen über das Jahr']
E_TXT = 'STAYNAMIC™ Digitale Gästekommunikation: alles eingerichtet, getestet und in Ihrem Design.'
E_PRICE = '<b>1.290 €</b>netto, einmalige Einrichtung, keine weiteren Kosten*'
E_NOTE = ('* Außer Sie buchen den KI-Agenten Verwaltung hinzu, er wird monatlich abgerechnet. '
          'Das Listing auf STAYNAMIC Booking kostet ab dem zweiten Jahr 199 € netto pro Jahr.')
TICKS_A = ['Beantwortet Gästenachrichten rund um die Uhr, auf Deutsch und Englisch', 'Buchungsbestätigung, Anreiseinfos und Bewertungsanfrage automatisch',
           'Koordiniert die Reinigung zwischen Abreise und Anreise', 'Prüft täglich Kalender und Preise und schlägt Anpassungen vor',
           'Antwortet auf Bewertungen in Ihrem Ton', 'Monatsbericht mit Belegung, Umsatz und offenen Punkten',
           'Preisänderungen, Erstattungen und Stornos nur mit Ihrer Freigabe', 'Ein Mensch übernimmt, wenn der Agent nicht weiterweiß']
AGENT_TXT = 'STAYNAMIC™ KI-Verwaltungsagent: ein digitaler Gastgeber, der Ihr Ferienhaus im Alltag verwaltet. Er arbeitet mit Ihrem Buchungssystem zusammen; welche Anbindung passt, klären wir im Gespräch.'
A_PRICE = '<b>55 €*</b>netto pro Monat und Objekt'
A_NOTE = '* Nur zusätzlich zum Eigentümer-Paket buchbar. Monatliche Abrechnung.'
TICKS_M = ['5 selbst komponierte, personalisierte Songs', 'Professionell produziert, abgestimmt auf Ihr Haus',
           'Veröffentlicht auf Spotify, Apple Music und Amazon Music', 'Jeder weitere Song 14,99 € netto']
M_TXT = 'Ihr Haus hat ein eigenes Album. Den Meerblick kann man nicht einpacken, die Musik schon.'
ALT = {'beach-house-aussen.webp': 'Reetgedecktes Ferienhaus Beach House Usedom von außen', 'beach-house-terrasse.webp': 'Terrasse des Ferienhauses Beach House Usedom', 'beach-house-wohnen.webp': 'Wohnzimmer mit Kaminofen im Beach House Usedom', 'beach-house-kueche.webp': 'Küche im Ferienhaus Beach House Usedom', 'beach-house-schlafen.webp': 'Schlafzimmer im Beach House Usedom', 'beach-house-bad.webp': 'Bad im Ferienhaus Beach House Usedom', 'beach-house-sauna.webp': 'Private Sauna im Ferienhaus Beach House Usedom', 'beach-house-garten.webp': 'Garten des Beach House Usedom', 'af-terrasse.webp': 'Terrasse des Ferienhauses Auszeitfischer in Zirchow auf Usedom', 'af-wohnen.webp': 'Wohnzimmer mit Kaminofen im Ferienhaus Auszeitfischer'}
KURZ = [('Was ist STAYNAMIC?', 'STAYNAMIC ist ein Service von GRENFORD aus Berlin für private Vermieter von Ferienhäusern und Ferienwohnungen. STAYNAMIC richtet eine eigene Landingpage mit Direktbuchung, einen digitalen Gästeguide, automatische Gästemails und auf Wunsch einen KI-Agenten für die Verwaltung ein.'), ('Für wen ist STAYNAMIC?', 'Für Eigentümer, die ihr Ferienhaus selbst vermieten oder bei ihrer Vermietungsagentur bleiben und zusätzlich Direktbuchungen ohne Provision gewinnen möchten. Entstanden ist STAYNAMIC am eigenen Beach House Usedom.'), ('Was kostet STAYNAMIC?', 'Das Presence-Paket kostet im Angebot 199 € netto pro Jahr, das Eigentümer-Paket einmalig 1.290 € netto. Der KI-Agent Verwaltung kostet 55 € netto im Monat, der Gästeguide einzeln 24 € netto im Monat.'), ('Wie bekomme ich mehr Direktbuchungen?', 'Mit einer eigenen Landingpage, dem Listing auf STAYNAMIC Booking, Werbung auf Instagram und Facebook und einem Gästeguide, der zufriedene Gäste zur direkten Wiederbuchung führt. Jede Direktbuchung spart die Provision der Buchungsportale.')]
li = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'

SHOW = '''<section class="sec" id="einblick"><div class="wrap"><div class="head-c"><p class="caps">Was in den Paketen steckt</p><h2>So sieht es aus</h2></div>
<div class="show">
<article><div class="shot pair"><a href="https://www.beachhouseusedom.de/" target="_blank" rel="noopener"><img src="img/shot-landing-bh.webp" alt="Landingpage des Beach House Usedom" loading="lazy"></a><a href="https://www.auszeitfischer.de/" target="_blank" rel="noopener"><img src="img/shot-landing-af.webp" alt="Landingpage des Auszeitfischer" loading="lazy"></a></div>
<span class="caps">Presence- und Eigentümer-Paket</span><h3>Eigene Landingpage</h3><p>Ihr Haus mit eigener Website, Fotos, Ausstattung, Lage und Direktbuchung, auf Deutsch und Englisch. Beispiele: Beach House Usedom und Auszeitfischer.</p></article>
<article><div class="shot"><img src="img/shot-guide.webp" alt="Digitaler Gästeguide des Beach House Usedom mit Kacheln und Chat" loading="lazy" style="object-position:50% 0"></div>
<span class="caps">Eigentümer-Paket oder einzeln für 24 € im Monat</span><h3>Persönlicher Gästeguide</h3><p>Per Link und QR-Code im Browser, ohne App: Wetter, An- und Abreise, WLAN, Hausregeln und Tipps für die Umgebung. Gäste finden alles, bevor sie fragen.</p></article>
<article><div class="shot"><img src="img/af-terrasse.webp" alt="Terrasse des Ferienhauses Auszeitfischer in Zirchow auf Usedom" loading="lazy"></div>
<span class="caps">Presence- und Eigentümer-Paket</span><h3>STAYNAMIC Booking und Meta</h3><p>Ihr Haus auf <a href="https://fischerdorfzirchow.de/" target="_blank" rel="noopener">STAYNAMIC Booking</a> und mit kostenloser Werbung auf unseren Kanälen bei Instagram und Facebook. Ein weiterer Einnahmekanal, auch neben Ihrer Agentur.</p></article>
<article><div class="shot"><img src="img/af-wohnen.webp" alt="Wohnzimmer mit Kaminofen im Ferienhaus Auszeitfischer" loading="lazy"></div>
<span class="caps">Eigentümer-Paket</span><h3>Mails in Ihrem Design</h3><p>8 voll automatisierte Mails von der Buchung bis nach der Abreise, dazu situationsabhängige und individuelle Mailings, PDF-Vorlagen und GiroCodes, in zwei oder mehr Sprachen.</p></article>
</div></div></section>
'''


def room(id_, img, word1, word2, text, price, ticks, rev=False, pos='50% 50%', note='', more='pakete.html'):
    return (f'<section class="room{" rev" if rev else ""}" id="{id_}"><div class="ph"><img src="img/{img}" alt="{ALT.get(img, '')}" style="object-position:{pos}"></div>'
            f'<div class="tx"><h2 class="spaced"><span>{word1}</span><span>{word2}</span></h2><p>{text}</p><p class="price">{price}</p>{li(ticks)}'
            + (f'<p class="fn">{note}</p>' if note else '') +
            f'<div class="acts"><a class="ghost fill" href="fragen.html#kontakt">Anfragen</a><a class="ghost" href="{more}">Details</a></div></div></section>')


home = '''
<section class="stage slider" data-slider><img src="img/beach-house-aussen.webp" alt="Das Beach House Usedom, ein reetgedecktes Ferienhaus" style="object-position:50% 62%" data-cap="Beach House Usedom" class="on"><img src="img/af-aussen.webp" alt="Ferienhaus Auszeitfischer in Zirchow auf Usedom" style="object-position:50% 55%" data-cap="Referenz · Auszeitfischer, Zirchow" loading="lazy"><img src="img/beach-house-terrasse.webp" alt="Terrasse des Beach House Usedom" style="object-position:50% 50%" data-cap="Beach House Usedom" loading="lazy"><img src="img/af-terrasse.webp" alt="Terrasse des Auszeitfischer mit Sonnenschirm" style="object-position:50% 60%" data-cap="Referenz · Auszeitfischer, Zirchow" loading="lazy"><img src="img/af-garten.webp" alt="Garten des Auszeitfischer mit Hängematte und Grillplatz" style="object-position:50% 55%" data-cap="Referenz · Auszeitfischer, Zirchow" loading="lazy">
<div class="mark"><h1 class="hlogo">''' + LOGO_S + '''<span class="sr">STAYNAMIC: Ferienhaus vermarkten, Direktbuchungen steigern, Gästekommunikation automatisieren</span></h1><p class="caps">Von Vermieter für Vermieter</p></div><a class="scroll" href="#intro">Entdecken</a>
<div class="sl-ui"><span class="sl-cap caps">Beach House Usedom</span><span class="sl-dots"><button type="button" aria-label="Bild 1"></button><button type="button" aria-label="Bild 2"></button><button type="button" aria-label="Bild 3"></button><button type="button" aria-label="Bild 4"></button><button type="button" aria-label="Bild 5"></button></span></div></section>
<section class="slab" id="intro"><p class="caps">Digitale Gästekommunikation für Ferienhäuser und Ferienwohnungen</p>
<p class="big">Ein Ferienhaus verdient den Auftritt eines Boutique-Hotels. STAYNAMIC gibt Ihrer Ferienwohnung oder Ihrem Ferienhaus eine eigene Landingpage mit Direktbuchung, einen digitalen Gästeguide per QR-Code und automatische Mails in Ihrem Design, von der Buchung bis nach der Abreise. Entwickelt am eigenen Haus auf Usedom.</p>
<a class="ghost" href="geschichte.html">Die Geschichte</a></section>

<section class="sec"><div class="wrap collage">
<div class="a"><img src="img/beach-house-terrasse.webp" alt="Terrasse des Beach House Usedom" loading="lazy"></div>
<div class="b"><img src="img/beach-house-wohnen.webp" alt="Wohnzimmer mit Kaminofen" loading="lazy"></div>
<div class="t"><h2>Beach House Usedom</h2><p>Hier ist STAYNAMIC entstanden. Seit 2022 vermietet, erst ganz selbst, dann mit einer Agentur. Jede Mail, jede Vorlage und jede Kachel im Gästeguide ist hier zuerst gelaufen.</p><a href="geschichte.html">Mehr erfahren</a></div>
</div></section>

<section class="sec" id="referenz" style="background:var(--dune-2)"><div class="wrap"><div class="head-c"><p class="caps">Referenz</p><h2>Auszeitfischer, Zirchow auf Usedom</h2></div>
<p class="prose c" style="margin-top:28px;font-size:19px;color:var(--muted)">Ein freistehendes Ferienhaus mit Sauna, Kaminofen und Garten im Fischerdorf Zirchow: 104 m², zwei Schlafzimmer, zwei Bäder, Platz für vier Personen. STAYNAMIC hat dem Haus einen eigenen Auftritt gegeben, mit Landingpage, Direktbuchung und persönlichem Gästeguide.</p>
<div class="mosaic"><img class="w" src="img/af-aussen.webp" alt="Auszeitfischer von außen" loading="lazy"><img src="img/af-wohnen.webp" alt="Wohnzimmer mit Kaminofen" loading="lazy"><img src="img/af-kueche.webp" alt="Küche" loading="lazy"><img src="img/af-sauna.webp" alt="Private Sauna" loading="lazy"><img src="img/af-bad.webp" alt="Bad mit Badewanne" loading="lazy"></div>
<div class="c-acts"><a class="ghost" href="https://www.auszeitfischer.de/" target="_blank" rel="noopener">Landingpage ansehen</a><a class="ghost" href="https://www.beachhouseusedom.de/" target="_blank" rel="noopener">Beach House Usedom ansehen</a></div>
</div></section>

<section class="sec" style="padding-top:clamp(40px,6vw,80px)"><div class="wrap"><p class="prose">Gäste merken sich nicht das Inserat, sondern wie sie empfangen wurden: die Mail vor der Anreise, der Guide auf dem Handy, das Danke beim Abschied. Genau das richtet STAYNAMIC für Ihr Haus ein, in Ihrem Ton und in zwei Sprachen.</p></div></section>
''' + SHOW + room('presence', 'beach-house-kueche.webp', 'Presence', 'Paket', P_TXT, P_PRICE, TICKS_P) \
    + room('eigentuemer', 'beach-house-schlafen.webp', 'Eigentümer', 'Paket', E_TXT, E_PRICE, TICKS_E[:6] + ['und sechs weitere Leistungen'], rev=True, note=E_NOTE) \
    + room('musik', 'beach-house-terrasse.webp', 'Musik', 'Paket', M_TXT, '<b>149 €</b>netto einmalig für 5 Songs', TICKS_M, more='extras.html#musik') + '''
''' + '<section class="sec" id="kurz"><div class="wrap"><div class="head-c"><p class="caps">Kurz erklärt</p><h2>STAYNAMIC in vier Antworten</h2></div><div class="kurz">' + ''.join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q, a in KURZ) + '</div></div></section>' + '''
<section class="sec"><div class="wrap"><div class="head-c"><p class="caps">Mehr Netto vom Brutto</p><h2>Drei Hebel, am eigenen Haus erprobt</h2></div>
<div class="three">
<div><span class="n">I</span><h3>Direkt gebucht</h3><p>Eigene Landingpage, <a href="https://fischerdorfzirchow.de/" target="_blank" rel="noopener">STAYNAMIC-Buchungsseite</a> und Social Media bringen Anfragen ohne Plattform dazwischen. Jede direkte Wiederbuchung spart Provision.</p></div>
<div><span class="n">II</span><h3>Weniger Handarbeit</h3><p>Bis zu 16 Mailvorlagen laufen automatisch. Der Gästeguide beantwortet die üblichen Fragen, bevor sie gestellt werden.</p></div>
<div><span class="n">III</span><h3>Ein Haus als Marke</h3><p>Ein Design für Website, Guide, Mails und PDFs, auf Deutsch und Englisch. So tritt Ihr Haus auf wie ein Boutique-Hotel.</p></div>
</div></div></section>

<section class="sec" style="background:var(--dune-2)"><div class="wrap notes">
<div class="paper"><p class="caps">Notiz vom Gastgeber</p>
<p class="hand">Ich wollte mein Haus so führen wie ein kleines Hotel, ohne dass am Ende kaum etwas übrig bleibt. Daraus ist STAYNAMIC geworden.</p>
<p class="who">Marco Kaimann, Vermieter des Beach House Usedom seit 2022</p></div>
<a class="circle" href="extras.html#musik"><img src="img/beach-house-terrasse.webp" alt="Terrasse des Ferienhauses Beach House Usedom" loading="lazy"><div><span class="caps">Musikpaket</span><p>Ihr Haus hat ein eigenes Album.</p></div></a>
<div class="below"><a href="extras.html#musik">Hörbeispiele</a><a href="extras.html">Alle Extras</a></div>
</div></section>

<section class="pano"><img src="img/beach-house-garten.webp" alt="Garten des Beach House Usedom" loading="lazy" style="object-position:50% 40%"><div><span class="caps">Von der Buchung bis zur nächsten Buchung</span><h2>Die Gästereise</h2><a class="ghost" href="#reise">Ansehen</a></div></section>
<section class="sec" id="reise"><div class="wrap"><p class="prose">An jeder Station meldet sich Ihr Haus, in Ihrem Ton und Ihrem Design.</p>
<div class="journey">''' + ''.join(f'<div><span class="caps">{a}</span><h3>{b}</h3><p>{c}</p></div>' for a, b, c in JOURNEY) + '''</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap offer">
<div><p class="caps">Das Komplettpaket</p><h3>Eigentümer-Paket</h3><p class="p">einmalig <b>1.290 €</b> netto</p></div>
<div class="ph"><span class="tag caps">Inkl. Gästeguide</span><img src="img/beach-house-bad.webp" alt="Bad im Ferienhaus Beach House Usedom" loading="lazy"><a class="ghost" href="pakete.html#eigentuemer">Details und Anfrage</a></div>
<p class="d">Gästeguide und eigene Landingpage, 8 voll automatisierte Mails und weitere Mailings, Corporate Design, PDF-Vorlagen, GiroCodes, zwei Sprachen oder mehr. Dazu das Listing auf STAYNAMIC Booking, im ersten Jahr kostenlos, persönliche Einrichtung und kostenlose Beratungen über das Jahr. Keine weiteren Kosten, außer Sie buchen den KI-Agenten Verwaltung monatlich hinzu.</p>
</div></section>
'''

story = stage('beach-house-garten.webp', 'Geschichte', 'Aus dem eigenen Ferienhaus entstanden', sr='von STAYNAMIC: von Vermieter für Vermieter') + '''
<section class="slab"><p class="caps">Marco Kaimann</p><p class="big">STAYNAMIC kommt nicht aus einer Agentur und nicht aus dem Silicon Valley, sondern von der Terrasse des Beach House Usedom.</p></section>
<section class="sec"><div class="wrap split">
<img src="img/marco-kaimann.webp" alt="Porträt Marco Kaimann" loading="lazy">
<div><p class="caps">Von Vermieter für Vermieter</p><h2>Gründer und Gastgeber seit 2022</h2>
<p>„Seit 2022 vermiete ich das Beach House Usedom. Am Anfang alles selbst: Anfragen am Abend, Fragen nach WLAN und Sauna, die Zahlungsinformationen, die Mail vor der Anreise und die danach.</p>
<p>Danach kam die Erfahrung mit einer Vermietungsagentur. Ich habe gesehen, was professionelle Abläufe bringen, und auch, was am Ende beim Eigentümer ankommt.</p>
<p>Aus beidem habe ich STAYNAMIC entwickelt. Mein Ziel: Vermieter sollen mehr Netto vom Brutto behalten und ihr Haus so professionell führen wie ein Boutique-Hotel.“</p>
<p class="sig">Marco Kaimann</p></div></div></section>
<section class="sec" style="background:var(--dune-2)"><div class="wrap"><div class="head-c"><p class="caps">Drei Stationen</p><h2>Selbst vermietet, Agentur erlebt, STAYNAMIC gebaut</h2></div>
<div class="stations">
<div><b>2022</b><h3>Selbst vermieten</h3><p>Jede Anfrage, jede Mail, jede Rückfrage selbst. Man lernt, was Gäste wirklich wissen wollen und wann.</p></div>
<div><b>Agentur</b><h3>Abläufe von Profis</h3><p>Saubere Prozesse und weniger Arbeit. Gleichzeitig wird klar, wie viel vom Umsatz unterwegs bleibt.</p></div>
<div><b>Heute</b><h3>STAYNAMIC</h3><p>Die Abläufe einer Agentur, der Auftritt eines Boutique-Hotels und die Nähe eines privaten Gastgebers.</p></div>
</div></div></section>
<section class="sec" id="beach-house"><div class="wrap"><div class="head-c"><p class="caps">Usedom</p><h2>Das Beach House</h2></div>
<div class="mosaic"><img class="w" src="img/beach-house-aussen.webp" alt="Beach House Usedom von außen" loading="lazy"><img src="img/beach-house-kueche.webp" alt="Küche" loading="lazy"><img src="img/beach-house-sauna.webp" alt="Sauna" loading="lazy"><img src="img/beach-house-schlafen.webp" alt="Schlafzimmer" loading="lazy"><img src="img/beach-house-bad.webp" alt="Bad" loading="lazy"></div></div></section>
'''

pakete = stage('beach-house-kueche.webp', 'Pakete', 'Zwei Pakete, klare Preise', sr='und Preise für Ferienhausvermieter') + '''
<section class="slab"><p class="caps">Presence-Paket oder Eigentümer-Paket</p><p class="big">Starten Sie mit einem eigenen Auftritt, im Angebot für 199 € statt 299 € im Jahr, auch neben Ihrer Agentur. Oder richten Sie mit dem Eigentümer-Paket für einmalig 1.290 € die komplette Gästekommunikation ein, ohne weitere Kosten. Dazu buchbar: der KI-Agent Verwaltung für 55 € im Monat.</p></section>
''' + SHOW + room('presence', 'beach-house-wohnen.webp', 'Presence', 'Paket', P_TXT, P_PRICE, TICKS_P) \
    + room('eigentuemer', 'beach-house-terrasse.webp', 'Eigentümer', 'Paket', E_TXT, E_PRICE, TICKS_E, rev=True, note=E_NOTE) \
    + room('agent', 'beach-house-garten.webp', 'KI-Agent', 'Verwaltung', AGENT_TXT, A_PRICE, TICKS_A, note=A_NOTE) + '''
<section class="sec" id="mailings"><div class="wrap"><div class="head-c"><p class="caps">Im Eigentümer-Paket</p><h2>Jede Mail in Ihrem Design, in zwei Sprachen</h2></div>
<div style="max-width:900px;margin:56px auto 0"><div class="mailgrid">''' + ''.join(
    f'<span class="{c}"><b>{i + 1}</b>{t}</span>' for i, (c, t) in enumerate([('m1', 'Haupt')] * 8 + [('m2', 'Situativ')] * 5 + [('m3', 'Individuell')] * 3)) + '''</div>
<div class="legend"><span style="--c:#4b463f">8 Hauptmailings</span><span style="--c:#6b7166">5 situationsabhängig</span><span style="--c:#a88b62">bis zu 3 individuell</span></div></div>
<div class="nums"><div><b>16</b><span>Mailvorlagen</span></div><div><b>32</b><span>Sprachfassungen</span></div><div><b>1</b><span>Design für alles</span></div></div>
<p class="prose c" style="margin-top:64px;font-size:18px;color:var(--muted)">Alle Preise netto zuzüglich gesetzlicher Mehrwertsteuer. Gästeguide, Musikpaket, Shopify-Kanal und weitere Extras werden gesondert berechnet.</p></div></section>
<section class="sec" style="background:var(--dune-2)"><div class="wrap"><div class="head-c"><p class="caps">Ablauf</p><h2>So kommen Sie zu STAYNAMIC</h2></div>
<div class="stations"><div><b>1</b><h3>Kennenlernen und Briefing</h3><p>Ein kurzes Gespräch über Ihr Haus. Danach schicken Sie Texte, Fotos, Hausinfos und Zahlungsdaten.</p></div>
<div><b>2</b><h3>Aufbau</h3><p>Design, Landingpage, Gästeguide, Mails und PDF-Vorlagen in Deutsch und Englisch.</p></div>
<div><b>3</b><h3>Test und Start</h3><p>Testversand, Qualitätskontrolle, Einrichtung der Automatisierungen. Dann geht Ihr Haus live.</p></div></div></div></section>
'''

REC = [('cover-beach-house.webp', 'Beach House Usedom', 'Usedom · Café-del-Mar-Klänge', 'https://open.spotify.com/album/4RYQLf4hKyIb2YFUxJtMKW'),
       ('cover-chalet-kuhhaut.webp', 'Chalet Kuhhaut', 'Neukirchen, Österreich · Après-Ski und Alpenrock', 'https://open.spotify.com/album/309UGipz7IA9w77CKfSxU5'),
       ('cover-villa-tibu.webp', 'Villa Tibu', 'Lombok, Indonesien · Meer und Naturklänge', 'https://open.spotify.com/album/46dhSmm7u4ubaSesAl2xQ1')]
extras = stage('beach-house-sauna.webp', 'Extras', 'Ihr Haus mit allen Sinnen', sr='für Ferienhäuser: Gästeguide, KI-Agenten, Musik und mehr') + '''
<section class="slab"><p class="caps">Ergänzungen zu den Paketen</p><p class="big">Hörbar, sichtbar, greifbar: Extras, die aus Ihrem Haus eine Marke machen, an die sich Gäste erinnern. Einzeln buchbar, auch ohne Paket.</p></section>
<section class="sec" id="guide"><div class="wrap offer">
<div><p class="caps">Einzeln buchbar</p><h3>STAYNAMIC Gästeguide</h3><p class="p"><b>24 €</b> netto pro Monat</p></div>
<div class="ph"><span class="tag caps">Auch mit Agentur</span><img src="img/beach-house-wohnen.webp" alt="Wohnzimmer mit Kaminofen im Beach House Usedom" loading="lazy"><a class="ghost" href="fragen.html#kontakt">Gästeguide anfragen</a></div>
<p class="d">Ihr persönlicher Gästeguide per Link und QR-Code: WLAN, Hausregeln, Anreise, Ausstattung und Tipps für die Umgebung, auf Deutsch und Englisch, im Browser ohne App. Zusätzlich buchbar, auch wenn Ihr Haus bei einer Vermietungsagentur gelistet ist.</p>
</div></section>
<section class="sec" id="ki" style="background:var(--dune-2)"><div class="wrap"><div class="head-c"><p class="caps">KI-Agenten</p><h2>Digitale Helfer für Ihr Haus</h2></div>
<div class="list2">
<article><h3>KI-Agent Verwaltung</h3><p>Beantwortet Gästenachrichten rund um die Uhr, verschickt Bestätigungen und Anreiseinfos, koordiniert die Reinigung, prüft täglich Kalender und Preise und schickt Ihnen einen Monatsbericht. Preisänderungen, Erstattungen und Stornos nur mit Ihrer Freigabe.</p><span class="caps">55 € netto pro Monat und Objekt*</span><p class="fn">* Nur zusätzlich zum Eigentümer-Paket buchbar. <a href="pakete.html#agent">Alle Leistungen</a></p></article>
<article><h3>Social-Media-KI-Agent</h3><p>Plant und schreibt Beiträge für Instagram und Facebook rund um Ihr Haus, in Ihrem Ton und mit Ihren Fotos. Sie geben frei, was veröffentlicht wird.</p><span class="caps">Auf Anfrage</span></article>
</div></div></section>
<section class="sec" id="musik"><div class="wrap"><div class="head-c"><p class="caps">Musikpaket</p><h2>Ihr Haus hat ein Album</h2></div>
<p class="prose c" style="margin-top:28px;font-size:19px;color:var(--muted)">Fünf personalisierte Songs, selbst komponiert für den Charakter Ihres Hauses, professionell produziert und veröffentlicht auf Spotify, Apple Music und Amazon Music. Den Meerblick kann man nicht einpacken, die Musik schon.</p>
<p class="prose c" style="margin-top:18px;font-size:19px"><b>149 €</b> netto einmalig für 5 Songs · jeder weitere Song <b>14,99 €</b> netto</p>
<div class="records">''' + ''.join(f'<a href="{u}"><div class="disc"><img src="img/{i}" alt="Albumcover {t}" loading="lazy"></div><h3>{t}</h3><p>{d}</p><span>Auf Spotify anhören</span></a>' for i, t, d, u in REC) + '''</div></div></section>
<section class="sec" id="weitere" style="background:var(--dune-2)"><div class="wrap"><div class="head-c"><p class="caps">Weitere Extras</p><h2>Für Shop, Technik und Sinne</h2></div>
<div class="list2">
<article><h3>Shopify-Kanal mit Fanartikeln</h3><p>Ein personalisierter Shopify-Shop für Ihr Ferienhaus, verbunden mit Landingpage und Gästeguide: Fanartikel wie Caps, Handtücher oder Duftkerzen in Ihrem Design, dazu Gutscheine und Zusatzleistungen.</p><span class="caps">Auf Anfrage</span></article>
<article><h3>Zusätzliche Features</h3><p>Weitere Kacheln im Gästeguide, eigene Subdomains oder Ihre eigene Domain, direkt mit Landingpage und Gästeguide verbunden.</p><span class="caps">Auf Anfrage</span></article>
<article><h3>Personalisierter Raumduft</h3><p>Ein eigener Duft für Ihr Haus, abgestimmt auf Lage und Einrichtung. Gäste verbinden ihn mit ihrem Aufenthalt, und er passt in den Fanartikel-Shop.</p><span class="caps">Auf Anfrage</span></article>
</div></div></section>
'''

FAQ = [('Was kostet STAYNAMIC?', 'Das Presence-Paket kostet im Angebot 199 € statt 299 € netto pro Jahr. Das Eigentümer-Paket kostet einmalig 1.290 € netto für die Einrichtung der kompletten Gästekommunikation, ohne weitere Kosten; nur das Listing auf STAYNAMIC Booking kostet ab dem zweiten Jahr 199 € netto pro Jahr. Der KI-Agent Verwaltung kostet 55 € netto pro Monat und Objekt und ist nur zusätzlich zum Eigentümer-Paket buchbar. Der Gästeguide einzeln kostet 24 € netto pro Monat. Das Musikpaket mit 5 Songs kostet einmalig 149 € netto, jeder weitere Song 14,99 € netto. Raumduft, Shopify-Kanal und Social-Media-KI-Agent auf Anfrage.'),
       ('Was macht der KI-Verwaltungsagent?', 'Er beantwortet Gästenachrichten rund um die Uhr, verschickt Bestätigungen und Anreiseinfos, koordiniert die Reinigung, prüft täglich Kalender und Preise, antwortet auf Bewertungen und schickt Ihnen einen Monatsbericht. Preisänderungen, Erstattungen und Stornos schlägt er nur vor, entscheiden tun Sie. Wenn er nicht weiterweiß, übernimmt ein Mensch.'),
       ('Mein Haus ist bei einer Agentur gelistet. Kann ich trotzdem buchen?', 'Ja. Den Gästeguide für 24 € netto im Monat können Sie zusätzlich buchen, auch wenn eine Vermietungsagentur Ihr Haus vermarktet. Das Musikpaket und die übrigen Extras ebenfalls.'),
       ('Was ist der Unterschied zwischen den Paketen?', 'Das Presence-Paket macht Ihr Haus sichtbar: eigene Landingpage, Listing auf STAYNAMIC Booking und kostenlose Werbung auf unseren Meta-Plattformen, auch wenn Sie bei Ihrer Agentur bleiben. Das Eigentümer-Paket enthält zusätzlich den Gästeguide, 8 voll automatisierte Mails und weitere Mailings in zwei oder mehr Sprachen, Corporate Design, PDF-Vorlagen, GiroCodes, die persönliche Einrichtung und kostenlose Beratungen über das Jahr.'),
       ('Welche Mails sind enthalten?', '8 standardisierte Hauptmailings, 5 situationsabhängige Mailings und bis zu 3 individuelle Zusatzmailings, also bis zu 16 Vorlagen oder 32 Sprachfassungen pro Eigentümer. Welche Automatisierungen eingerichtet werden, hängt davon ab, was Ihr Buchungssystem technisch erlaubt.'),
       ('Was ist ein digitaler Gästeguide?', 'Ein digitaler Gästeguide ersetzt die Gästemappe aus Papier. Gäste öffnen ihn per Link oder QR-Code im Browser und finden dort WLAN, Anreise, Hausregeln, Ausstattung und Tipps für die Umgebung, auf Deutsch und Englisch. Bei STAYNAMIC ist er im Eigentümer-Paket enthalten oder einzeln für 24 € netto im Monat buchbar.'),
       ('Wie bekomme ich mehr Direktbuchungen für mein Ferienhaus?', 'Mit einer eigenen Landingpage mit Direktbuchung, dem Listing auf STAYNAMIC Booking, Beiträgen auf Instagram und Facebook und einem Gästeguide, der Stammgäste direkt zurückholt. So entstehen Buchungen ohne Provision der Portale.'),
       ('Kann ich STAYNAMIC nutzen, wenn mein Ferienhaus bei einer Agentur ist?', 'Ja. Das Presence-Paket und der Gästeguide einzeln sind ausdrücklich auch buchbar, wenn Sie bei Ihrer Ferienvermietungsagentur bleiben. Sie gewinnen damit einen weiteren Einnahmekanal.'),
       ('Müssen meine Gäste eine App installieren?', 'Nein. Landingpage und Gästeguide laufen im Browser. Gäste öffnen den Guide per Link oder QR-Code, auf jedem Gerät.'),
       ('Muss ich Airbnb oder Booking.com verlassen?', 'Nein. STAYNAMIC ergänzt die Plattformen. Ziel ist, dass mehr Gäste direkt bei Ihnen anfragen und wiederkommen.'),
       ('Kann ich meine eigene Domain nutzen?', 'Ja, als Zusatz-Feature. Ihre Domain wird direkt mit Landingpage und Gästeguide verbunden.'),
       ('Wer steckt hinter STAYNAMIC?', 'Marco Kaimann, Vermieter des Beach House Usedom seit 2022 und Gründer von GRENFORD. STAYNAMIC ist eine Marke von GRENFORD mit Sitz in Berlin.')]
fragen = stage('beach-house-schlafen.webp', 'Fragen', 'Und wie Sie uns erreichen', sr='und Antworten zu STAYNAMIC') + '''
<section class="sec"><div class="wrap"><div class="head-c"><p class="caps">Häufige Fragen</p><h2>Kurz beantwortet</h2></div>
<div class="faqw">''' + ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ)) + '''</div></div></section>
<section class="sec" id="kontakt" style="background:var(--dune-2)"><div class="wrap contact">
<div><p class="caps">Kontakt</p><h2 style="font-size:clamp(28px,3.4vw,44px);margin:16px 0 24px">Sprechen wir über Ihr Haus</h2>
<p style="color:var(--muted)">Kostenlos, rund 15 Minuten und ohne Verkaufsdruck. Ein Vermieter antwortet Ihnen in der Regel innerhalb von 24 Stunden.</p>
<p style="margin-top:28px;line-height:2">E-Mail <a href="mailto:hello@staynamic.com">hello@staynamic.com</a><br>WhatsApp <a href="https://wa.me/491724259087">+49 172 4259087</a><br>Instagram <a href="https://www.instagram.com/staynamic/">@staynamic</a><br>Kurfürstendamm 96, 10709 Berlin</p></div>
<form id="f" novalidate>
<label for="f-name">Name<input id="f-name" autocomplete="name" required></label>
<label for="f-mail">E-Mail<input id="f-mail" type="email" autocomplete="email" required></label>
<label for="f-paket">Interesse<select id="f-paket"><option>Eigentümer-Paket (1.290 €)</option><option>Presence-Paket (199 € pro Jahr)</option><option>KI-Verwaltungsagent (55 € pro Monat)</option><option>Gästeguide einzeln (24 € pro Monat)</option><option>Musikpaket (149 €)</option><option>Social-Media-KI-Agent</option><option>Weitere Extras</option><option>Noch unsicher</option></select></label>
<label for="f-msg">Ihr Haus<textarea id="f-msg" rows="3" placeholder="Ort, Größe, wie Sie heute vermieten"></textarea></label>
<div><button class="ghost fill" type="submit">Anfrage als E-Mail öffnen</button></div>
<p class="ok" id="f-ok" hidden>Ihr E-Mail-Programm sollte sich jetzt öffnen. Falls nicht, schreiben Sie an hello@staynamic.com.</p>
</form></div></section>
'''

SEO = {'index.html': ('Ferienhaus vermarkten und mehr Direktbuchungen | STAYNAMIC', 'Eigene Landingpage, digitaler Gästeguide per QR-Code, automatische Gästemails und KI-Agent für Ferienhäuser und Ferienwohnungen. Von Vermieter für Vermieter, entstanden auf Usedom.'), 'geschichte.html': ('Von Vermieter für Vermieter: die Geschichte | STAYNAMIC', 'Aus der eigenen Vermietung des Beach House Usedom entstand STAYNAMIC: digitale Gästekommunikation für Ferienhäuser, damit vom Brutto mehr Netto bleibt.'), 'pakete.html': ('Pakete und Preise für Ferienhausvermieter | STAYNAMIC', 'Presence-Paket für 199 € im Jahr, Eigentümer-Paket einmalig 1.290 € mit Gästeguide, Landingpage und 8 automatischen Mails, KI-Agent Verwaltung für 55 € im Monat. Alle Preise netto.'), 'extras.html': ('Gästeguide, KI-Agenten und Musik fürs Ferienhaus | STAYNAMIC', 'Digitaler Gästeguide für 24 € im Monat, auch mit Agentur. KI-Agent Verwaltung, Social-Media-KI-Agent, eigene Songs auf Spotify ab 149 €, Raumduft und Fanartikel-Shop.'), 'fragen.html': ('Häufige Fragen und Kontakt | STAYNAMIC für Ferienhäuser', 'Antworten zu Preisen, Gästeguide, Direktbuchungen, KI-Agent und Vermietung mit Agentur. Kostenloses Erstgespräch mit STAYNAMIC vereinbaren.')}
PAGES = {'index.html': ('STAYNAMIC Boutique-Entwurf', home), 'geschichte.html': ('STAYNAMIC Geschichte', story), 'pakete.html': ('STAYNAMIC Pakete', pakete),
         'extras.html': ('STAYNAMIC Extras', extras), 'fragen.html': ('STAYNAMIC Fragen und Kontakt', fragen)}
for name, (title, body) in PAGES.items():
    (HERE / name).write_text(shell(name, title, body), encoding='utf-8')
print('gebaut:', ', '.join(PAGES))

LLMS = ['# STAYNAMIC by GRENFORD', '',
        '> Digitale Gästekommunikation für private Vermieter von Ferienhäusern und Ferienwohnungen in Deutschland: eigene Landingpage mit Direktbuchung, digitaler Gästeguide per Link und QR-Code, automatische Gästemails, Listing auf STAYNAMIC Booking und KI-Agent Verwaltung. Von Vermieter für Vermieter, entstanden am Beach House Usedom.', '',
        '## Seiten'] + [f'- [{SEO[n][0]}]({n}): {SEO[n][1]}' for n in PAGES] + ['', '## Kurz erklärt'] + [f'- {q} {a}' for q, a in KURZ] + [
        '', '## Referenzen', '- Beach House Usedom: https://www.beachhouseusedom.de/', '- Auszeitfischer, Ferienhaus mit Sauna in Zirchow auf Usedom: https://www.auszeitfischer.de/',
        '', '## Kontakt', '- Kostenloses Erstgespräch: fragen.html#kontakt', '- Alle Preise netto.', '']
(HERE / 'llms.txt').write_text('\n'.join(LLMS), encoding='utf-8')
