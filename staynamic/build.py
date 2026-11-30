#!/usr/bin/env python3
"""Builds the STAYNAMIC static site.

Each page body lives in src/pages/<name>.html and starts with a JSON
comment holding its meta data, e.g.
<!--{"title": "Häuser", "desc": "...", "nav": "haeuser"}-->
Run:  python3 build.py   → writes <name>.html next to this file.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).parent
NAV = [("index", "Start"), ("haeuser", "Häuser"), ("vermieter", "Für Vermieter"),
       ("preise", "Preise"), ("ueber-uns", "Über uns"), ("kontakt", "Kontakt")]

ARROW = '<svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 7h12M8 2l5 5-5 5"/></svg>'

LOGO = ('<a class="logo-chip" href="index.html" aria-label="STAYNAMIC Startseite">'
        '<picture><source srcset="assets/brand/StaynamicLogo_128.webp" type="image/webp">'
        '<img src="assets/brand/StaynamicLogo_64.png" width="32" height="32" alt="STAYNAMIC Logo"></picture>'
        '<span class="logo-words"><b>STAYNAMIC</b><small>by Grenford</small></span></a>')


def header(active):
    links = "".join(
        f'<li><a href="{k}.html"{" aria-current=\"page\"" if k == active else ""}>{v}</a></li>'
        for k, v in NAV if k != "index")
    big = "".join(f'<a class="big" href="{k}.html">{v}</a>' for k, v in NAV)
    return f'''<header class="nav">
  <div class="wrap">
    {LOGO}
    <ul class="nav-mid">{links}</ul>
    <div class="nav-r">
      <a class="pill pill--coral" href="preise.html">Haus anmelden {ARROW}</a>
      <button class="burger" id="burger" aria-expanded="false" aria-controls="menu" aria-label="Menü öffnen"><span></span></button>
    </div>
  </div>
</header>
<div class="menu" id="menu" aria-hidden="true" role="dialog" aria-label="Menü">
  <button class="close" id="menuClose" aria-label="Menü schließen">×</button>
  {big}
  <div class="menu-foot cap-s"><a href="https://www.grenford.de/" target="_blank" rel="noopener">Grenford ↗</a><a href="https://www.instagram.com/staynamic/" target="_blank" rel="noopener">Instagram ↗</a><a href="https://wa.me/491724259087" target="_blank" rel="noopener">WhatsApp ↗</a></div>
</div>
'''


FOOTER = f'''<section class="know wrap" aria-label="Newsletter">
  <h2>Neue Häuser <em>zuerst.</em></h2>
  <p class="cap-s">Ein kurzer Gruß, wenn ein neues Haus auf STAYNAMIC einzieht.</p>
  <form class="nl" novalidate><label class="sr" for="nl-mail" style="position:absolute;left:-9999px">E-Mail-Adresse</label><input id="nl-mail" type="email" placeholder="E-Mail-Adresse" autocomplete="email"><button type="submit" aria-label="Anmelden">{ARROW}</button></form>
  <p class="nl-msg" aria-live="polite"></p>
</section>
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <ul><li><a href="haeuser.html">Häuser</a></li><li><a href="vermieter.html">Für Vermieter</a></li><li><a href="preise.html">Preise</a></li></ul>
      <ul><li><a href="ueber-uns.html">Über uns</a></li><li><a href="kontakt.html">Kontakt</a></li><li><a href="https://www.grenford.de/" target="_blank" rel="noopener">Grenford</a></li></ul>
      <span class="sep" aria-hidden="true"></span>
      <ul><li><a href="https://www.instagram.com/staynamic/" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/people/Staynamic/61586529611025/" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://wa.me/491724259087" target="_blank" rel="noopener">WhatsApp</a></li></ul>
      <ul><li><a href="https://www.staynamic.com/legal#imprint" target="_blank" rel="noopener">Impressum</a></li><li><a href="https://www.staynamic.com/legal#privacy" target="_blank" rel="noopener">Datenschutz</a></li><li><a href="https://www.staynamic.com/legal#terms" target="_blank" rel="noopener">AGB</a></li></ul>
    </div>
    <div class="foot-brand">
      {LOGO}
      <a class="foot-gf" href="https://www.grenford.de/" target="_blank" rel="noopener"><img src="assets/brand/grenford-logo.webp" alt="" width="30" height="30" loading="lazy"><span>Ein Teil von Grenford<br>Boutique Real Estate Advisory</span></a>
    </div>
    <small class="copy">© 2026 STAYNAMIC · Kurfürstendamm 96, 10709 Berlin · hello@staynamic.com · Alle Preise netto zzgl. MwSt.</small>
  </div>
</footer>
<div class="cursor-img" id="cursorImg" aria-hidden="true"><img alt=""></div>
'''


def page(meta, body):
    t = meta["title"]
    full = "STAYNAMIC by Grenford" if t == "Start" else f"{t} · STAYNAMIC"
    flag = '<div class="example-flag">Beispiel einer Hausseite</div>' if meta.get("example") else ""
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{full}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{meta['desc']}">
<link rel="icon" href="assets/brand/favicon.ico">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
<link rel="stylesheet" href="assets/fonts/fonts.css">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
{header(meta["nav"])}
<main>
{body.strip()}
</main>
{FOOTER}{flag}
<script src="assets/site.js"></script>
</body>
</html>
'''


def main():
    for src in sorted((ROOT / "src" / "pages").glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        m = re.match(r"<!--(\{.*?\})-->\s*", raw, re.S)
        meta, body = json.loads(m.group(1)), raw[m.end():]
        body = body.replace("{{ARROW}}", ARROW)
        (ROOT / f"{src.stem}.html").write_text(page(meta, body), encoding="utf-8")
        print("built", src.stem + ".html")


if __name__ == "__main__":
    main()
