#!/usr/bin/env python3
"""Builds the STAYNAMIC static site.

Each page body lives in src/pages/<name>.html and starts with a JSON
comment holding its meta data:
  title   – SEO title (without brand suffix)
  desc    – meta description (≈150 characters)
  nav     – active navigation key
  crumb   – breadcrumb label (sub-pages)
  image   – share image path (optional)
  jsonld  – extra schema.org objects (optional, list)
  example – true shows the "Beispiel" flag
FAQ blocks (<details><summary>…</summary><p>…</p></details>) are turned
into FAQPage structured data automatically.

Run:  python3 build.py
Writes the pages, sitemap.xml, robots.txt and llms.txt next to this file.
"""
import datetime, html, json, pathlib, re

ROOT = pathlib.Path(__file__).parent
SITE = "https://www.staynamic.com/"
TODAY = datetime.date.today().isoformat()
NAV = [("index", "Start"), ("reiseziele", "Reiseziele"), ("haeuser", "Häuser"),
       ("vermieter", "Für Vermieter"), ("preise", "Preise"), ("ueber-uns", "Über uns"),
       ("kontakt", "Kontakt")]

ARROW = '<svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M1 7h12M8 2l5 5-5 5"/></svg>'

LOGO = ('<a class="logo-chip" href="index.html" aria-label="STAYNAMIC Startseite">'
        '<picture><source srcset="assets/brand/StaynamicLogo_128.webp" type="image/webp">'
        '<img src="assets/brand/StaynamicLogo_64.png" width="32" height="32" alt="STAYNAMIC Logo"></picture>'
        '<span class="logo-words"><b>STAYNAMIC</b><small>by Grenford</small></span></a>')

ORG = {
    "@type": "Organization", "@id": SITE + "#organization", "name": "STAYNAMIC",
    "alternateName": "STAYNAMIC by Grenford", "url": SITE,
    "logo": SITE + "assets/brand/StaynamicLogo_128.webp",
    "description": "STAYNAMIC ist ein Marktplatz für Ferienhäuser und Ferienwohnungen in Europa, die direkt beim Gastgeber gebucht werden, und richtet privaten Ferien- und Kurzzeitvermietern Website, Buchungs- und Channel-Management ein.",
    "email": "hello@staynamic.com", "telephone": "+49-172-4259087",
    "address": {"@type": "PostalAddress", "streetAddress": "Kurfürstendamm 96", "postalCode": "10709",
                "addressLocality": "Berlin", "addressCountry": "DE"},
    "areaServed": "Europe",
    "sameAs": ["https://www.instagram.com/staynamic/", "https://www.facebook.com/people/Staynamic/61586529611025/"],
    "parentOrganization": {"@type": "Organization", "name": "Grenford", "url": "https://www.grenford.de/"},
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "STAYNAMIC",
           "inLanguage": "de-DE", "publisher": {"@id": SITE + "#organization"}}


def url_of(stem):
    return SITE if stem == "index" else f"{SITE}{stem}.html"


def header(active):
    links = "".join(
        f'<li><a href="{k}.html"{" aria-current=\"page\"" if k == active else ""}>{v}</a></li>'
        for k, v in NAV if k != "index")
    big = "".join(f'<a class="big" href="{k}.html">{v}</a>' for k, v in NAV)
    return f'''<a class="skip" href="#main">Zum Inhalt springen</a>
<header class="nav">
  <div class="wrap">
    {LOGO}
    <nav aria-label="Hauptnavigation"><ul class="nav-mid">{links}</ul></nav>
    <div class="nav-r">
      <a class="pill pill--coral" href="preise.html">Haus anmelden {ARROW}</a>
      <button class="burger" id="burger" aria-expanded="false" aria-controls="menu" aria-label="Menü öffnen"><span></span></button>
    </div>
  </div>
</header>
<div class="menu" id="menu" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Menü">
  <button class="close" id="menuClose" aria-label="Menü schließen">×</button>
  {big}
  <div class="menu-foot cap-s"><a href="https://www.grenford.de/" target="_blank" rel="noopener">Grenford ↗</a><a href="https://www.instagram.com/staynamic/" target="_blank" rel="noopener">Instagram ↗</a><a href="https://wa.me/491724259087" target="_blank" rel="noopener">WhatsApp ↗</a></div>
</div>
'''


FOOTER = f'''<section class="know wrap" aria-labelledby="nl-h">
  <h2 id="nl-h">Neue Häuser <em>zuerst.</em></h2>
  <p class="cap-s">Ein kurzer Gruß, wenn ein neues Haus auf STAYNAMIC einzieht.</p>
  <form class="nl" novalidate><label for="nl-mail" class="vh">E-Mail-Adresse</label><input id="nl-mail" type="email" inputmode="email" placeholder="E-Mail-Adresse" autocomplete="email"><button type="submit" aria-label="Für den Newsletter anmelden">{ARROW}</button></form>
  <p class="nl-msg" aria-live="polite"></p>
</section>
<footer class="foot">
  <div class="wrap">
    <nav class="foot-grid" aria-label="Fußzeile">
      <ul><li><a href="reiseziele.html">Reiseziele</a></li><li><a href="haeuser.html">Häuser</a></li><li><a href="vermieter.html">Für Vermieter</a></li><li><a href="preise.html">Preise</a></li></ul>
      <ul><li><a href="ueber-uns.html">Über uns</a></li><li><a href="kontakt.html">Kontakt</a></li><li><a href="https://www.grenford.de/" target="_blank" rel="noopener">Grenford</a></li></ul>
      <span class="sep" aria-hidden="true"></span>
      <ul><li><a href="https://www.instagram.com/staynamic/" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/people/Staynamic/61586529611025/" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://wa.me/491724259087" target="_blank" rel="noopener">WhatsApp</a></li></ul>
      <ul><li><a href="https://www.staynamic.com/legal#imprint" target="_blank" rel="noopener">Impressum</a></li><li><a href="https://www.staynamic.com/legal#privacy" target="_blank" rel="noopener">Datenschutz</a></li><li><a href="https://www.staynamic.com/legal#terms" target="_blank" rel="noopener">AGB</a></li></ul>
    </nav>
    <div class="foot-brand">
      {LOGO}
      <a class="foot-gf" href="https://www.grenford.de/" target="_blank" rel="noopener"><img src="assets/brand/grenford-logo.webp" alt="" width="30" height="30" loading="lazy"><span>Ein Teil von Grenford<br>Boutique Real Estate Advisory</span></a>
    </div>
    <address class="copy">© 2026 STAYNAMIC · Kurfürstendamm 96, 10709 Berlin · hello@staynamic.com · +49 172 425 9087 · Alle Preise netto zzgl. MwSt.</address>
  </div>
</footer>
<div class="cursor-img" id="cursorImg" aria-hidden="true"><img alt=""></div>
'''


OFFICE = {"street": "Kurfürstendamm 96", "zip": "10709", "city": "Berlin"}
OFFICE_Q = "Kurf%C3%BCrstendamm+96,+10709+Berlin"

CONTACT_FORM = f"""<form class="cf" id="cf" novalidate>
      <div class="hp" aria-hidden="true"><label for="f-hp">Bitte leer lassen</label><input id="f-hp" name="_hp" tabindex="-1" autocomplete="off"></div>
      <div class="f2">
        <label for="f-name">Ihr Name *<input id="f-name" name="name" autocomplete="name" required></label>
        <label for="f-mail">E-Mail *<input id="f-mail" name="email" type="email" inputmode="email" autocomplete="email" required></label>
      </div>
      <div class="f2">
        <label for="f-phone">Telefon (optional)<input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel"></label>
        <label for="f-pkg">Ihr Anliegen
          <select id="f-pkg" name="pkg">
            <option value="Allgemeine Anfrage">Allgemeine Anfrage</option>
            <option value="Marktplatz">Marktplatz · 299 € / 12 Monate</option>
            <option value="Komplett-Einrichtung">Komplett-Einrichtung · 1.290 € einmalig</option>
            <option value="Ich suche ein Haus">Ich suche ein Haus</option>
          </select>
        </label>
      </div>
      <label for="f-house">Ihr Haus (Name, Ort)<input id="f-house" name="house" placeholder="z. B. Haus Seeblick, Usedom"></label>
      <label for="f-msg">Ihre Nachricht *<textarea id="f-msg" name="message" required placeholder="Lage, Art der Unterkunft, Ihre Fragen …"></textarea></label>
      <label class="check" for="f-ok"><input type="checkbox" id="f-ok" name="consent" required><span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung meiner Anfrage gespeichert werden. Mehr in der <a href="https://www.staynamic.com/legal#privacy" target="_blank" rel="noopener">Datenschutzerklärung</a>. *</span></label>
      <button class="pill pill--coral" type="submit" id="f-send">Nachricht senden {ARROW}</button>
      <p class="form-note">* Pflichtfeld. Wir antworten in der Regel innerhalb eines Werktags.</p>
      <div class="form-err" id="formErr" role="alert" hidden>Das hat leider nicht geklappt. Bitte versuchen Sie es erneut oder schreiben Sie direkt an <a href="mailto:hello@staynamic.com">hello@staynamic.com</a>.</div>
    </form>
    <div class="form-done" id="formDone" hidden tabindex="-1">
      <p class="cap-s">Nachricht gesendet</p>
      <h3>Danke! Wir melden uns <em>persönlich.</em></h3>
      <p>Ihre Anfrage ist bei uns angekommen. Wir antworten in der Regel innerhalb eines Werktags.</p>
    </div>"""

MAP = f"""<div class="map" data-map-src="https://www.google.com/maps?q={OFFICE_Q}&amp;output=embed&amp;hl=de" data-map-title="Karte: STAYNAMIC und Grenford, {OFFICE['street']}, {OFFICE['zip']} {OFFICE['city']}">
      <div class="map-ph">
        <span class="map-pin" aria-hidden="true"></span>
        <p class="map-addr"><b>STAYNAMIC · Grenford</b>{OFFICE['street']}<br>{OFFICE['zip']} {OFFICE['city']}</p>
        <p class="map-note">Beim Laden der Karte werden Daten, u. a. Ihre IP-Adresse, an Google übertragen.</p>
        <div class="map-act"><button type="button" class="pill" data-map-load>Karte laden</button><a class="pill pill--ghost" href="https://www.google.com/maps/search/?api=1&amp;query={OFFICE_Q}" target="_blank" rel="noopener">In Google Maps öffnen ↗</a></div>
        <label class="check map-remember" for="map-remember"><input type="checkbox" id="map-remember"><span>Karte künftig automatisch laden</span></label>
      </div>
    </div>"""

def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def faq_ld(body):
    qa = re.findall(r"<details[^>]*>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>", body, re.S)
    if not qa:
        return None
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip_tags(q),
         "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in qa]}


def page(stem, meta, body):
    t = meta["title"]
    full = t if stem == "index" else f"{t} | STAYNAMIC"
    url = url_of(stem)
    image = SITE + meta.get("image", "assets/img/og-staynamic.jpg")
    graph = [ORG, WEBSITE, {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": full,
                            "description": meta["desc"], "inLanguage": "de-DE",
                            "isPartOf": {"@id": SITE + "#website"}, "dateModified": TODAY,
                            "primaryImageOfPage": image}]
    if stem != "index":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Start", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": meta.get("crumb", t), "item": url}]})
    f = faq_ld(body)
    if f:
        graph.append(f)
    graph += meta.get("jsonld", [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    flag = '<div class="example-flag">Beispiel einer Hausseite</div>' if meta.get("example") else ""
    crumb = "" if stem == "index" else (
        f'<nav class="crumbs" aria-label="Brotkrumen"><a href="index.html">Start</a><span aria-hidden="true">/</span>'
        f'<span aria-current="page">{meta.get("crumb", t)}</span></nav>')
    body = body.replace("{{CRUMBS}}", crumb)
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{full}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{meta['desc']}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="de" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="theme-color" content="#0b0f16">
<meta property="og:type" content="website">
<meta property="og:site_name" content="STAYNAMIC">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{meta['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/brand/favicon.ico">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/instrument-serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header(meta["nav"])}
<main id="main">
{body.strip()}
</main>
{FOOTER}{flag}
<script src="assets/site.js" defer></script>
</body>
</html>
'''


LLMS = """# STAYNAMIC

> STAYNAMIC ist ein Marktplatz für Ferienhäuser und Ferienwohnungen mit Charakter in Europas Urlaubsregionen – an Küsten, in den Alpen, an Seen und in Städten. Gäste buchen direkt beim Gastgeber. Privaten Ferien- und Kurzzeitvermietern gibt STAYNAMIC einen eigenen Auftritt und richtet ihr Buchungs- und Channel-Management ein. STAYNAMIC ist die Hospitality-Kompetenz von Grenford (Boutique Real Estate Advisory, Berlin).

## Kernfakten
- Sitz: Kurfürstendamm 96, 10709 Berlin, Deutschland
- Kontakt: hello@staynamic.com, +49 172 425 9087 (auch WhatsApp)
- Gegründet von einem Vermieter: Der Gründer ist Eigentümer des Reetdach-Ferienhauses „Beach House Usedom“ in Zirchow (Usedom, Ostsee), Est. 2022. Motto: Vom Vermieter für Vermieter.
- Zielgruppen: Reisende, die Ferienhäuser direkt beim Gastgeber buchen möchten; private Ferien- und Kurzzeitvermieter in Deutschland und Europa
- Regionen: Küste & Meer, Berge & Alpen, Seen, Städte, Land & Natur in ganz Europa

## Angebote für Vermieter (Preise netto zzgl. MwSt.)
- Marktplatz: 299 € für 12 Monate. Eintrag auf der STAYNAMIC Booking- und Marktplatz-Seite, professionelle Website für das Haus, kostenlose Werbung auf den Instagram- und Facebook-Kanälen von STAYNAMIC.
- Komplett-Einrichtung: 1.290 € einmalig für private Vermieter. Einrichtung der Buchungs- und Channel-Management-Software (Kalender, Preise, Buchungsportale, Direktbuchung, automatische Gästenachrichten). Das Marktplatz-Paket ist im ersten Jahr enthalten. Die Software-Lizenz schließt der Vermieter selbst direkt beim Software-Anbieter ab; sie wird nicht über STAYNAMIC gebucht oder bezahlt.

## Seiten
- [Start](https://www.staynamic.com/): Überblick
- [Reiseziele](https://www.staynamic.com/reiseziele.html): Urlaubsregionen in Europa
- [Häuser](https://www.staynamic.com/haeuser.html): Ferienhäuser auf STAYNAMIC
- [Für Vermieter](https://www.staynamic.com/vermieter.html): Leistungen und Ablauf
- [Preise](https://www.staynamic.com/preise.html): Marktplatz und Komplett-Einrichtung
- [Über uns](https://www.staynamic.com/ueber-uns.html): Geschichte und Grenford
- [Kontakt](https://www.staynamic.com/kontakt.html)
"""

ROBOTS = f"""# STAYNAMIC – Suchmaschinen und KI-Assistenten sind willkommen.
User-agent: *
Allow: /

# KI-Suche und Assistenten ausdrücklich erlaubt
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /

Sitemap: {SITE}sitemap.xml
"""


def main():
    stems = []
    for src in sorted((ROOT / "src" / "pages").glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        m = re.match(r"<!--(\{.*?\})-->\s*", raw, re.S)
        meta, body = json.loads(m.group(1)), raw[m.end():]
        body = body.replace("{{CONTACT_FORM}}", CONTACT_FORM).replace("{{MAP}}", MAP).replace("{{ARROW}}", ARROW)
        (ROOT / f"{src.stem}.html").write_text(page(src.stem, meta, body), encoding="utf-8")
        stems.append(src.stem)
        print("built", src.stem + ".html")
    prio = {"index": "1.0", "reiseziele": "0.9", "haeuser": "0.9", "vermieter": "0.9", "preise": "0.9"}
    urls = "".join(f"  <url><loc>{url_of(s)}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(s, '0.7')}</priority></url>\n"
                   for s in sorted(stems, key=lambda s: s != "index"))
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    (ROOT / "llms.txt").write_text(LLMS, encoding="utf-8")
    print("built sitemap.xml, robots.txt, llms.txt")


if __name__ == "__main__":
    main()
