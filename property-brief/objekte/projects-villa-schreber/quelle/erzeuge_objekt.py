# GRENFORD Renovation Memo · Angebotsvergleich (erste Runde) – „Villa Schreber“, EFH mit Anbau in Berlin-Zehlendorf. 22 Seiten.
# Adressat: der mit dem Verkauf beauftragte Makler und seine Kaufinteressenten (Sie-Form); Objektadresse bewusst ohne Straße.
# Quellen: Angebot A 2026-00501.1 vom 04.12.2026 inkl. Begleitmail (erster Entwurf), Kostenindikation B BF-I886MW vom
# 10.12.2026, GRENFORD-LV Rev. 09 vom 01.12.2026, Energiebedarfsausweis vom 19.03.2026, Bauaktarchiv (1937/1967–68).
# Baupartner C hat noch kein Angebot eingereicht. Keine Namen von Eigentümern, Bauherren oder Planverfassern.
import json, os, itertools
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'objekt.json')
MWST = 1.19
AN, BN, B55N = 365345.48, 421433.10, 441284.82              # netto
A, B, B55 = 434761.12, 501505.39, 525128.94                  # brutto laut Unterlagen
assert abs(AN * MWST - A) < .02 and abs(BN * MWST - B) < .02 and abs(B55N * MWST - B55) < .02
def e(v, d=0): return f'{v:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'
def t(v): return f'{v/1000:.1f}'.replace('.', ',')
def pz(v): return f'{v:+.1f}'.replace('.', ',').replace('-', '−') + ' %'

# Gemeinsame Kostengruppen, netto (GRENFORD-Zuordnung)
KG = ["Baustelle & Gerüst", "Bestandsaufnahme & Fachplanung", "Rückbau & Trockenbau", "Gebäudehülle: Fassade, Dach, Kellerdecke",
      "Heizung, Wärmepumpe & Lüftung", "Sanitär, Stränge & Küchenanschluss", "Elektro", "Fliesen", "Böden & Sockelleisten",
      "Maler & Lack", "Fenster & Türen", "Kelleraußenabdichtung", "Zweite Wohneinheit · Zusatz", "Außenflächen & Bauabschluss"]
G = ["Baustelle", "Planung", "Rückbau", "Hülle", "Heizung", "Sanitär", "Elektro", "Fliesen", "Böden", "Maler", "Fenster", "Keller", "2. WE", "Außen"]
NA = [2585.00 + 4523.61, 0, 19603.10 + 5173.57, 50934.97 + 20350.00 + 13821.72, 54602.24 + 1108.80, 30915.22, 34202.75, 11716.65,
      21760.87, 22629.15, 43000.87, 28416.96, 0, 0]
NB = [1470.00 + 7871.50, 15600.00, 20529.62 + 7728.50, 30100.00 + 27860.00 + 18154.50 + 7838.48, 3640.00 + 4200.00 + 28700.00 + 19890.00,
      17638.84 + 6619.08 + 15600.00 + 6526.00 + 2380.00, 55233.72, 5642.00, 6218.45 + 2235.50, 36948.66 + 3800.00,
      22484.00 + 11375.00 + 11079.25, 0, 17635.00, 6435.00]
assert abs(sum(NA) - AN) < .01, sum(NA)
assert abs(sum(NB) - BN) < .01, sum(NB)
cum = lambda xs: [round(v / 1000, 1) for v in itertools.accumulate(xs)]
def zelle(v): return '—' if v == 0 else e(v * MWST, 2)
br = lambda v: v * MWST                                     # Endverbraucher: immer brutto inkl. 19 % USt
NAb, NBb = [br(v) for v in NA], [br(v) for v in NB]

# Bereinigung auf gleichen Umfang (netto): A ergänzt um Positionen, die nur B ausweist; B ergänzt um Kellerabdichtung (Bedarf)
PLAN, WE2, AUSSEN, TANK, KELLER_B = 15600.00, 17635.00, 6435.00, 4200.00, 29669.64
A_ber = AN + PLAN + WE2 + AUSSEN + TANK
B_ber = BN + KELLER_B
BEDARF_B = 10699.00 + 13962.00 + 29669.64
OPT_B = [("Außenliegender Sonnenschutz", 7696.00), ("Alternative Flächenheizung", 15408.00), ("Photovoltaikanlage", 14040.00),
         ("Batteriespeicher", 6240.00), ("Alternative Wärmeerzeugung · Differenz", 35650.00), ("Neue Dacheindeckung", 34300.00)]

ADR = ["Villa Schreber", "14167 Berlin-Zehlendorf"]
meta = {"titel": "GRENFORD Renovation Memo – Villa Schreber", "fusszeile": "GRENFORD PROJECTS / VILLA SCHREBER · RENOVATION MEMO · VERTRAULICH",
        "ausgabe": "GRENFORD_Renovation_Memo_Villa_Schreber.pdf", "redaktionsstand": "10.12.2026", "agb_stand": "10.12.2026",
        "bereich": "projects", "typo": "sans", "dokument": "Renovation Memo"}
FB = "Quelle: Angebot A vom 04.12.2026 (erster Entwurf), Kostenindikation B vom 10.12.2026, GRENFORD-LV Rev. 09; GRENFORD-Auswertung."
S = []

# ---------------- Vorspann
S.append({"modul": "titel", "id": "titel", "bild": "haus.jpg", "bild_pos": "center 45%", "dachzeile": "Renovation Memo · Angebotsvergleich",
  "vertraulich": ["Für Kauf-", "interessenten"], "titel": ["VILLA", "SCHREBER"], "untertitel": ["Ein Haus,", "zwei Wohnungen"],
  "kurz": ["Kernsanierung mit zweiter Wohneinheit", "Zwei Angebote, ein drittes folgt", "Was die Sanierung realistisch kostet"],
  "adresse": ADR,
  "kennzahlen": [["ca. 145 m²", "Wohnfläche*"], ["2 + 1", "Angebote"], ["435–525 Tsd. €", "brutto"], ["Dez. 2026", "Erste Runde"]],
  "hinweis": "* rechnerisch aus der Plansammlung, unbestätigt · drittes Angebot (C) ausstehend"})
S.append({"modul": "inhalt", "id": "inhalt", "bereich": "vor", "bild": "haus.jpg", "bild_pos": "center 40%", "ueberblick": "Ihr Überblick",
  "claim": ["Das Potenzial,", "klar beziffert"], "marke": "Villa Schreber · Renovation Memo", "text": ["So führt Sie das Memo", "durch die erste Runde"],
  "adresse": ADR,
  "kapitel": [{"titel": "Vorwort und Stand auf einen Blick", "sub": "Persönliche Einordnung und Zwischenergebnis", "seiten": ["vorwort", "blick"]},
              {"titel": "Das Konzept", "sub": "Sanierungsziele, offene Entscheidungen und Prozess", "seiten": ["wuensche"]},
              {"titel": "Das Haus", "sub": "Bestand, Bauakte, Energie und Grundrisse", "seiten": ["bestand", "plaene-2"]},
              {"titel": "Die Angebote", "sub": "Zwei Angebote im Porträt, Varianten EH 70 / EH 55", "seiten": ["angebot-a", "varianten"]},
              {"titel": "Die Analyse", "sub": "Kosten, Verlauf, bereinigter Vergleich, Matrix, Zahlung", "seiten": ["kosten", "zahlung"]},
              {"titel": "Der Weg zur Entscheidung", "sub": "Klärung vor der nächsten Runde und SWOT-Analyse", "seiten": ["klaerung", "einschaetzung"]},
              {"titel": "Kontakt und Anhang", "sub": "Nächster Schritt, GRENFORD, Transparenz und AGB", "seiten": ["kontakt", "agb"]}]})
S.append({"modul": "vorwort", "id": "vorwort", "bereich": "vor", "dachzeile": "Persönlich für Sie", "titel": "Ein Haus, zwei Wohnungen, ein Plan",
  "gruss": "Ihr Marco Kaimann",
  "lead": "Wer dieses Haus kauft, will wissen, was die Sanierung kostet. Dieses Renovation Memo ordnet die ersten Angebote für Sie und Ihre Kaufinteressenten ein.",
  "links": "Grundlage ist unser Leistungsverzeichnis zur Kernsanierung mit zweiter Wohneinheit. Wir vergleichen anonymisiert als A und B; das Angebot von C folgt in Kürze und wird im Angebotsupdate ergänzt.",
  "rechts": "Ein ehrliches Wort vorab: Beide Unterlagen sind noch keine Festpreise. Mengen beruhen auf Plänen und Schätzungen; Aufmaß, Schadstoff- und Feuchtebefund sowie die Wahl zwischen EH 70 und EH 55 entscheiden über die Endsumme.",
  "schluss": "Die künftigen Eigentümer entscheiden, wen sie beauftragen. Ich berate sie dabei und begleite sie bis zur Fertigstellung – für Sie und Ihre Kaufinteressenten ist meine Begleitung kostenfrei."})
S.append({"modul": "raster", "id": "blick", "bereich": "vor", "kopf": "Auf einen Blick", "dachzeile": "Der Stand nach der ersten Runde", "titel": "Zwei Angebote, ein drittes folgt",
  "intro": "A liegt in der Summe niedriger, deckt aber die zweite Wohneinheit, die Fachplanung und die EH-Varianten noch nicht ab. Auf gleichen Umfang gebracht beträgt der Abstand zu B rund 50 Tsd. € brutto.",
  "bloecke": [
    {"typ": "kpi", "x": 51, "y": 384, "w": 560, "h": 64, "groesse": 21, "gap": 12,
     "items": [{"wert": e(A), "label": "Baupartner A · brutto", "text": "Erster Entwurf, ohne EH-Trennung und zweite WE"},
               {"wert": e(B), "label": "Baupartner B · EH 70 · brutto", "stil": "hell", "text": f"Kostenindikation; EH 55: {e(B55)}"},
               {"wert": "folgt", "label": "Baupartner C", "text": "Angebot angekündigt, noch nicht eingereicht"}]},
    {"typ": "spanne", "x": 51, "y": "folgt", "abstand": 30, "w": 560, "lw": 130, "achse": [400, 650, 50], "einheit": " Tsd. €", "abstand": 30,
     "titel": "Brutto in Tsd. €: Angebot bis vergleichbarer Umfang bzw. inkl. Bedarf",
     "items": [["Baupartner A", round(A/1000, 1), round(br(A_ber)/1000, 1), f"{t(A)} – {t(br(A_ber))}"],
               ["Baupartner B · EH 70", round(B/1000, 1), round(br(BN + BEDARF_B)/1000, 1), f"{t(B)} – {t(br(BN + BEDARF_B))}"],
               ["Baupartner B · EH 55", round(B55/1000, 1), round(br(B55N + BEDARF_B)/1000, 1), f"{t(B55)} – {t(br(B55N + BEDARF_B))}"]]},
    {"typ": "dunkel", "x": 640, "y": 384, "w": 216, "h": 300, "titel": "Unsere Einschätzung", "abstand": 74,
     "werte": [["A · B", "Beide weiterverfolgen", 34, "o"], ["C", "Angebot abwarten", 30]],
     "text": "Noch keine Vorentscheidung: erst Besichtigung und Aufmaß, dann vergleichbare Angebote aller drei Partner."}],
  "quelle": FB + " A vergleichbar: ergänzt um Fachplanung, zweite WE, Außenflächen und Kesselrückbau laut Ansatz B; B inkl. Bedarf: Bausteine 32–34."})

# ---------------- Eure Richtung
S.append({"modul": "raster", "id": "wuensche", "kopf": "Das Konzept", "dachzeile": "Worauf die Angebote beruhen", "titel": "Ziele des Sanierungskonzepts",
  "intro": "Diese Ziele bilden die Grundlage unseres Leistungsverzeichnisses (Rev. 09 vom 01.12.2026), auf dem alle Baupartner kalkulieren. Käufer können sie nach eigenen Wünschen anpassen.",
  "bloecke": [
    {"typ": "kv", "x": 51, "y": 382, "w": 560, "kw": 120, "schrift": 8.6,
     "zeilen": [["Kernsanierung", "Haus mit Anbau vollständig erneuern: Elektro, Bäder, Böden, Wände, Türen und Fenster; einheitlich mittlerer Standard als Ausgangsannahme."],
                ["Zweite Wohneinheit", "Anbau mit separatem Zugang und Küchenvorbereitung; Genehmigungsfähigkeit und technische Trennung prüfen."],
                ["Energie", "Fassade, Dach und Kellerdecke dämmen; Ölheizung ersetzen, Wärmepumpe als Prüfvariante. Zwei Ziele: EH 70 und EH 55."],
                ["Bestand prüfen", "Tragwerk, Schadstoffe, Kellerfeuchte und Schornstein nach Befund; keine Wohnnutzung des Kellers unterstellt."]]},
    {"typ": "dunkel", "x": 640, "y": 382, "w": 216, "h": 214, "titel": "Offene Entscheidungen", "abstand": 60,
     "werte": [["3", "Grundsatzfragen vor der Beauftragung", 34, "o"]],
     "text": "Energetisches Ziel EH 70 oder EH 55, zweite Wohneinheit und Budgetrahmen legen die künftigen Eigentümer fest."},
    {"typ": "schritte", "x": 51, "y": 140, "w": 805,
     "items": [["01 · Erledigt", "Aufnehmen", "Konzept, Bauakte und Energieausweis erfasst"], ["02 · Erledigt", "Ausschreiben", "LV Rev. 09 an drei Baupartner"],
               ["03 · Wir sind hier", "Vergleichen", "A und B ausgewertet, C folgt"], ["04 · Als Nächstes", "Besichtigen", "Aufmaß und Befund vor Ort"],
               ["05 · Danach", "Entscheiden", "Angebotsupdate für Käufer"]]}],
  "quelle": "Grundlage: GRENFORD-LV Rev. 09 vom 01.12.2026. Förderfähigkeit und energetische Zielerreichung sind durch Fachplanung zu bestätigen; dieses Memo sichert sie nicht zu."})

# ---------------- Das Haus
S.append({"modul": "bildseite", "id": "bestand", "kopf": "Der Bestand", "stil": "voll", "bild": "haus.jpg", "bild_pos": "center 45%",
  "verlauf": [[.94, 0], [.92, 36], [.72, 50], [.32, 66], [.1, 84], [.04, 100]],
  "dachzeile": "Bestandsaufnahme", "titel": ["Das Haus,", "der Ausgangspunkt"],
  "text": "Freistehendes Einfamilienhaus von 1937 mit Garage und eingeschossigem Anbau von 1967/68 im Berliner Südwesten. Der Anbau mit Schlafraum, Bad und Flur ist der Ausgangspunkt für die zweite Wohneinheit.",
  "kennzahlen": [["1937", "Baujahr, Anbau 1968"], ["540 m²", "Grundstück (1967)"], ["G", "Effizienzklasse"]],
  "hinweis": "Foto aus den Verkaufsunterlagen. Grundstücksgröße historisch, heutiger Stand nicht bestätigt."})
S.append({"modul": "raster", "id": "hausdaten", "kopf": "Bauakte und Energie", "dachzeile": "Was die Unterlagen dokumentieren", "titel": "Konstruktion und Energiebedarf",
  "bloecke": [
    {"typ": "kv", "x": 51, "y": 420, "w": 400, "kw": 104, "schrift": 8.4, "titel": "Bauakte · historischer Stand",
     "zeilen": [["Außenwände", "Keller 38 cm Kalksandstein; EG/OG 25 cm Nationalsteinmauerwerk"],
                ["Decken", "Kellerdecke als Raebel-Decke zwischen Trägern; EG/OG Holzbalkendecken"],
                ["Dach, Fassade", "Ziegeldeckung; Rauputz mit Sockelverblendung"],
                ["Anbau 1967/68", "Mauerwerk mit Ringanker; Baugenehmigung 1968, geprüfte Statik vorhanden"],
                ["Heizung", "Ölheizung; laut Bauakte 9.000-l-Tank (1968), Wärmeerzeuger von 2000"]]},
    {"typ": "kpi", "x": 480, "y": 420, "w": 376, "h": 58, "groesse": 20, "gap": 10,
     "items": [{"wert": "244,19", "label": "Endenergie kWh/(m²·a)"}, {"wert": "G", "label": "Effizienzklasse", "stil": "hell"},
               {"wert": "270,31", "label": "Primärenergie kWh/(m²·a)"}]},
    {"typ": "text", "x": 480, "y": "folgt", "abstand": 14, "w": 376, "schrift": 8.4,
     "absaetze": [["Energiebedarfsausweis", "nach §§ 79 ff. GEG vom 19.03.2026, gültig bis 18.03.2036; 75,70 kg CO₂/(m²·a), Gebäudenutzfläche 337 m² (keine Wohnfläche)."],
                  ["Empfehlungen:", "Dämmung der Hülle und der Kellerdecke prüfen, Thermografie, Energieberatung zu Anlagentechnik und Gebäudehülle."]]},
    {"typ": "bild", "x": 51, "y": 236, "w": 640, "h": 154, "bild": "ansicht-1967.png", "contain": True, "weiss": True, "pad": 4,
     "titel": "Ansichten Norden und Osten, Bauantrag Wohnraumerweiterung 1967"}],
  "quelle": "Bauaktarchiv (Bauantrag 1937, Erweiterung 1967/68), Planausschnitt ohne Schriftfeld; Energiebedarfsausweis vom 19.03.2026. Tatsächlicher Zustand und spätere Änderungen sind nicht geprüft."})
S.append({"modul": "raster", "id": "plaene", "kopf": "Planungsgrundlage", "dachzeile": "Bestandsplan nach Bauakte · bemaßt", "titel": "Erdgeschoss mit Anbau",
  "bloecke": [
    {"typ": "bild", "x": 51, "y": 420, "w": 600, "h": 336, "bild": "plan-eg-bemasst.png", "contain": True, "weiss": True, "pad": 8, "titel": "Erdgeschoss · Hauptwohnung und Anbau (künftige 2. WE)"},
    {"typ": "kv", "x": 676, "y": 420, "w": 180, "kw": 62, "schrift": 8.2, "titel": "Flächen · Skizzenwerte",
     "zeilen": [["EG", "104,70 m² Wohnfläche"], ["davon Anbau", "41,75 m², künftige 2. WE"], ["OG", "39,88 m², nur Umriss"], ["Summe", "ca. 144,58 m²"], ["KG", "93,40 m² Grundfläche"]]},
    {"typ": "text", "x": 676, "y": "folgt", "abstand": 16, "w": 180, "box": True, "schrift": 8,
     "absaetze": [["Lichte Höhen:", "EG 2,50 m, Anbau 2,75 m, Wohnhalle mit Luftraum über 3,50 m."], ["Planstand:", "Wohnflächen nach WoFlV als Skizzenwerte, nicht bestätigt."]]}],
  "quelle": "Bestandspläne nach Bauakte (Stand 28.11.2026), von GRENFORD digital überarbeitet und eingefärbt. Skizzen nach Bestandsunterlagen: kein Aufmaß, keine Bauvorlage, nicht maßstäblich; Maße in cm, Flächen als Skizzenwerte vor Ort prüfen."})
S.append({"modul": "raster", "id": "plaene-2", "kopf": "Planungsgrundlage", "dachzeile": "Bestandspläne nach Bauakte · bemaßt", "titel": "Kellergeschoss und Obergeschoss",
  "bloecke": [
    {"typ": "bild", "x": 51, "y": 420, "w": 520, "h": 336, "bild": "plan-kg.png", "contain": True, "weiss": True, "pad": 8, "titel": "Kellergeschoss · Heizraum, Öltank, Zufahrt"},
    {"typ": "bild", "x": 590, "y": 420, "w": 266, "h": 270, "bild": "plan-og-bemasst.png", "contain": True, "weiss": True, "pad": 8, "titel": "Obergeschoss · nur Umriss"},
    {"typ": "text", "x": 590, "y": 128, "w": 266, "schrift": 7.8,
     "absaetze": ["Raumaufteilung im OG nicht lesbar; lichte Höhe 2,30 m laut Schnitt 1967. Der Anbau ist nicht unterkellert."]}],
  "quelle": "Bestandspläne nach Bauakte (Stand 28.11.2026), von GRENFORD digital überarbeitet und eingefärbt. Skizzen nach Bestandsunterlagen: kein Aufmaß, keine Bauvorlage, nicht maßstäblich; Maße in cm, Flächen als Skizzenwerte vor Ort prüfen."})

# ---------------- Die Angebote
def angebot(pid, buchst, unter, titel, intro, zeilen, xs, klaeren, summe, netto, art):
    top = sorted([(k, v) for k, v in zip(KG, xs) if v > 0], key=lambda r: -r[1])[:7]
    return {"modul": "raster", "id": pid, "kopf": f"Angebot {buchst}", "dachzeile": f"Anonymisierter Baupartner · {unter}", "titel": titel,
      "bloecke": [
        {"typ": "dunkel", "x": 51, "y": 420, "w": 220, "h": 362, "oben": 112, "abstand": 150,
         "werte": [[buchst, unter, 96, "o"], [e(summe, 2), art, 20]], "text": "inkl. 19 % Umsatzsteuer"},
        {"typ": "text", "x": 300, "y": 420, "w": 556, "schrift": 9.2, "absaetze": [intro]},
        {"typ": "kv", "x": 300, "y": "folgt", "abstand": 8, "w": 556, "kw": 86, "schrift": 8.4, "zeilen": zeilen},
        {"typ": "balken", "x": 300, "y": "folgt", "abstand": 16, "w": 556, "lw": 190, "vw": 90, "bh": 9, "abstand": 15.5, "schrift": 8, "titel": "Größte Kostengruppen brutto",
         "items": [[k, br(v), e(br(v))] for k, v in top]},
        {"typ": "text", "x": 300, "y": "folgt", "abstand": 10, "w": 556, "box": True, "schrift": 8.2, "titel": "Vor dem nächsten Schritt", "absaetze": [klaeren]}],
      "quelle": "Die Beträge geben den dokumentierten Stand wieder; die Zuordnung zu Kostengruppen ist eine GRENFORD-Auswertung. Technische Eignung und tatsächliche Ausführung sind damit nicht bestätigt. Umsatzsteuer 19 %."}
S.append(angebot("angebot-a", "A", "Erster Entwurf mit Materialliste", "Erster Entwurf, Festpreis angekündigt",
  "Sechzehn Leistungsblöcke mit Bauleitung, Bemusterung, Parkett und Luft-Wasser-Wärmepumpe. Laut Begleitmail ist es ein erster Entwurf; EH 70 / EH 55 und die zweite Wohneinheit werden nach Rücksprache ergänzt.",
  [["Grundlage", "Mengen aus den Unterlagen; KG und OG nur teilweise bemaßt, OG nach Exposé-Plan. Dachfläche und Tiefe der Kellerabdichtung aus dem Schnitt von 1967 geschätzt"],
   ["Konditionen", "10 % bei Unterschrift, 90 % nach Baufortschritt; 5 Jahre Gewährleistung; Angebot 30 Tage gültig"],
   ["Bedarf", "Fußbodenheizung und Montage einer PV-Anlage genannt, nicht beziffert und nicht im Preis"]], NA,
  "Besichtigung und Aufmaß abstimmen, OG- und Anbaumaße nachreichen. Fachplanung, Kessel- und Tankrückbau sowie Außenflächen ergänzen lassen. Die vorgesehene Bindung an eine Förderzusage (BEG) klären.", A, AN, "Angebotssumme brutto"))
S.append(angebot("angebot-b", "B", "Kostenindikation nach LV", "Nach LV gegliedert, zwei Varianten",
  "Neununddreißig Bausteine, gegliedert nach unserem LV Rev. 09: gemeinsame Sanierung, Maßnahmenpaket EH 70, Mehrleistungen EH 55, Zusatzaufwand zweite Wohneinheit sowie Bedarfs- und Wahlleistungen getrennt.",
  [["Grundlage", "Rechenfläche 257,27 m² in 21 Bereichen; Planmaße, vorläufige Mengen, mittlere Ausstattung mit Materialbudgets"],
   ["Konditionen", "Unverbindlicher Richtwert; 10 % bei Beauftragung, 90 % nach Baufortschritt; 5 Jahre Gewährleistung"],
   ["Termin", "Ausführungstermin und Zahlungsplan erst im verbindlichen Folgeangebot nach Ortstermin"]], NB,
  "Ortstermin und EH-Ziel festlegen, dann verbindliches Angebot anfordern. Bodenbelag (Vinyl zu 41,65 €/m² brutto) und Materialbudgets mit den Wünschen der Käufer abgleichen.", B, BN, "EH 70 · brutto"))
S.append({"modul": "raster", "id": "varianten", "kopf": "Varianten und Optionen", "dachzeile": "Baupartner B · EH 70, EH 55, Bedarf und Wahl", "titel": "Was EH 55 mehr kostet",
  "intro": "B weist beide energetischen Ziele vollständig aus. EH 55 kostet 23.623,55 € brutto mehr; Bedarfsleistungen und Optionen stehen außerhalb der Summen.",
  "bloecke": [
    {"typ": "hstack", "x": 51, "y": 372, "w": 805, "lw": 120, "sw": 110, "max": 560000, "bh": 30, "abstand": 54, "titel": "Zusammensetzung brutto, €",
     "zeilen": [["EH 70", [[br(240931.12), "navy", f"Gemeinsame Sanierung {t(br(240931.12))} Tsd."], [br(162866.98), "acc", f"Paket EH 70 {t(br(162866.98))}"], [br(17635.00), "mid", "2. WE"]], e(B)],
                ["EH 55", [[br(240931.12), "navy", f"Gemeinsame Sanierung {t(br(240931.12))} Tsd."], [br(162866.98), "acc", f"Paket EH 70 {t(br(162866.98))}"], [br(17635.00), "mid", "2. WE"], [23623.55, "light", "EH 55"]], e(B55)]]},
    {"typ": "tabelle", "x": 51, "y": 222, "w": 390, "breiten": [270, 120], "zh": 17.5, "schrift": 8.2, "links": [0],
     "kopf": ["Bedarf nach Befund", "brutto"],
     "zeilen": [["Tragwerk, Labor und Genehmigung", e(br(10699), 2)], ["Instandsetzung nach Bauteilbefund", e(br(13962), 2)],
                ["Kelleraußenabdichtung und Erdarbeiten", e(br(29669.64), 2)], ["Summe Bedarf", e(br(BEDARF_B), 2)]], "hervorheben": ["Summe Bedarf"]},
    {"typ": "tabelle", "x": 466, "y": 222, "w": 390, "breiten": [270, 120], "zh": 17.5, "schrift": 8.2, "links": [0],
     "kopf": ["Wahlleistungen", "brutto"], "zeilen": [[k, e(br(v), 2)] for k, v in OPT_B]}],
  "quelle": "Kostenindikation B, Gesamtübersicht und Variantenseiten; unverbindliche Richtwerte, brutto inkl. 19 % USt (aus den Nettoangaben gerechnet). Wärmeerzeugung: nur Differenz zur Wärmepumpe. Energetische Zielerreichung und Förderfähigkeit sind nicht bestätigt."})

# ---------------- Die Analyse
S.append({"modul": "raster", "id": "kosten", "kopf": "Der Kostenvergleich", "dachzeile": "Gemeinsame Kostengruppen · brutto", "titel": "Wofür wird kalkuliert?",
  "bloecke": [
    {"typ": "tabelle", "x": 51, "y": 420, "w": 560, "breiten": [280, 140, 140], "zh": 21, "schrift": 8.6, "hervorheben": ["Summe brutto"],
     "kopf": ["Leistungsgruppe", "A", "B · EH 70"],
     "zeilen": [[k, zelle(a), zelle(b)] for k, a, b in zip(KG, NA, NB)] + [["Summe brutto", e(A, 2), e(B, 2)]],
     "markiere": [[i, 1 + [a, b].index(max(a, b))] for i, (a, b) in enumerate(zip(NA, NB)) if min(a, b) > 0]},
    {"typ": "text", "x": 640, "y": 420, "w": 216, "schrift": 8.4,
     "absaetze": [["Lesehilfe:", "Gemeinsame Gruppen machen die Kosten lesbar. Sie schaffen noch keinen identischen Leistungsumfang."],
                  "Alle Beträge brutto inkl. 19 % USt, aus den Nettoangaben gerechnet; Rundungsdifferenzen möglich.", "Deutliche Unterschiede: Elektro und Maler bei B höher, Böden bei A (Parkett statt Vinyl). Die Kellerabdichtung ist bei A enthalten, bei B nur Bedarf.",
                  "Hinterlegt: höherer Betrag je Zeile. „—“ heißt nicht ausgewiesen, nicht 0 €."]}],
  "quelle": FB})
S.append({"modul": "raster", "id": "verlauf", "kopf": "Der Kostenverlauf", "dachzeile": "Kumulierte Bruttokosten · Gewerkefolge", "titel": "Wo die Kosten auseinandergehen",
  "bloecke": [
    {"typ": "linie", "x": 51, "y": 410, "w": 805, "h": 250, "titel": "Kumulierte Bruttokosten in Tsd. €", "achse": [0, 550, 50], "kategorien": G,
     "serien": [{"name": "Baupartner A", "farbe": "navy", "werte": cum(NAb), "ende": "A " + t(A), "dy": 8},
                {"name": "Baupartner B · EH 70", "farbe": "acc", "werte": cum(NBb), "ende": "B " + t(B)}]}],
  "quelle": "GRENFORD-Auswertung der Werte von Seite {seite:kosten}; Reihenfolge entspricht einer typischen Bauabfolge, keine Terminplanung."})
S.append({"modul": "raster", "id": "bereinigt", "kopf": "Bereinigter Vergleich", "dachzeile": "Gleicher Umfang, vergleichbare Summe", "titel": "Was jedes Angebot vollständig kostet",
  "intro": "Die Angebote decken nicht denselben Umfang ab. Ergänzt man, was nur einer ausweist, mit dem Ansatz des anderen, schrumpft der Abstand von 67 auf rund 50 Tsd. € brutto.",
  "bloecke": [
    {"typ": "hstack", "x": 51, "y": 372, "w": 805, "lw": 150, "sw": 110, "max": 560000, "bh": 30, "abstand": 58, "titel": "Angebot brutto und indikative Ergänzungen, €",
     "zeilen": [["Baupartner A", [[A, "navy", f"Angebot {t(A)} Tsd."], [br(PLAN), "acc", "Planung"], [br(WE2), "mid", "2. WE"], [br(AUSSEN + TANK), "light", "Außen, Kessel"]], e(br(A_ber))],
                ["Baupartner B · EH 70", [[B, "navy", f"Kostenindikation {t(B)} Tsd."], [br(KELLER_B), "mid", "Kellerabdichtung"]], e(br(B_ber))]]},
    {"typ": "kpi", "x": 51, "y": 196, "w": 805, "h": 54, "groesse": 20, "gap": 12,
     "items": [{"wert": e(br(B_ber - A_ber)), "label": "Abstand B zu A, bereinigt brutto"}, {"wert": e(A_ber * MWST), "label": "A bereinigt brutto", "stil": "hell"},
               {"wert": e(B_ber * MWST), "label": "B EH 70 bereinigt brutto"}]}],
  "quelle": [f"GRENFORD-Auswertung, indikativ, brutto inkl. 19 % USt: Ergänzungen A laut B (Fachplanung {e(br(PLAN), 2)}, zweite WE {e(br(WE2), 2)}, Außenflächen {e(br(AUSSEN), 2)}, Kessel- und Tankrückbau {e(br(TANK), 2)}); Ergänzung B: Kelleraußenabdichtung laut Bedarf B ({e(br(KELLER_B), 2)}).",
             "Qualitätsunterschiede (z. B. Parkett gegenüber Vinyl, Lüftungskonzept) sind nicht bereinigt. Keine Wertung der Qualität."]})
S.append({"modul": "raster", "id": "matrix", "kopf": "Entscheidungsmatrix", "dachzeile": "Konditionen und Leistungen im direkten Vergleich", "titel": "Wo jeder Partner heute steht",
  "bloecke": [
    {"typ": "tabelle", "x": 51, "y": 420, "w": 805, "breiten": [165, 64, 256, 64, 256], "links": [0, 2, 4], "tags": [1, 3], "zh": 30, "schrift": 8.2,
     "kopf": ["Kriterium", "A", "", "B", ""],
     "zeilen": [["Summe brutto", "gut", f"{t(A)} Tsd. €, bereinigt {t(br(A_ber))} Tsd. €", "Mittel", f"EH 70 {t(B)} Tsd. €, EH 55 {t(B55)} Tsd. €"],
                ["Verbindlichkeit", "Mittel", "Erster Entwurf, Festpreis angekündigt, 30 Tage", "Prüfen", "Unverbindlicher Richtwert"],
                ["Gliederung nach LV", "Prüfen", "Eigene Gliederung, EH-Trennung folgt", "gut", "Nach LV Rev. 09, EH 70 / 55 getrennt"],
                ["Zweite Wohneinheit", "Prüfen", "Noch nicht enthalten", "gut", f"Zusatzaufwand {e(br(WE2), 2)} brutto"],
                ["Fachplanung, Energie", "Prüfen", "Nicht ausgewiesen", "gut", f"Planungsbudget {e(br(PLAN), 2)} brutto"],
                ["Kellerabdichtung", "gut", "Enthalten, Menge geschätzt", "Mittel", f"Nur Bedarf, {e(br(KELLER_B), 2)} brutto"],
                ["Böden", "gut", "Parkett, 138,5 m²", "Mittel", "Vinyl, 177,67 m² zu 41,65 €/m² brutto"],
                ["Heizung", "gut", "Wärmepumpe, 14 neue Heizkörper", "gut", "Wärmepumpe, Verteilung und Lüftung"],
                ["Konditionen", "Mittel", "10 / 90, 5 Jahre, Bindung an Förderzusage", "gut", "10 / 90, 5 Jahre; Termin folgt"]]}],
  "quelle": "GRENFORD-Einordnung auf Basis der Unterlagen; keine Referenz- oder Bonitätsprüfung. „Prüfen“ heißt: vor der nächsten Runde schriftlich klären, nicht ausgeschlossen. Angebot C wird ergänzt, sobald es vorliegt."})
S.append({"modul": "raster", "id": "zahlung", "kopf": "Zahlung und Absicherung", "dachzeile": "Was wann fällig wird", "titel": "Zahlungspläne im Vergleich",
  "bloecke": [
    {"typ": "saeulen", "x": 51, "y": 410, "w": 470, "h": 250, "titel": "Brutto in Tsd. €, nach Zahlungszeitpunkt", "gestapelt": True, "max": 560,
     "kategorien": ["Baupartner A", "B · EH 70", "B · EH 55"],
     "serien": [{"name": "Bei Unterschrift", "farbe": "acc", "werte": [A * .10 / 1000, B * .10 / 1000, B55 * .10 / 1000]},
                {"name": "Nach Baufortschritt", "farbe": "navy", "werte": [A * .90 / 1000, B * .90 / 1000, B55 * .90 / 1000]}],
     "summen": [t(A), t(B), t(B55)]},
    {"typ": "kv", "x": 560, "y": 410, "w": 296, "kw": 36, "titel": "Laut Unterlagen", "schrift": 8.4,
     "zeilen": [["A", f"10 % = {e(A*.10)} bei Unterschrift für Planung und Organisation; Rest nach Baufortschritt. Rechnungen laut AGB binnen 3 Werktagen."],
                ["B", f"10 % = {e(B*.10)} (EH 70) bei Beauftragung; Rest nach dokumentiertem Baufortschritt. Plan folgt im verbindlichen Angebot."]]},
    {"typ": "text", "x": 560, "y": "folgt", "abstand": 16, "w": 296, "box": True, "schrift": 8.2,
     "absaetze": [["Vermerk:", "Liegt ein Verbraucherbauvertrag vor (§ 650i BGB), dürfen Abschläge insgesamt 90 % der Vergütung nicht übersteigen; mit dem ersten Abschlag ist eine Sicherheit von 5 % zu leisten (§ 650m Abs. 1 und 2 BGB, Stand 12/2026). Ob eine Kernsanierung darunter fällt, ist im Einzelfall zu prüfen."]]}],
  "quelle": "Zahlungsbedingungen laut Angebot A und Kostenindikation B; Beträge brutto, gerundet. Keine Liquiditätsplanung und keine Rechtsberatung."})

# ---------------- Der Weg zur Entscheidung
S.append({"modul": "raster", "id": "klaerung", "kopf": "Klärung vor der nächsten Runde", "dachzeile": "Vom Entwurf zum belastbaren Angebot", "titel": "Was wir jetzt klären, was danach feststeht",
  "bloecke": [
    {"typ": "tabelle", "x": 51, "y": 420, "w": 805, "breiten": [150, 420, 235], "links": [0, 1, 2], "zh": 52, "schrift": 9,
     "kopf": ["Baupartner", "Was wir klären", "Ergebnis"],
     "zeilen": [["A · Umfang vervollständigen", "EH 70 / EH 55 und zweite Wohneinheit ergänzen; Fachplanung, Kessel- und Tankrückbau, Außenflächen ausweisen. OG- und Anbaumaße liefern, Aufmaß vor Ort. Bindung an eine Förderzusage klären.", "Ein vollständiges Angebot nach LV, vergleichbar mit B."],
                ["B · Verbindlich machen", "Ortstermin, EH-Ziel festlegen, verbindliches Angebot mit Termin- und Zahlungsplan. Materialbudgets und Bodenbelag abgleichen.", "Ein verbindlicher Preis auf bestätigten Mengen."],
                ["C · Angebot einholen", "Baupartner C hat ein Angebot angekündigt. Wir achten darauf, dass es dieselbe LV-Gliederung und beide EH-Varianten enthält.", "Drei vergleichbare Angebote im Angebotsupdate."]]},
    {"typ": "text", "x": 51, "y": "folgt", "abstand": 20, "w": 805, "box": True, "schrift": 8.6,
     "absaetze": [["Gemeinsame Basis:", "Budgetrahmen und EH-Ziel festlegen, Schadstoff- und Feuchteprüfung, Tragwerk bei Eingriffen, Genehmigung der zweiten Wohneinheit (Baugenehmigungspflicht nach § 59 BauO Bln, Stand 12/2026) sowie Energieberatung und Förderfähigkeit. Ergebnisse gelten erst nach schriftlicher Rückmeldung der Baupartner."]]}],
  "quelle": FB + " Begleitmail A vom 04.12.2026."})
S.append({"modul": "raster", "id": "einschaetzung", "kopf": "SWOT-Analyse", "dachzeile": "Villa Schreber · Sanierung mit zweiter Wohneinheit",
  "titel": "Realistischer Rahmen: 490–540 Tsd. € brutto",
  "intro": "Stärken und Schwächen liegen im Haus und in den vorliegenden Angeboten, Chancen und Risiken im Vorhaben. Die Analyse wird mit dem Angebot von C aktualisiert.",
  "bloecke": [
    {"typ": "matrix", "x": 51, "y": 372, "w": 805, "h": 300, "schrift": 8.6, "zeilen_titel": ["Intern", "Extern"], "spalten_titel": ["Hilfreich", "Hinderlich"],
     "zellen": [{"titel": "Stärken", "akzent": True, "punkte": [
                   ["Solide Substanz:", "Massivbau von 1937, Bauakte mit Statik und Genehmigung des Anbaus vollständig."],
                   ["Zwei Wohnungen angelegt:", "Anbau mit Bad und eigenem Zugang als Basis der zweiten Wohneinheit."],
                   ["Kosten beziffert:", f"zwei Angebote mit Wärmepumpe, vergleichbar {t(br(A_ber))}–{t(br(B_ber))} Tsd. € brutto."]]},
                {"titel": "Schwächen", "punkte": [
                   ["Energie:", "Effizienzklasse G, 244,19 kWh/(m²·a), Ölheizung."],
                   ["Mengen offen:", "KG und OG nur teilweise bemaßt, Wohnfläche nicht bestätigt."],
                   ["Noch unverbindlich:", "A ist ein erster Entwurf ohne EH-Varianten und zweite Wohneinheit, B ein Richtwert."]]},
                {"titel": "Chancen", "akzent": True, "punkte": [
                   ["Energetischer Sprung:", "von G auf Effizienzhaus 70 oder 55; EH 55 kostet bei B nur 23.623,55 € brutto mehr."],
                   ["Zweite Wohneinheit:", "Raum für Mehrgenerationen, Homeoffice oder Vermietung."],
                   ["Wettbewerb:", "Angebot C folgt; Förderfähigkeit über Energieberatung prüfen."]]},
                {"titel": "Risiken", "punkte": [
                   ["Befund:", f"Bedarfsleistungen bis {e(br(BEDARF_B))} brutto (Tragwerk, Schadstoffe, Kellerabdichtung)."],
                   ["Genehmigung:", "zweite Wohneinheit baugenehmigungspflichtig (§ 59 BauO Bln, Stand 12/2026)."],
                   ["Vertrag:", "A bindet den Vertrag an eine Förderzusage; Endpreis erst nach Aufmaß."]]}]}],
  "quelle": "Keine Referenz- oder Bonitätsprüfung der Baupartner; kein Angebot ist als passender Endpreis bestätigt. Die künftigen Eigentümer beauftragen direkt; GRENFORD übernimmt keine Bauleitung und keine Abnahme."})

# ---------------- Anhang
S.append({"modul": "kontakt", "id": "kontakt", "bereich": "nach", "bild": "haus.jpg", "bild_pos": "60% center", "kopf": "Nächster Schritt &amp; Kontakt",
  "claim": ["Ein Haus,", "zwei Wohnungen,", "ein Plan"], "dachzeile": "Das Vorhaben gemeinsam umsetzen", "titel": ["Gemeinsam", "weiterplanen"],
  "box_label": "Ihr Ansprechpartner", "box_titel": "Marco Kaimann, Founder &amp; Strategic Advisor",
  "schritte": [["Konzept vorstellen", "Gern erläutere ich Ihren Kaufinteressenten das Konzept, die Varianten EH 70 und EH 55 und die zweite Wohneinheit – persönlich oder per Videocall."],
               ["Besichtigung und Aufmaß", "Ich stimme die Termine mit Ihnen und allen drei Baupartnern ab; danach liegen belastbare Mengen und Befunde vor."],
               ["Angebotsupdate", "Mit dem Angebot von C und den überarbeiteten Angeboten von A und B folgt das zweite Memo – auf Wunsch zugeschnitten auf die Ziele eines Käufers."]]})
S.append({"modul": "ueber", "id": "ueber", "bereich": "nach", "bild": "haus.jpg", "bild_pos": "center"})
S.append({"modul": "recht", "id": "recht", "bereich": "nach", "dachzeile": "GRENFORD Projects · Villa Schreber", "schrift": 8.8, "zeile": 12.8,
  "intro": ["Dieses Memo zeigt Kaufinteressenten den Sanierungsaufwand. Woher die Zahlen stammen, welche Rollen gelten und wie Sie das Memo nutzen dürfen, ist hier offengelegt.",
            "Es ersetzt keine Rechts-, Steuer-, Energie- oder Bauberatung und enthält keine Referenz- oder Bonitätsprüfung der Baupartner."],
  "bloecke": [["Kosten und Beratung", "Makler und Kaufinteressenten zahlen GRENFORD kein Honorar. Auch nach der Entscheidung für eine Baufirma bleibt die Beratung kostenlos; ich begleite die künftigen Eigentümer bis zur Fertigstellung. GRENFORD wird für die Vermittlung vom beauftragten Baupartner vergütet. Ob und wen sie beauftragen, entscheiden allein die künftigen Eigentümer."],
              ["Angebote und Auswertung", "Preise, Mengen und Leistungen stammen aus Angebot A (04.12.2026, erster Entwurf), Kostenindikation B (10.12.2026) und dem GRENFORD-LV Rev. 09. Kostengruppen, Bereinigungen und Einschätzung sind GRENFORD-Auswertungen. Statik, Bauzustand, Schadstoffe, Genehmigungen und Förderfähigkeit sind nicht geprüft. Verbindlich ist nur das jeweilige Angebot bzw. der Bauvertrag."],
              ["Rolle und Verantwortung", "Die künftigen Eigentümer beauftragen die Baufirma direkt. Angebot, Bauausführung, Gewährleistung und Haftung liegen bei der Baufirma; Zahlungen laufen nur zwischen Bauherr und Baufirma. GRENFORD übernimmt keine Bauleitung und keine Abnahme. Das Memo ist kein Bestandteil des Kaufvertrags und keine Beschaffenheitsangabe zum Objekt."],
              ["Vertraulichkeit und Urheberrecht", "Dieses Memo ist für den beauftragten Makler und dessen Kaufinteressenten erstellt; die Weitergabe an ernsthafte Kaufinteressenten und deren Berater ist ausdrücklich erlaubt. Inhalt, Gestaltung, Texte, Diagramme und Auswertungen sind urheberrechtlich geschützt (© GRENFORD). Eine Weitergabe an Baufirmen oder eine Veröffentlichung ist nur mit Zustimmung zulässig."]]})
S.append({"modul": "agb", "id": "agb", "bereich": "nach", "datei": "agb_projects.html", "teilung": [2, 4], "dachzeile": "GRENFORD Projects · Renovation Memo",
  "stil": "font-size:8.4pt;line-height:11.6pt"})

json.dump({"meta": meta, "kosten": {"einheiten": []}, "seiten": S}, open(OUT, 'w'), ensure_ascii=False, indent=1)
print(len(S), 'Seiten', 'A_ber', round(A_ber, 2), 'B_ber', round(B_ber, 2))
