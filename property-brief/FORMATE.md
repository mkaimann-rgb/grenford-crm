# GRENFORD Dokumentformate

Stand 14.12.2026 · verbindlich für alle neuen Objekte

## Grundsatz: eine Marke, ein Erscheinungsbild

Ob Property Brief, Investment Brief, Investment Memo oder Renovation Memo: Jedes Dokument muss auf den ersten Blick als GRENFORD erkennbar sein. Alle Formate werden mit demselben Generator (`lib/brief.py`) erzeugt. Sie teilen deshalb Typografie, Raster, Bildsprache und Tonalität. Nur Akzentfarbe, Logo und Inhaltstiefe ändern sich je Geschäftsbereich.

### Typografie (`"typo": "sans"`, für alle Formate)

- Überschriften: Cormorant Garamond in Versalien, ohne Satzpunkt
- Fließtext: DM Sans
- Dachzeilen, Labels und Seitenköpfe: DM Mono in Versalien

### Seitenformat

- Querformat 907 × 567 pt, einheitliche Ränder (links 51 pt, rechts 856 pt)
- Kopfzeile mit Logo und Kapitelname, Fußzeile mit Dokumentname und Seitenzahl
- Seitenzählung:
  - Titel ohne Zahl
  - Inhalt und Vorwort römisch (I, II)
  - Fakten römisch III, Objektteil arabisch
  - ab Partner bzw. Kontakt wieder römisch fortlaufend

### Bildsprache

- Titel mit vollflächigem Foto und Farbspalte links
- Teilseiten mit Bild links oder rechts
- eine vollflächige Bildseite mit Verlauf (`bildseite`, `"stil": "voll"`)
- Grundrisse auf weißen Karten
- Kennzahlen in Farbkacheln, Diagramme in der Akzentfarbe
- Echte Fotos bleiben Fotos; Visualisierungen werden immer gekennzeichnet.
- Fotos mit dominanten Fremdfarben (z. B. gelbe Fassade) werden an die Bereichsfarbe angeglichen: `"toenung": {"farbe": "navy", "alpha": 0.5–0.7, "modus": "color"}`. Bei unruhigen Bildern auf Bildseiten den Verlauf über `"verlauf"` verlängern, damit keine harte Kante entsteht.

### Farbe und Logo je Bereich (`meta.bereich`)

| Bereich | Akzent | Logo | Formate |
|---|---|---|---|
| `property` | Navy `#212e40` / `#4f6a92` | GRENFORD Property | Property Brief |
| `investment` | Patina `#24534c` / `#2e6b62` | GRENFORD Investments | Investment Brief, Investment Memo |
| `projects` | Projects-Orange `#FF7900` (Fläche), `#A84700` (Schrift auf Hell), `#FFAD59` (auf Dunkel), Zartes Orange `#FFEBD8`, Schwarz-Grau `#3A3D41`; Schrift auf Orange `#1C1D20`, nie Weiß | GRENFORD Projects | Renovation Memo |

### Sprache

- Sachlich, positiv, investorenfreundlich.
- Offene Punkte werden nie verschwiegen. Sie stehen als neutrale „Vermerk:“-Zeile im normalen Text, ohne Farbe und ohne Hervorhebung.
- Quellen stehen am Seitenfuß, jede Angabe nur einmal.
- Gesetzliche Hinweise immer mit Fundstelle und Stand, z. B. „Mietpreisbremse (§§ 556d ff. BGB, verlängert bis 31.12.2029)“; vor jeder Ausgabe auf Aktualität prüfen.
- Der Verkäufer wird nicht namentlich genannt („wird im Rahmen der Vertragsvorbereitung benannt“).

## Welches Format wann

Das Format richtet sich nach der **Art des Objekts**, nicht nach dem Kaufpreis und nicht nach dem Käufer. Ein vermietetes Bestandshaus für 7 Mio. € ist ein Investment Brief, ein Grundstück für 1 Mio. € ein Investment Memo. Beide Formate stehen jedem Käufer offen, ob Privatperson, Unternehmen oder Family Office. Käufergruppen werden in Dokumenten und auf der Website nicht bewertet oder eingestuft („private Kapitalanleger“, „professionelle Investoren“, „B2B“ entfallen).

| Format | Objektart | Typische Objekte | Kern |
|---|---|---|---|
| **Property Brief** | Wohnen zum Selbstnutzen oder Vermieten | Eigentumswohnung, Haus, Dachgeschoss | Wohnen, Ausstattung, Lage, Kosten; optional Mietorientierung |
| **Investment Brief** | vermietete Bestandsobjekte | Mehrfamilienhaus, Wohn- und Geschäftshaus, Wohnanlage, vermietete Einheiten | Bestand, Mieteinheiten, Rendite, Finanzierungsbeispiel, Wertpotenzial, Asset Check |
| **Investment Memo** | Grundstücke, Entwicklungen, Spezialimmobilien | Grundstück, Projektentwicklung, Hotel, Logistik, Portfolio | Konzept und Planungsrecht, Business Plan, mehrjährige Rechnung mit IRR, Szenarien, Sensitivität, Machbarkeit, Asset Check |
| **Renovation Brief / Renovation Memo** | Sanierung, Modernisierung, Repositionierung | siehe Abschnitt GRENFORD Projects | Angebote, Kosten, Budget, Empfehlung |

Regeln:

- Ein Mehrfamilienhaus gehört zu GRENFORD Investments und geht immer als Investment Brief raus, nicht zusätzlich als Property Brief.
- Ein Investment Memo kommt in Frage, wenn das Objekt ein Grundstück, eine Entwicklung, eine Betreiber- oder Gewerbeimmobilie oder ein Portfolio ist, oder wenn ein Bestandsobjekt als eigenes Vorhaben (z. B. Aufstockung) mit Business Plan vermarktet wird.
- **Kombination:** Hat ein Bestandsobjekt Sanierungs- oder Modernisierungsbedarf, wird der Investment Brief mit dem Renovation Memo (bzw. Renovation Brief) kombiniert. Die Kosten aus Originalangeboten fließen in Rendite und Wertpotenzial des Investment Brief ein.
- Bei einer einzelnen Wohnung oder einem Einfamilienhaus (auch vermietet) an einen Verbraucher gelten die §§ 656a–656d BGB: Textform und Halbteilung der Provision. Das gilt unabhängig davon, ob das Objekt als Property Brief oder Investment Brief läuft.

## Objektnummern

- Property: `GPR26-001`, `GPR26-002`, … (fortlaufend je Jahr)
- Investment: `GI26-001`, `GI26-002`, … (fortlaufend je Jahr, Brief und Memo in einer Reihe)

## Seitenaufbau

### Property Brief (20 Seiten, Muster `objekte/schlierbacher-weg-13a`, `objekte/soemmeringstrasse-35`)

1. Titel
2. Inhalt (I)
3. Vorwort (II)
4. Fakten und Zahlen mit Kosten (III)
5. Wohnkonzept
6. Ausstattung
7. Lage
8. Raumprogramm
9. Grundrisse 1
10. Grundrisse 2
11. Sanierung
12. Projektstand
13. Energie
14. Mietorientierung
15. Rendite
16. Partner
17. Kontakt
18. Über GRENFORD
19. Transparenz im Detail (`recht`, 4 Blöcke in 2 × 2)
20. AGB (`shared/agb.html`)

### Investment Brief (21 Seiten, Muster `objekte/paetzer-strasse-11-investment`)

1. Titel mit vier Kennzahlen
2. Inhalt (I)
3. Vorwort (II)
4. Hard Facts (III)
5. Das Objekt (Bildseite)
6. Standort / Makrolage (Karte Berlin und Brandenburg mit Entfernungstabelle)
7. Lage / Mikrolage (Quartier, Nahversorgung, ÖPNV)
8. Mieteinheiten
9. Grundrisse 1
10. Grundrisse 2
11. Asset
12. GRENFORD Research (Mietniveau)
13. Rendite mit Sensitivität
14. Finanzierungsbeispiel
15. Wertpotenzial
16. GRENFORD Asset Check
17. Value Matrix
18. Kontakt / Transaktionsablauf
19. Über GRENFORD
20. Transparenz im Detail (`recht`, 6 Blöcke in 3 × 2: zusätzlich Rendite und Finanzierung sowie Provision)
21. AGB (`shared/agb_investment_brief.html`)

#### Standortseite Berlin (Standard für alle Berliner Objekte)

- **Karte:** `shared/geo/berlin_karte.geojson` (Bezirksgrenzen, CC BY). Brandenburg bildet den Hintergrund, der Bezirk des Objekts wird über `"markiert"` hervorgehoben. Dazu Radien 5 / 10 / 20 km und nummerierte Ziele mit Strahlen.
- **Ziele:** Die Standardziele liegen in `shared/geo/berlin_ziele.json`. Es sind zehn Punkte: Hermannplatz, Südkreuz, Potsdamer Platz, Alexanderplatz, Kurfürstendamm, Hauptbahnhof, Adlershof, BER, Potsdam und Grünheide. Je nach Objektlage können Ziele getauscht werden, zum Beispiel Spandau, Tegel/Urban Tech Republic oder Ostkreuz.
- **Tabelle:** Die Luftlinie berechnet das Skript aus den Koordinaten. ÖPNV- und Pkw-Zeiten sind gerundete Richtwerte von Tür zu Tür, gekennzeichnet als „Richtwerte GRENFORD, ohne Gewähr“. Wo vorhanden, haben Verkäuferangaben Vorrang.
- **Einordnung:** ein kurzer Kasten zur Bedeutung der Lage für die Mietnachfrage.

### Investment Memo (ca. 34 Seiten, Muster `objekte/montesana-gi26-002`)

1. Titel
2. Inhalt
3. Vorwort
4. Hard Facts
5. Standort
6. Lage und Grenzraum
7. Angebot
8. Asset
9. GRENFORD Research
10. Konzept, Nutzung und Pläne
11. Wertschöpfung
12. Zeitstrahl und Bauablauf
13. Kosten
14. 10-Jahres-Rechnung, Szenarien und Sensitivität
15. Käuferrendite
16. Asset Check
17. Machbarkeit
18. Value Matrix
19. Kontakt
20. Über GRENFORD
21. Disclaimer
22. AGB (`shared/agb_investment.html`, Unternehmer und Verbraucher)

## Standardannahmen Investment Brief

Die Annahmen stehen oben in `quelle/erzeuge_objekt.py`. Alle Kennzahlen werden daraus berechnet.

| Annahme | Wert |
|---|---|
| Darlehen | 70 % des Kaufpreises |
| Sollzins | 3,8 % |
| Anfängliche Tilgung | 2,0 % |
| Nicht umlagefähige Kosten | 15 % der Jahresnettokaltmiete |
| Notar und Grundbuch | 2,0 % des Kaufpreises |
| Grunderwerbsteuer | je Bundesland (Berlin 6,0 %) |
| Käufercourtage | 6,00 % zzgl. MwSt. (7,14 %) |

**Pflicht bei jeder Finanzierungsrechnung:** Es muss klar gesagt werden, dass die Werte Annahmen GRENFORD sind, nur der Orientierung dienen und kein Finanzierungsangebot sind. Die verbindliche Berechnung nimmt ausschließlich ein Kreditinstitut vor, mit den persönlichen Konditionen, dem Eigenkapital und der Bonität des Käufers. Dieser Hinweis steht auf der Finanzierungsseite (Textblock, Kennzahlenkasten, Quelle), in der Value Matrix und in den Rechtlichen Hinweisen.

## AGB

| Datei | Für | Courtage | Rechtliche Einordnung (Stand 14.12.2026) |
|---|---|---|---|
| `shared/agb.html` | Property Brief | je Objekt über `kosten.agb_courtage` | Wohnung/Einfamilienhaus an Verbraucher: §§ 656a–656d BGB (Textform, Halbteilung) |
| `shared/agb_investment_brief.html` | Investment Brief | 6,00 % zzgl. MwSt. (7,14 %) | Unternehmer und Verbraucher. §§ 656a–656d BGB nicht bei Mehrfamilien- und Wohn- und Geschäftshäusern; zwingend bei einzelner Wohnung oder Einfamilienhaus (auch vermietet) an Verbraucher, dann Käufercourtage höchstens wie Verkäufer und erst nach dessen Zahlung fällig |
| `shared/agb_investment.html` | Investment Memo | 5,0 % zzgl. MwSt. (5,95 %) | Unternehmer und Verbraucher. §§ 656a–656d BGB nicht bei Grundstücken, Entwicklungen, Hotel, Logistik, Gewerbe, Portfolios; Ausnahme wie oben |

### Courtage: Verbraucher und Unternehmen

Die Höhe ist gesetzlich nicht festgelegt. GRENFORD verlangt von Verbrauchern und Unternehmen **denselben Satz**; der Unterschied liegt nur in den Regeln drumherum.

| Fall | Käufer ist Verbraucher | Käufer ist Unternehmen |
|---|---|---|
| Investment Brief, Mehrfamilienhaus / Wohn- und Geschäftshaus | 6,00 % zzgl. MwSt., **insgesamt 7,14 %**; keine Halbteilung | 6,00 % zzgl. MwSt. |
| Investment Brief, einzelne (auch vermietete) Wohnung oder Einfamilienhaus | **Halbteilung** (§§ 656c, 656d BGB): höchstens wie der Verkäufer, fällig erst nach dessen Zahlung; Maklervertrag in Textform (§ 656a BGB) | 6,00 % zzgl. MwSt. |
| Investment Memo: Grundstück, Entwicklung, Hotel, Logistik, Gewerbe, Portfolio | 5,0 % zzgl. MwSt., **insgesamt 5,95 %**; keine Halbteilung | 5,0 % zzgl. MwSt. |
| Property Brief: Wohnung oder Haus | **Halbteilung**, Satz je Objekt (`kosten.agb_courtage`) | frei vereinbar |

Regeln:

- Die Courtage entsteht nur bei Erfolg: wirksamer Kaufvertrag durch Nachweis oder Vermittlung (§ 652 BGB). Keine erfolgsunabhängige Provision, keine Reservierungsgebühr, kein pauschaler Aufwendungsersatz und keine pauschale Folge- oder Vorkenntnisprovision per AGB.
- Gegenüber Verbrauchern immer den Gesamtbetrag inklusive MwSt. nennen (§ 3 PAngV), in Dokument, E-Mail und Maklervertrag.
- Ohne ordnungsgemäße Widerrufsbelehrung kann ein Verbraucher den Maklervertrag widerrufen und die Courtage entfällt.
- Mehrwertsteuer: Für Verbraucher ist sie Kosten. Unternehmen können sie nur als Vorsteuer abziehen, wenn das Objekt umsatzsteuerpflichtig genutzt wird (z. B. Gewerbe mit Option nach § 9 UStG), bei Wohnvermietung in der Regel nicht.
- **Prüfpunkt:** Unbebaute Grundstücke an Verbraucher, die darauf ein Einfamilienhaus bauen wollen. Ob die Halbteilung dann gilt, ist umstritten (überwiegend: nein). Vor Abschluss anwaltlich klären.
- Die Investment-Courtage wird auf der Website nicht genannt; sie steht im Brief bzw. Memo, in den AGB und im Maklervertrag.

Pflichten gegenüber Verbrauchern (beide Investment-AGB):

- **Einordnung des Käufers:** Beide Investment-AGB enthalten in § 1 die Einordnung nach § 13/§ 14 BGB (Zweck des Erwerbs, nicht Vermögen oder Kaufpreis). Der Käufer gibt sie bei Abschluss des Maklervertrags in Textform an; auf der Website ist „Sie handeln als“ (Privatperson/Unternehmen) in allen Anfrageformularen Pflicht. In der Maklervertragsvorlage dazu ein Ankreuzfeld mit Firma, Register und wirtschaftlich Berechtigtem.
- **Widerrufsrecht:** Maklerverträge per E-Mail, Telefon oder außerhalb der Geschäftsräume sind Fernabsatz- bzw. Außergeschäftsraumverträge (§§ 312b, 312c, 312g, 355 BGB; BGH, Urteil vom 07.07.2016, I ZR 30/15). Mit dem Maklervertrag immer Widerrufsbelehrung und Muster-Widerrufsformular senden. Soll GRENFORD vor Ablauf der 14 Tage tätig werden (z. B. Adresse und Unterlagen senden), braucht es die ausdrückliche Bitte des Verbrauchers und seine Bestätigung, dass er bei vollständiger Erfüllung sein Widerrufsrecht verliert (§ 356 Abs. 4, § 357a BGB). Ohne Belehrung verlängert sich die Widerrufsfrist auf bis zu 12 Monate und 14 Tage, und die Provision kann entfallen.
- **Preisangabe:** Gegenüber Verbrauchern immer den Gesamtbetrag inklusive Mehrwertsteuer nennen (§ 3 PAngV), also „5,0 % zzgl. MwSt., insgesamt 5,95 %“ bzw. „6,00 % zzgl. MwSt., insgesamt 7,14 %“.
- **Gerichtsstand und Formklauseln:** Gerichtsstand Berlin nur gegenüber Kaufleuten (§ 38 ZPO); keine Schriftformklausel, die mündliche Individualabreden aushebelt (§ 305b BGB).
- **Haftung:** Haftungsbegrenzung nur im Rahmen von § 309 Nr. 7 BGB (unbeschränkt bei Vorsatz, grober Fahrlässigkeit, Leben, Körper, Gesundheit).
- **Geldwäsche:** Identifizierung des Käufers und des wirtschaftlich Berechtigten nach dem GwG, spätestens sobald ein ernsthaftes Kaufinteresse besteht.
- **Verbraucherschlichtung:** Hinweis im Impressum vorhanden („nicht bereit oder verpflichtet“, § 36 VSBG); als Einzelunternehmer mit höchstens 10 Beschäftigten keine Teilnahmepflicht. Einen Link auf die EU-OS-Plattform nicht mehr verwenden; die Plattform wurde 2025 eingestellt.

Layout: Die AGB-Seite verteilt die Paragrafen auf drei Spalten. Die Aufteilung steht als Kommentar in der AGB-Datei (`<!-- teilung: 2,6 -->` beim Investment Memo, Standard 3,7); ein Objekt kann sie mit `"teilung"` überschreiben. Neue Investment Memos verwenden die Standardschrift der AGB-Seite (kein `"stil"` mit 7,9 pt), sonst reicht der Platz nicht.

Bestehende Dokumente (z. B. Investment Memo MonteSana, B2B-Hinweis im Disclaimer) bleiben unverändert. Neue Memos verwenden den neutralen Hinweis „nur für den freigeschalteten Empfänger“.

**Vor dem ersten Einsatz** prüft ein Fachanwalt für Immobilien- oder Maklerrecht beide Investment-AGB sowie Widerrufsbelehrung und Maklervertragsvorlage. Diese Einordnung ist keine Rechtsberatung.

## Erzeugen

```bash
python3 objekte/<objekt>/quelle/erzeuge_objekt.py
```

```bash
python3 build.py objekte/<objekt>
```

```bash
NODE_PATH=$(npm root -g) node render.mjs objekte/<objekt>
```

### GRENFORD Projects: Renovation Brief und Renovation Memo

Zwei Umfänge nach Bauvolumen, je zwei Stufen. Gleiche Farben und Formen (Projects-Brand-Kit), gleiche Anrede (du/ihr), gleiche Budgetlogik: Jede Fassung zeigt die Angebote gegen die Budgetvorgabe des Kunden.

| | bis 100.000 € netto | ab 100.000 € netto |
|---|---|---|
| Typische Vorhaben | Badsanierung, kleine Komplettsanierung einer Wohnung, kleine Reihenhäuser, einzelne Gewerke | Penthouse, Kernsanierung, Vierseitenhof, Gewerbeeinheit bis 100 m² |
| Format | **Renovation Brief** (8–13 Seiten) | **Renovation Memo** (22 Seiten) |
| Stufe 1 · Angebotsvergleich | erste Angebotsrunde, Vorauswahl der Baupartner | erste Angebotsrunde, Vorauswahl der Baupartner |
| Stufe 2 · Angebotsupdate | angepasste Angebote oder Nachträge | angepasste Angebote oder Nachträge |

Die Schwelle bezieht sich auf das Angebotsvolumen netto (Mittelwert der Angebote). Liegt es knapp darüber, entscheidet die Komplexität.

#### Renovation Brief · Angebotsvergleich (12 Seiten, Muster `objekte/projects-weichselstrasse-20`)

Titel · Vorwort (I) · Auf einen Blick (II) · 1 Deine Vorgaben mit Budget und Prozess · 2 Bestand und Umbauplanung · 3 Drei Angebote im Profil · 4 Kosten und Budget · 5 Leistungen und Konditionen (Matrix) · 6 Klärung und Empfehlung · Kontakt (III) · Transparenz (IV) · AGB (V)

#### Renovation Brief · Angebotsupdate (ca. 10 Seiten)

Titel · Vorwort · Auf einen Blick · 1 Was sich geändert hat (Runde 1 → Runde 2 bzw. Hauptangebot → Nachtrag, je Partner) · 2 Die Angebote im Profil · 3 Kosten und Budget · 4 Matrix · 5 Empfehlung · Kontakt · Transparenz · AGB

#### Renovation Memo · Angebotsvergleich (22 Seiten)

Titel · Inhalt · Vorwort · Auf einen Blick · 1 Eure Richtung (Vorgaben, Budget, Prozess) · 2 Bestand · 3 Rot-Gelb-Pläne · 4 Budgetanalyse · 5–7 Angebot A, B, C · 8 Kostenvergleich · 9 Kostenverlauf · 10 Bereinigter Vergleich · 11 Entscheidungsmatrix · 12 Zahlungspläne · 13 Klärung · 14 Einschätzung · Kontakt · Über GRENFORD · Transparenz · AGB

#### Renovation Memo · Angebotsupdate (22 Seiten, Muster `objekte/projects-muster-fresdorf`)

Wie der Angebotsvergleich; statt der Budgetanalyse steht der **Rundenvergleich** („Was sich seit Runde 1 geändert hat“). Bei Nachträgen: Hauptangebot, Nachtrag und neue Gesamtsumme je Gewerk, gemessen an der Budgetvorgabe.

AGB für beide Formate: `shared/agb_projects.html`.
