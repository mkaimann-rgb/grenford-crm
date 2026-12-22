# Vorlage: Preisprognose für Eigentümer

Erzeugt ein 10-seitiges A4-Handout im Staynamic-Design.

## Neues Handout

1. `beispiel/` kopieren, z. B. nach `haus-name/`. Kundenordner ignoriert Git, damit keine Kundendaten im Repository landen. Sie müssen deshalb separat gesichert werden, etwa in Google Drive.
2. `daten.json` ausfüllen. Alle Zahlen im Beispiel sind erfunden, Texte in eckigen Klammern sind Platzhalter.
3. Fotos und Hauslogo (freigestellt, PNG) in den Ordner legen und unter `haus.fotos` und `haus.logo` eintragen.
4. Bauen:

```bash
python3 build.py haus-name && node pdf.js haus-name
```

`pdf.js` braucht Playwright mit Chromium.

## Was geprüft wird

- Jede Nacht des Jahres hat genau einen Tarif.
- Mindestens drei Vergleichshäuser liegen im selben Ort, denn daraus entsteht der Median.
- Keine Seite läuft über.

Kennzahlen, Diagramme und Tabellen werden berechnet. Die Aussagen unter `texte` nicht: Sie müssen je Haus neu geschrieben und mit den Zahlen abgeglichen werden.

## Felder, die Fragen aufwerfen

- `vergleich[].monate`: Durchschnittspreis je Monat, nach Kalendertagen gewichtet. `woche`: Nachtpreis in der Vergleichswoche.
- `tarife[].bis`: letzte Nacht, nicht Abreisetag.
- `belegte_naechte`: möglichst echte Vorjahreswerte. Sonst im Text als Annahme kennzeichnen.

Optional:

- `referenz.tarife` (`von`, `bis`, `preis`): Referenztarif mit eigenen Zeiträumen, etwa der bisherige Vermittlertarif desselben Hauses. `tarife[].referenz` entfällt dann.
- `referenz.spalte`, `texte.referenz_haeuser`, `texte.referenz_preisliste`: eigene Beschriftung für den Referenztarif.
- `zusatz` (`titel`, `text`, `kopf`, `zeilen`, `fussnote`): zusätzliche Tabelle auf Seite 5.
- `markierungen[].anker` (`start`, `middle`, `end`): Ausrichtung der Beschriftung. Die ersten vier Markierungen erscheinen auch in der Tabelle auf Seite 8.
- `markierungen[].nur_tabelle` (`true`): Eintrag nur in der Tabelle auf Seite 8, ohne Beschriftung im Diagramm.
