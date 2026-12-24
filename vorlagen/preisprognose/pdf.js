// Aufruf: node pdf.js <ordner>   (braucht Playwright mit Chromium)
const path = require('path'), { pathToFileURL } = require('url'), { chromium } = require('playwright');
(async () => {
  const dir = path.resolve(process.argv[2] || '.');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto(pathToFileURL(path.join(dir, 'handout.html')).href);
  await p.evaluate(() => document.fonts.ready);
  const zuLang = await p.evaluate(() => [...document.querySelectorAll('main')]
    .map((m, i) => [i + 2, m.lastElementChild.getBoundingClientRect().bottom - m.getBoundingClientRect().bottom])
    .filter(([, px]) => px > 0).map(([s, px]) => `Seite ${s}: ${Math.ceil(px / 3.78)} mm zu lang`));
  await p.pdf({ path: path.join(dir, 'Preisprognose.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await b.close();
  if (zuLang.length) { console.error(zuLang.join('\n') + '\nTexte kürzen und neu bauen.'); process.exit(1); }
  console.log('Preisprognose.pdf geschrieben');
})();
