"""STAYNAMIC Website (Entwurf 2): erzeugt die Seiten aus einem gemeinsamen Rahmen. Aufruf: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
NAV = [('index.html', 'Start'), ('geschichte.html', 'Geschichte'), ('pakete.html', 'Pakete'), ('extras.html', 'Extras'), ('fragen.html', 'Fragen und Kontakt')]
SEARCH = ('Website-Entwurf für STAYNAMIC by Grenford: digitale Gästekommunikation, Landingpage und Gästeguide für Ferienhausvermieter, '
          'erzählt von einem Vermieter am Beispiel des Beach House Usedom. Unterseiten für Geschichte, Pakete und Preise, Extras sowie Fragen und Kontakt. '
          'Plakatartige Gestaltung in Petrol, Sand und Ocker mit eingefärbten Fotos eines reetgedeckten Ferienhauses und einem runden Stempel.')

STAMP = '''<div class="stamp" aria-hidden="true"><svg viewBox="0 0 200 200"><defs><path id="c" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>
<g class="ring"><text font-family="Poppins,sans-serif" font-size="15.5" font-weight="600" letter-spacing="3.1" fill="currentColor"><textPath href="#c">VON VERMIETER FÜR VERMIETER · USEDOM SEIT 2022 ·</textPath></text></g>
<circle cx="100" cy="100" r="52" fill="currentColor"/><path d="M72 108 L100 84 L128 108 M80 101 V122 H120 V101" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'''

ICON = {
    'mail': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    'car': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 16l1.5-5h11l1.5 5M4 16h16v3H4zM7 19v1M17 19v1"/></svg>',
    'key': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="14" r="4"/><path d="M11 11l8-8M16 6l2 2M14 8l2 2"/></svg>',
    'home': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7M5 10v10h14V10"/></svg>',
    'star': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.8z"/></svg>',
    'back': '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.3-5.6M4 4v4h4"/></svg>',
}


def shell(name, title, body):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == name else ""}>{t}</a>' for h, t in NAV)
    return f'''<title>{title}</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="style.css">
<header><div class="bar">
<a class="brand" href="index.html"><img src="img/logo.png" alt="" width="34" height="34"><span><b>STAYNAMIC</b><small>by Grenford</small></span></a>
<nav class="main" id="nav" aria-label="Hauptnavigation">{nav}</nav>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menü</button>
<a class="btn" href="fragen.html#kontakt">Gespräch vereinbaren</a>
</div></header>
<main>{body}</main>
<footer><div class="wrap">
<div><b>STAYNAMIC by Grenford</b>Digitale Gästekommunikation für Ferienhäuser.<br>Kurfürstendamm 96, 10709 Berlin</div>
<div><b>Seiten</b>{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</div>
<div><b>Kontakt</b><a href="mailto:hello@staynamic.com">hello@staynamic.com</a><a href="https://wa.me/491724259087">WhatsApp +49 172 4259087</a><a href="https://www.instagram.com/staynamic/">Instagram @staynamic</a></div>
<div><b>Rechtliches</b><a href="https://www.staynamic.com/legal#imprint">Impressum</a><a href="https://www.staynamic.com/legal#privacy">Datenschutz</a><a href="https://www.staynamic.com/legal#terms">AGB</a></div>
<p class="copy">© 2026 STAYNAMIC by Grenford · Alle Preise netto zuzüglich gesetzlicher Mehrwertsteuer.</p>
</div></footer>
<script>
{{
  const b = document.querySelector('.menu'), n = document.getElementById('nav');
  b.addEventListener('click', () => {{ const o = b.getAttribute('aria-expanded') !== 'true'; b.setAttribute('aria-expanded', String(o)); n.classList.toggle('open', o); b.textContent = o ? 'Schließen' : 'Menü'; }});
  const g = document.getElementById('grid16');
  if (g) {{
    const k = [...Array(8).fill(['e1', 'Haupt']), ...Array(5).fill(['e2', 'Situativ']), ...Array(3).fill(['e3', 'Individuell'])];
    g.innerHTML = k.map(([c, t], i) => `<div class="env ${{c}}"><b>${{i + 1}}</b><span>${{t}}</span><i><span>DE</span><span>EN</span></i></div>`).join('');
  }}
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


def cta(text='Sprechen wir über Ihr Haus.', en='Let’s talk about your place.'):
    return (f'<section class="band sand"><div class="wrap cta"><h2>{text}<span class="en">{en}</span></h2>'
            '<a class="btn" href="fragen.html#kontakt">Gespräch vereinbaren</a></div></section>')


def sub_poster(img, h1, en, lead, pos='50% 55%'):
    return (f'<section class="poster sub"><div class="duo"><img src="img/{img}" alt="" style="object-position:{pos}"></div>{STAMP}'
            f'<div class="inner"><h1>{h1}<span class="en">{en}</span></h1><p class="lead">{lead}</p></div></section>')


# ---------------------------------------------------------------- Start
STEPS = [('mail', 'Buchung', 'Willkommen mit allem Wichtigen', 'Bestätigung in Ihrem Design, Zahlungsinformationen mit GiroCode, PDF zum Abheften.'),
         ('car', 'Vor der Anreise', 'Vorfreude statt Rückfragen', 'Anreise, Schlüssel, Parken und der Link zum Gästeguide, auf Deutsch oder Englisch.'),
         ('key', 'Ankunft', 'Ein QR-Code, alles drin', 'Der Gästeguide öffnet sich im Browser: WLAN, Hausregeln, Sauna, Tipps für die Umgebung.'),
         ('home', 'Aufenthalt', 'Fragen beantwortet, bevor sie kommen', 'Wenn etwas Besonderes ansteht, geht die passende situationsabhängige Mail raus.'),
         ('star', 'Abreise', 'Ein Danke mit Stil', 'Check-out-Hinweise, ein persönlicher Gruß und die Bitte um eine Bewertung.'),
         ('back', 'Danach', 'Wiederkommen, direkt', 'Ihre Landingpage und die STAYNAMIC-Kanäle halten Ihr Haus im Gedächtnis, ohne Plattform dazwischen.')]

QUEST = [('Wie oft am Tag tippen Sie das WLAN-Passwort ab?', 'Im <b>Gästeguide</b> steht es mit Hausregeln, Check-out und Ihren Lieblingsadressen. Gäste öffnen ihn per QR-Code, ohne App.'),
         ('Wer erinnert an die Restzahlung?', 'Das Eigentümer-Paket richtet <b>Zahlungsinformationen mit GiroCode</b> und die Mails dazu ein. Einmal aufgesetzt, läuft es automatisch.'),
         ('Wann haben Sie zuletzt von Gästen des letzten Sommers gehört?', 'Mit <b>eigener Landingpage</b>, Buchungsseite und wöchentlicher Platzierung auf den STAYNAMIC-Kanälen bleibt Ihr Haus sichtbar.'),
         ('Wirkt Ihr Haus online so gut wie vor Ort?', 'Ein <b>Corporate Design</b> für Website, Guide, Mails und PDFs, auf Deutsch und Englisch. So wie ein Boutique-Hotel auftritt.')]

home = f'''
<section class="poster"><div class="duo"><img src="img/beach-house-aussen.webp" alt="" style="object-position:50% 62%"></div>{STAMP}
<div class="inner">
<h1>Gastgeber sein wie ein Boutique-Hotel.<span class="en">Hosting like a boutique hotel.</span></h1>
<p class="lead">STAYNAMIC ist die digitale Gästekommunikation für Ferienhäuser: Landingpage, Gästeguide und bis zu 16 Mails in Ihrem Design. Entwickelt von einem Vermieter, erprobt am Beach House Usedom. Damit vom Brutto mehr Netto bleibt.</p>
<div class="acts"><a class="btn" href="pakete.html">Pakete und Preise</a><a class="btn line" href="geschichte.html">Die Geschichte</a></div>
</div></section>

<section class="band"><div class="wrap">
<h2>Vier Fragen, die jeder Vermieter kennt.<span class="en">Four questions every host knows.</span></h2>
<div class="qa">{''.join(f'<article><h3>{q}</h3><p>{a}</p></article>' for q, a in QUEST)}</div>
</div></section>

<section class="band petrol"><div class="wrap">
<h2>Die Reise Ihres Gastes, begleitet.<span class="en">Your guest’s journey, looked after.</span></h2>
<p class="lead">Von der Buchung bis zur nächsten Buchung: An jeder Station meldet sich Ihr Haus, in Ihrem Ton und Ihrem Design.</p>
<ol class="route">{''.join(f'<li><span class="pin">{ICON[i]}</span><b>{w}</b><h3>{h}</h3><p>{t}</p></li>' for i, w, h, t in STEPS)}</ol>
</div></section>

<section class="band"><div class="wrap split">
<div class="frame"><img src="img/marco-kaimann.webp" alt="Porträt Marco Kaimann" loading="lazy"><span class="note">Vermieter seit 2022</span></div>
<div><h2>Von Vermieter für Vermieter.<span class="en">By a host, for hosts.</span></h2>
<blockquote><p>„Ich habe das Beach House Usedom selbst vermietet und mit einer Agentur gearbeitet. STAYNAMIC ist das, was ich mir in beiden Phasen gewünscht hätte.“</p></blockquote>
<p class="sign">Marco Kaimann<span>Gründer von STAYNAMIC und GRENFORD</span></p>
<p style="margin-top:28px"><a class="btn line" href="geschichte.html">Ganze Geschichte lesen</a></p></div>
</div></section>

<section class="band sand"><div class="wrap split rev">
<div class="frame wide"><img src="img/beach-house-wohnen.webp" alt="Wohnzimmer mit Kaminofen im Beach House Usedom" loading="lazy"></div>
<div><h2>Zwei Pakete. Klare Preise.<span class="en">Two packages. Clear pricing.</span></h2>
<p class="lead"><b>Presence-Paket</b> für 299 € netto im Jahr: Landingpage, Gästeguide, Buchungsseite und Social-Media-Platzierung.</p>
<p class="lead"><b>Eigentümer-Paket</b> für 1.290 € netto einmalig: die komplette Gästekommunikation, Presence-Paket inklusive.</p>
<p style="margin-top:28px"><a class="btn" href="pakete.html">Pakete vergleichen</a></p></div>
</div></section>
''' + cta()

# ---------------------------------------------------------------- Geschichte
story = sub_poster('beach-house-garten.webp', 'Aus dem eigenen Ferienhaus entstanden.', 'Born in our own holiday home.',
                   'STAYNAMIC kommt nicht aus einer Agentur und nicht aus dem Silicon Valley, sondern von der Terrasse des Beach House Usedom.') + '''
<section class="band"><div class="wrap split">
<div class="frame"><img src="img/marco-kaimann.webp" alt="Porträt Marco Kaimann" loading="lazy"><span class="note">Beach House Usedom</span></div>
<div><h2>Marco Kaimann<span class="en">Founder, host since 2022</span></h2>
<blockquote>
<p>„Seit 2022 vermiete ich das Beach House Usedom. Am Anfang alles selbst: Anfragen am Abend, Fragen nach WLAN und Sauna, die Zahlungsinformationen, die Mail vor der Anreise und die danach.</p>
<p>Danach kam die Erfahrung mit einer Vermietungsagentur. Ich habe gesehen, was professionelle Abläufe bringen, und auch, was am Ende beim Eigentümer ankommt.</p>
<p>Aus beidem habe ich STAYNAMIC entwickelt. Mein Ziel: Vermieter sollen mehr Netto vom Brutto behalten und ihr Haus so professionell führen wie ein Boutique-Hotel. Alles, was wir anbieten, läuft zuerst bei uns auf Usedom.“</p>
</blockquote>
<p class="sign">Marco Kaimann<span>Gründer von STAYNAMIC und GRENFORD</span></p></div>
</div></section>

<section class="band sand"><div class="wrap">
<h2>Drei Stationen, ein Ergebnis.<span class="en">Three stages, one result.</span></h2>
<div class="years">
<article><b>2022</b><h3>Selbst vermieten</h3><p>Jede Anfrage, jede Mail, jede Rückfrage selbst. Man lernt, was Gäste wirklich wissen wollen und wann.</p></article>
<article><b>Agentur</b><h3>Professionell, aber teuer</h3><p>Saubere Abläufe und weniger Arbeit. Gleichzeitig wird deutlich, wie viel vom Umsatz unterwegs bleibt.</p></article>
<article><b>Heute</b><h3>STAYNAMIC</h3><p>Die Abläufe einer Agentur, das Design eines Boutique-Hotels und die Nähe eines privaten Gastgebers. Für Ihr Haus eingerichtet.</p></article>
</div>
<div class="gallery">
<img class="big" src="img/beach-house-terrasse.webp" alt="Terrasse mit Grill im Beach House Usedom" loading="lazy">
<img src="img/beach-house-kueche.webp" alt="Küche mit Essplatz" loading="lazy">
<img src="img/beach-house-sauna.webp" alt="Sauna" loading="lazy">
<img src="img/beach-house-schlafen.webp" alt="Schlafzimmer unter dem Reetdach" loading="lazy">
<img src="img/beach-house-bad.webp" alt="Bad mit Dusche und Infrarotkabine" loading="lazy">
</div>
</div></section>
''' + cta('Ihr Haus kann das auch.', 'Your place can do this too.')

# ---------------------------------------------------------------- Pakete
TICKS_P = ['Personalisierte eigene Landingpage', 'Personalisierter Gästeguide, per Link und QR-Code, ohne App', 'Platzierung auf der STAYNAMIC-Buchungsseite',
           'Kostenlose wöchentliche Platzierung auf den STAYNAMIC-Kanälen bei Instagram und Facebook']
TICKS_E = ['8 standardisierte Hauptmailings', '5 situationsabhängige Mailings', 'Bis zu 3 individuelle Zusatzmailings', 'Individuelles Corporate Design',
           'Deutsche und englische Sprachversionen', 'Personalisierte PDF-Vorlagen', 'GiroCodes und Zahlungsinformationen',
           'Einrichtung der technisch verfügbaren Versandautomatisierungen', 'Testversand und Qualitätskontrolle']
ul = lambda xs: '<ul class="ticks">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
pakete = sub_poster('beach-house-kueche.webp', 'Zwei Pakete. Klare Preise.', 'Two packages. Clear pricing.',
                    'Starten Sie mit dem Presence-Paket oder richten Sie mit dem Eigentümer-Paket gleich die komplette Gästekommunikation ein.') + f'''
<section class="band"><div class="wrap">
<div class="pk">
<article class="pkg"><span class="kind">Presence-Paket</span><h3>Sichtbar werden</h3>
<div class="price"><b>299 €</b><span>netto pro Jahr</span></div><p class="psub">Ihr Haus mit eigenem Auftritt, auch ohne Plattform gut zu finden.</p>
{ul(TICKS_P)}<div class="end"><a class="btn line" href="fragen.html#kontakt">Presence-Paket anfragen</a></div></article>
<article class="pkg main"><span class="seal"><span><b>inkl.</b>Presence-Paket</span></span><span class="kind">Eigentümer-Paket · STAYNAMIC™ Digitale Gästekommunikation</span><h3>Professionell vermieten</h3>
<div class="price"><b>1.290 €</b><span>netto, einmalige Einrichtung</span></div><p class="psub">Die komplette Gästekommunikation in Ihrem Design, eingerichtet und getestet.</p>
{ul(TICKS_E)}
<p class="incl">Insgesamt bis zu 16 Mailvorlagen beziehungsweise 32 Sprachfassungen pro Eigentümer. Das Presence-Paket (299 € pro Jahr) ist enthalten.</p>
<div class="end"><a class="btn" href="fragen.html#kontakt">Eigentümer-Paket anfragen</a></div></article>
</div>
<p class="small">Alle Preise netto zuzüglich gesetzlicher Mehrwertsteuer. Musikpaket, Shopify-Kanal und weitere <a href="extras.html">Extras</a> werden gesondert berechnet.</p>
</div></section>

<section class="band sand"><div class="wrap split">
<div><div class="grid16" id="grid16" aria-hidden="true"></div>
<div class="legend"><span style="--c:#14253d">8 Hauptmailings</span><span style="--c:#17707a">5 situationsabhängig</span><span style="--c:#c08a45">bis zu 3 individuell</span></div></div>
<div><h2>Jede Mail in Ihrem Design.<span class="en">Every email in your design.</span></h2>
<p class="lead">Bis zu 16 Vorlagen, jede auf Deutsch und Englisch, mit passenden PDF-Vorlagen und GiroCode für die Zahlung. Vor dem Start testen wir jeden Versand.</p>
<div class="figs"><div><b>16</b><span>Mailvorlagen</span></div><div><b>32</b><span>Sprachfassungen</span></div><div><b>1</b><span>Design für alles</span></div></div></div>
</div></section>

<section class="band"><div class="wrap">
<h2>So kommen Sie zu STAYNAMIC.<span class="en">How to get started.</span></h2>
<div class="years">
<article><b>1</b><h3>Kennenlernen und Briefing</h3><p>Ein kurzes Gespräch über Ihr Haus und Ihre Gäste. Danach schicken Sie Texte, Fotos, Hausinfos und Zahlungsdaten.</p></article>
<article><b>2</b><h3>Aufbau</h3><p>Wir gestalten Design, Landingpage, Gästeguide, Mails und PDF-Vorlagen in Deutsch und Englisch.</p></article>
<article><b>3</b><h3>Test und Start</h3><p>Testversand, Qualitätskontrolle und Einrichtung der Automatisierungen. Dann geht Ihr Haus live.</p></article>
</div></div></section>
''' + cta()

# ---------------------------------------------------------------- Extras
REC = [('cover-beach-house.webp', 'Beach House Usedom', 'Usedom · Café-del-Mar-Klänge, zweisprachiger Chill-out', 'https://open.spotify.com/album/4RYQLf4hKyIb2YFUxJtMKW'),
       ('cover-chalet-kuhhaut.webp', 'Chalet Kuhhaut', 'Neukirchen, Österreich · Après-Ski und Alpenrock', 'https://open.spotify.com/album/309UGipz7IA9w77CKfSxU5'),
       ('cover-villa-tibu.webp', 'Villa Tibu', 'Lombok, Indonesien · Melodien, Meer und Naturklänge', 'https://open.spotify.com/album/46dhSmm7u4ubaSesAl2xQ1')]
extras = sub_poster('beach-house-sauna.webp', 'Ihr Haus mit allen Sinnen.', 'Your place, for all the senses.',
                    'Ergänzungen zu den Paketen, die Ihre Marke hörbar, sichtbar und greifbar machen. Preise auf Anfrage.') + f'''
<section class="band petrol"><div class="wrap">
<h2>Das Musikpaket: Ihr Haus hat ein Album.<span class="en">The music package: your place gets an album.</span></h2>
<p class="lead">Professionell produzierte Musik, komponiert für den Charakter Ihres Hauses und veröffentlicht auf Spotify, Apple Music und YouTube. Den Meerblick kann man nicht einpacken, die Musik schon.</p>
<div class="records">{''.join(f'<a class="rec" href="{u}"><div class="disc"><span class="vinyl"></span><img src="img/{i}" alt="Albumcover {t}" loading="lazy"></div><h3>{t}</h3><p>{d}</p><span>Auf Spotify anhören ↗</span></a>' for i, t, d, u in REC)}</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Weitere Extras.<span class="en">More add-ons.</span></h2>
<div class="xl">
<article class="x"><h3>Shopify-Kanal</h3><p>Verbinden Sie einen eigenen Shopify-Shop mit Landingpage und Gästeguide, etwa für Gutscheine, Zusatzleistungen oder Produkte aus Ihrem Haus.</p><span class="tag">Gegen Aufpreis</span></article>
<article class="x"><h3>Zusätzliche Features</h3><p>Weitere Kacheln im Gästeguide, eigene Subdomains oder Ihre eigene Domain, direkt verbunden mit Landingpage und Gästeguide.</p><span class="tag">Auf Anfrage</span></article>
<article class="x"><h3>Signature Scent</h3><p>Ein Raumduft für Ihr Haus, entwickelt mit einem spezialisierten Parfüm-Atelier. Gäste verbinden ihn mit ihrem Aufenthalt.</p><span class="tag soon">Bald verfügbar</span></article>
<article class="x"><h3>Merchandise</h3><p>Caps, Handtücher und Duftkerzen in Ihrem Design: ein Stück Ihres Ortes zum Mitnehmen.</p><span class="tag soon">Bald verfügbar</span></article>
</div></div></section>
''' + cta()

# ---------------------------------------------------------------- Fragen und Kontakt
FAQ = [('Was kostet STAYNAMIC?', 'Das Presence-Paket kostet 299 € netto pro Jahr. Das Eigentümer-Paket kostet einmalig 1.290 € netto für die Einrichtung der kompletten Gästekommunikation; das Presence-Paket ist enthalten. Musikpaket, Shopify-Kanal und weitere Extras kommen gesondert dazu.'),
       ('Was ist der Unterschied zwischen den Paketen?', 'Das Presence-Paket macht Ihr Haus sichtbar: Landingpage, Gästeguide, Buchungsseite und Social-Media-Platzierung. Das Eigentümer-Paket richtet zusätzlich bis zu 16 Mailvorlagen in Deutsch und Englisch ein, mit Corporate Design, PDF-Vorlagen, GiroCodes und Versandautomatisierung.'),
       ('Welche Mails sind enthalten?', '8 standardisierte Hauptmailings, 5 situationsabhängige Mailings und bis zu 3 individuelle Zusatzmailings, also bis zu 16 Vorlagen oder 32 Sprachfassungen pro Eigentümer. Welche Automatisierungen eingerichtet werden, hängt davon ab, was Ihr Buchungssystem technisch erlaubt.'),
       ('Müssen meine Gäste eine App installieren?', 'Nein. Landingpage und Gästeguide laufen im Browser. Gäste öffnen den Guide per Link oder QR-Code, auf jedem Gerät.'),
       ('Muss ich Airbnb oder Booking.com verlassen?', 'Nein. STAYNAMIC ergänzt die Plattformen. Ziel ist, dass mehr Gäste direkt bei Ihnen anfragen und wiederkommen.'),
       ('Kann ich meine eigene Domain nutzen?', 'Ja, als Zusatz-Feature. Ihre Domain wird direkt mit Landingpage und Gästeguide verbunden.'),
       ('Wer steckt hinter STAYNAMIC?', 'Marco Kaimann, Vermieter des Beach House Usedom seit 2022 und Gründer von GRENFORD. STAYNAMIC ist eine Marke von GRENFORD mit Sitz in Berlin.')]
fragen = sub_poster('beach-house-schlafen.webp', 'Fragen und Kontakt.', 'Questions and contact.',
                    'Die häufigsten Fragen, kurz beantwortet. Und wenn Ihre fehlt: Ein Vermieter antwortet Ihnen in der Regel innerhalb von 24 Stunden.') + f'''
<section class="band"><div class="wrap faq">
<div><h2>Häufige Fragen<span class="en">FAQ</span></h2></div>
<div>{''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ))}</div>
</div></section>
<section class="band petrol contact" id="kontakt"><div class="wrap">
<div><h2>Sprechen wir über Ihr Haus.<span class="en">Let’s talk about your place.</span></h2>
<p class="lead">Kostenlos, rund 15 Minuten und ohne Verkaufsdruck.</p>
<div class="ways"><a href="mailto:hello@staynamic.com">E-Mail<span>hello@staynamic.com</span></a><a href="https://wa.me/491724259087">WhatsApp<span>+49 172 4259087</span></a><a href="https://www.instagram.com/staynamic/">Instagram<span>@staynamic</span></a><div>Adresse<span>Kurfürstendamm 96, 10709 Berlin</span></div></div></div>
<form id="f" novalidate>
<label for="f-name">Name<input id="f-name" autocomplete="name" required></label>
<label for="f-mail">E-Mail<input id="f-mail" type="email" autocomplete="email" required></label>
<label for="f-paket">Interesse<select id="f-paket"><option>Eigentümer-Paket (1.290 €)</option><option>Presence-Paket (299 € pro Jahr)</option><option>Extras</option><option>Noch unsicher</option></select></label>
<label for="f-msg">Ihr Haus<textarea id="f-msg" rows="4" placeholder="Ort, Größe, wie Sie heute vermieten"></textarea></label>
<button class="btn" type="submit">Anfrage als E-Mail öffnen</button>
<p class="ok" id="f-ok" hidden>Ihr E-Mail-Programm sollte sich jetzt öffnen. Falls nicht, schreiben Sie an hello@staynamic.com.</p>
</form></div></section>
'''

PAGES = {'index.html': ('STAYNAMIC Website neu', home), 'geschichte.html': ('STAYNAMIC Geschichte', story), 'pakete.html': ('STAYNAMIC Pakete', pakete),
         'extras.html': ('STAYNAMIC Extras', extras), 'fragen.html': ('STAYNAMIC Fragen und Kontakt', fragen)}
for name, (title, body) in PAGES.items():
    html = shell(name, title, body)
    if name != 'index.html':
        html = '<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' + html.replace('<header>', '</head><body><header>', 1) + '</body></html>'
    (HERE / name).write_text(html, encoding='utf-8')
print('gebaut:', ', '.join(PAGES))
