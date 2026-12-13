"""Builds the downloadable Excel templates of the playbook.

One workbook per chapter (public/vorlagen/kapitel-XX-*.xlsx) and one workbook with all templates
(public/vorlagen/playbook-vorlagen-alle.xlsx). Templates are empty on purpose; the filled case example is on the website.
Decision aids are built from src/data/entscheidungen/*.json, so they stay in sync with the website.

Run:  uvx --with openpyxl python scripts/vorlagen.py
"""

import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "vorlagen"
DATA = ROOT / "src" / "data" / "entscheidungen"

# Value lists used for drop-downs (items must not contain commas).
JA_NEIN = ["ja", "nein"]
JA_TEIL_NEIN = ["ja", "teilweise", "nein"]
TMH = ["tief", "mittel", "hoch"]
BELEG = ["Beleg", "Annahme"]
FELD = ["eng einbinden", "zufriedenstellen", "informieren", "beobachten"]
PERSPEKTIVE = ["Nutzende und Betroffene", "Mitwirkende", "Entscheidende", "Grenzen Setzende", "Externe"]
WIDERSTAND = ["Nicht-Wissen", "Nicht-Können", "Nicht-Wollen", "Nicht-Dürfen", "Nicht-Müssen"]
SPANNUNGSFELDER = [
    "Stabilität und Veränderung",
    "Einheitlichkeit und individuelle Unterstützung",
    "Effizienz und Verfahrensgerechtigkeit",
    "Innovation und Rechtssicherheit",
    "Offenheit und Datenschutz",
    "Geschwindigkeit und Beteiligung",
    "Standardisierung und föderale Autonomie",
]
WERTDIMENSIONEN = [
    "Zugänglichkeit und Inklusion",
    "Servicequalität",
    "Effizienz und Wirtschaftlichkeit",
    "Wirksamkeit",
    "Fairness und Gleichbehandlung",
    "Transparenz und Nachvollziehbarkeit",
    "Datenschutz und Sicherheit",
    "demokratische Teilhabe",
    "Vertrauen und Legitimität",
    "Nachhaltigkeit und Resilienz",
]
GESTALTUNGSFELDER = [
    "Strategic Alignment",
    "Kommunikation",
    "Stakeholder engagieren",
    "Mitarbeitende und Organisation befähigen",
    "Führen von Veränderung",
]
FUEHRUNGSHANDLUNGEN = ["Sinn vermitteln", "Vorleben", "Befähigen", "Erlauben", "Aufmerksamkeit lenken", "Anerkennen", "Entscheiden"]

BLUE = "3B6FB6"
HEAD_FILL = PatternFill("solid", fgColor="E3ECF7")
LABEL_FILL = PatternFill("solid", fgColor="F2F4F7")
THIN = Side(style="thin", color="B0B7C3")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")


def col(header, width=24, options=None):
    return {"header": header, "width": width, "options": options}


# Sheet types:
#   table: columns, optional first-column values (fixed rows), otherwise empty rows
#   form:  label/value pairs
#   decision: built from JSON
KAPITEL = [
    ("01", "transformationsnotwendigkeit", "1. Transformationsnotwendigkeit und Kontext", [
        {"name": "Problemsatz", "type": "form",
         "hint": "Wir wollen [was] für [wen] verändern, weil [Beleg]. Jetzt, weil [Anlass]. Wenn nichts geschieht, [Folge]. Beobachtungen und Annahmen getrennt kennzeichnen.",
         "fields": ["Was soll verändert werden?", "Für wen?", "Beleg (Beobachtung oder Annahme?)", "Anlass: Warum jetzt?", "Folge, wenn nichts geschieht", "Problemsatz als ganzer Satz"]},
        {"name": "Strategiebezug", "type": "table", "hint": "Nicht was eine Strategie enthält, sondern wo das eigene Problem in bestehenden Strategien vorkommt.",
         "columns": [col("Frage", 50), col("Antwort", 50), col("Quelle (Strategie, Dokument)", 30)],
         "rows": ["Welche Strategie benennt das Problem oder ein verwandtes Ziel?",
                  "Auf welche Vision, welche Werte und welches Handlungsfeld zahlt das Vorhaben ein?",
                  "Wer entscheidet und finanziert?",
                  "Welche Themen des Politikfelds Digitalpolitik sind berührt (z. B. Daten, Sicherheit, Interoperabilität)?"]},
        {"name": "Trendradar", "type": "table", "hint": "Welche Entwicklungen wirken auf das Problem, und wie nah sind sie?",
         "columns": [col("Trend", 40), col("Bereich", 16, ["Technik", "Gesellschaft", "Recht", "Politik"]), col("Nähe", 14, ["handeln", "vorbereiten", "beobachten"]),
                     col("Bedeutung für das Vorhaben", 45), col("Quelle", 25), col("Beleg oder Annahme", 16, BELEG)]},
        {"name": "Szenarien", "type": "form", "hint": "Eine wichtige, aber unsichere Entwicklung wählen und zwei Zukunftsbilder durchspielen.",
         "fields": ["Unsichere Entwicklung", "Szenario A: Sie tritt ein", "Szenario B: Sie tritt nicht ein", "Trägt das Vorhaben in beiden? (ja / nein, warum)", "Folgerung für das Vorhaben"]},
        {"name": "Exnovation", "type": "table", "hint": "Was soll bewusst beendet werden: ein Ablauf, ein Werkzeug, eine Gewohnheit?",
         "columns": [col("Was endet", 40), col("Wer verliert was", 40), col("Bis wann", 16), col("Was ersetzt es", 40)]},
        {"type": "decision", "file": "e1-tiefe-der-veraenderung"},
        {"name": "Rahmenblatt", "type": "table", "hint": "Den institutionellen Rahmen klären.",
         "columns": [col("Thema", 26), col("Frage", 50), col("Festhalten", 60)],
         "rows": [("Recht und Auftrag", "Auf welcher Grundlage beruht das Vorhaben? Was ist nicht verhandelbar?"),
                  ("Zuständigkeiten und Ebenen", "Wer entscheidet, wer setzt um? Was regelt eine übergeordnete Ebene, was die eigene Einheit?"),
                  ("Referenzrahmen", "Welche Prinzipien aus DVS, Tallinn und Berlin prägen das Zielbild?"),
                  ("Moore-Check", "Welcher öffentliche Wert entsteht? Wer gibt Rückendeckung? Haben wir die Mittel?")]},
        {"name": "Spannungsfeld-Check", "type": "table", "hint": "Für jedes Spannungsfeld prüfen, ob das Vorhaben es berührt. Gelöst wird es in Kapitel 3 und 4.",
         "columns": [col("Spannungsfeld", 42), col("Berührt?", 10, JA_NEIN), col("Wo im Vorhaben", 50), col("Weiter in", 16, ["Kapitel 3", "Kapitel 4"])],
         "rows": SPANNUNGSFELDER},
    ]),
    ("02", "anspruchsgruppen", "2. Anspruchsgruppen und Bedürfnisse", [
        {"name": "Stakeholder-Liste", "type": "table", "hint": "Entlang von fünf Perspektiven sammeln; Gruppen so konkret wie möglich benennen.",
         "columns": [col("Stakeholder", 34), col("Perspektive", 24, PERSPEKTIVE), col("Wie gefunden (Organigramm, Zuständigkeit, «Wen haben wir vergessen?»)", 45), col("Bemerkung", 35)]},
        {"name": "Analyseraster", "type": "table", "hint": "Alle Fragen beziehen sich auf das Vorhaben, nicht auf die Gruppe als Ganzes.",
         "columns": [col("Stakeholder", 24), col("Welche Aufgabe möchte die Gruppe erledigen?", 28), col("Welche Belastung erlebt sie?", 28),
                     col("Welchen Nutzen erwartet sie?", 28), col("Welche Rechte oder Pflichten bestehen?", 28), col("Welche Entscheidungen kann sie beeinflussen?", 28),
                     col("Welche Werte könnten gefährdet sein?", 28), col("Beleg oder Annahme", 14, BELEG)]},
        {"name": "Wissensrisiko", "type": "table", "hint": "Wer weiss heute etwas, das sonst niemand weiss, und wer geht wann?",
         "columns": [col("Wissen", 36), col("Wer weiss es?", 24), col("Wer geht wann?", 22), col("Wer übernimmt?", 24), col("Massnahme (dokumentieren, Tandem, Übergabe …)", 36)]},
        {"name": "Stakeholder-Map", "type": "table", "hint": "Einfluss: Wie stark kann die Gruppe das Vorhaben fördern oder blockieren? Interesse: Wie stark ist sie betroffen oder engagiert?",
         "columns": [col("Stakeholder", 30), col("Einfluss", 12, ["tief", "hoch"]), col("Interesse", 12, ["tief", "hoch"]), col("Feld", 18, FELD),
                     col("Bewusst hochgestuft?", 14, JA_NEIN), col("Begründung in einem Satz", 50)]},
        {"name": "Nutzerbedürfnisse", "type": "table", "hint": "Als [konkrete Personengruppe] muss ich [Aufgabe] erledigen können, damit [Zweck].",
         "columns": [col("Personengruppe", 24), col("Aufgabe", 32), col("Zweck", 32), col("Nutzerbedürfnis als ganzer Satz", 50), col("Beleg oder Annahme", 14, BELEG), col("Quelle (Gespräch, Beobachtung, Daten)", 28)]},
    ]),
    ("03", "zielbild", "3. Zielbild", [
        {"name": "Zielbild-Canvas", "type": "form", "hint": "Die Bausteine der Reihe nach bearbeiten; die Kurzform hat höchstens drei Sätze und gibt keine Lösung vor.",
         "fields": ["Ist-Zustand", "Soll-Zustand", "Wirkung", "Veränderung bei betroffenen Gruppen", "Qualitätsmerkmale", "Harte Rahmenbedingungen (nicht verhandelbar)",
                    "Weiche Rahmenbedingungen", "Bewusste Nicht-Zielsetzung", "Bewusste Unschärfe: wo, und bis wann aufgelöst?", "Zeithorizont", "Kurzform (höchstens drei Sätze)"]},
        {"name": "Rahmenbedingungen", "type": "table", "hint": "Hart: nicht verhandelbar. Weich: mit Aufwand veränderbar.",
         "columns": [col("Rahmenbedingung", 45), col("Bereich", 16, ["Rechtlich", "Organisatorisch", "Technisch", "Kulturell"]), col("Art", 10, ["hart", "weich"]), col("Folge für das Zielbild", 45)]},
        {"name": "Messkaskade", "type": "table", "hint": "Qualitätsmerkmal → überprüfbare Anforderung → Indikator. SMART-Prüfung für Anforderung und Indikator.",
         "columns": [col("Qualitätsmerkmal", 32), col("Überprüfbare Anforderung", 36), col("Indikator", 32), col("Ausgangswert", 16), col("Zielwert", 16), col("Bis wann", 14), col("Wer misst?", 18)]},
        {"name": "Zielbild-Check", "type": "table", "hint": "Das Zielbild vor dem Verabschieden prüfen.",
         "columns": [col("Kriterium", 18), col("Prüffrage", 60), col("Erfüllt?", 12, JA_TEIL_NEIN), col("Begründung", 45)],
         "rows": [("wünschenswert", "Löst das Zielbild ein Problem der Anspruchsgruppen und stiftet es einen öffentlichen Wert?"),
                  ("legitim", "Wird es von den Entscheidenden gestützt, und bleiben die nicht verhandelbaren Anforderungen gewahrt?"),
                  ("machbar", "Hat die Organisation die Kapazität, es umzusetzen?"),
                  ("überprüfbar", "Hat jedes Qualitätsmerkmal mindestens eine überprüfbare Anforderung und einen Indikator?"),
                  ("lösungsoffen", "Kommt das Zielbild ohne bestimmte Technologie oder Lösung aus?")]},
    ]),
    ("04", "werteversprechen", "4. Werteversprechen und Public Value", [
        {"name": "Priorisierung", "type": "table", "hint": "Anhand der Stakeholder-Map festlegen, welche Gruppen ein eigenes Werteversprechen erhalten.",
         "columns": [col("Anspruchsgruppe", 32), col("Feld in der Map", 18, FELD), col("Eigenes Versprechen?", 14, JA_NEIN), col("Umgang", 45)]},
        {"name": "Profil und Werte", "type": "table", "hint": "Profil aus der Analyse in Kapitel 2 übernehmen; Werte nach dem Value Wheel (Schwartz): angesprochen (+) und gefährdet (−).",
         "columns": [col("Anspruchsgruppe", 24), col("Aufgaben", 28), col("Belastungen", 28), col("Erwartungen", 28), col("Angesprochene Werte (+)", 24), col("Gefährdete Werte (−)", 24), col("Beleg oder Annahme", 14, BELEG)]},
        {"name": "Werteversprechen", "type": "table",
         "hint": "Für [Anspruchsgruppe] ermöglicht die Transformation [Nutzen oder Wirkung], indem [Veränderung], unter Wahrung der [nicht verhandelbaren Anforderungen].",
         "columns": [col("Anspruchsgruppe", 22), col("Werteversprechen (Formel)", 55), col("Preis", 26), col("Zusicherung", 26), col("Werte (+ / −)", 20), col("Indikator", 26),
                     col("Gütekriterien erfüllt?", 14, JA_TEIL_NEIN), col("Von einer Vertretung bestätigt?", 16, JA_NEIN)]},
        {"name": "Wertdimensionen", "type": "table", "hint": "Relevante Dimensionen bewerten, je mit einem Satz begründen und unsichere Annahmen markieren. Mindestens eine Dimension ehrlich auf «gefährdet» prüfen.",
         "columns": [col("Wertdimension", 34), col("Bewertung", 16, ["Kernnutzen", "gestärkt", "gewahrt", "gefährdet", "nicht relevant"]), col("Begründung in einem Satz", 50),
                     col("Unsichere Annahme?", 14, JA_NEIN), col("Massnahme (bei gefährdet)", 36)],
         "rows": WERTDIMENSIONEN},
        {"name": "Zielkonflikte", "type": "table", "hint": "Widersprüche zwischen Versprechen benennen und einen Umgang wählen.",
         "columns": [col("Zielkonflikt", 40), col("Beteiligte Gruppen", 26), col("Umgang", 26, ["Vorrang festlegen", "Gemeinsamer Kern und Spielraum", "Zeitlich staffeln", "Entscheiden lassen", "Bewusst offen lassen"]),
                     col("Entscheid", 40), col("Termin oder Meilenstein", 18)]},
    ]),
    ("05", "anforderungen", "5. Anforderungen", [
        {"name": "Anforderungsliste", "type": "table",
         "hint": "Eine Anforderung pro Zeile: «Die Lösung muss / soll / kann …». Qualitäts-Check: begründet, prüfbar, eindeutig, lösungsoffen, machbar, widerspruchsfrei.",
         "columns": [col("Nr.", 6), col("Anforderung", 50), col("Herkunft", 14, ["Bedürfnis", "Wert", "formal", "Zielbild"]),
                     col("Art", 18, ["funktional", "Nutzung und Zugang", "rechtlich", "organisational", "technisch", "sicherheitsbezogen", "wirkungsbezogen"]),
                     col("Priorität", 10, ["Muss", "Soll", "Kann"]), col("Prüfung", 18, ["Test", "Daten", "dokumentierte Prüfung"]), col("Prüfung konkret", 34),
                     col("begründet", 11, JA_NEIN), col("prüfbar", 11, JA_NEIN), col("eindeutig", 11, JA_NEIN), col("lösungsoffen", 11, JA_NEIN), col("machbar", 11, JA_NEIN), col("widerspruchsfrei", 11, JA_NEIN),
                     col("Widerspruch zu Nr.", 12), col("Kritischste?", 11, JA_NEIN)],
         "rows_empty": 25},
    ]),
    ("06", "vorgehen", "6. Vorhaben einordnen und Vorgehen wählen", [
        {"type": "decision", "file": "e2-fuehrungsform"},
        {"type": "decision", "file": "e3-vorgehensmodell"},
    ]),
    ("07", "governance", "7. Governance und Stakeholder-Management", [
        {"name": "Gremien", "type": "table", "hint": "Auftraggeber:in (genau eine Person, nicht zugleich Projektleitung), Lenkungsausschuss, Projektteam; bei Bedarf Sounding Board.",
         "columns": [col("Gremium", 24), col("Mitglieder", 40), col("Entscheidet oder empfiehlt?", 18, ["entscheidet", "empfiehlt", "berät"]), col("Rhythmus", 18)],
         "rows": ["Auftraggeber:in", "Lenkungsausschuss", "Projektteam", "Sounding Board"]},
        {"name": "AKV-Rollen", "type": "table", "hint": "Aufgaben, Kompetenzen und Verantwortung pro Rolle; Doppelrollen ausschliessen.",
         "columns": [col("Rolle", 24), col("Person", 22), col("Aufgaben", 40), col("Kompetenzen", 40), col("Verantwortung", 34)],
         "rows": ["Auftraggeber:in", "Projektleitung", "Fachliche Vertretung"]},
        {"name": "Handlungsspielraum", "type": "table", "hint": "Schriftlich festhalten, was das Projektteam ohne Rückfrage entscheiden darf.",
         "columns": [col("Das Projektteam entscheidet ohne Rückfrage über …", 55), col("Bleibt zwingend bei der Linie …", 55)]},
        {"name": "Eskalationstreppe", "type": "table", "hint": "Jede Stufe entscheidet innert einer vereinbarten Frist oder reicht weiter.",
         "columns": [col("Stufe", 8), col("Wer entscheidet", 34), col("Auslöser", 55), col("Frist", 16)],
         "rows": [("1", "Projektleitung"), ("2", "Auftraggeber:in, beraten durch den Lenkungsausschuss"), ("3", "Leitung der Organisation")]},
        {"name": "Stakeholder-Matrix", "type": "table", "hint": "Für jeden Stakeholder aus der Map: Beteiligungsform, Massnahme und verantwortliche Rolle. Zeitpunkte im Change-Plan (Kapitel 9).",
         "columns": [col("Stakeholder", 30), col("Feld", 18, FELD), col("Beteiligungsform", 18, ["informieren", "konsultieren", "mitwirken", "mitentscheiden"]), col("Massnahme", 50), col("Verantwortliche Rolle", 24)]},
        {"name": "Betrieb nach dem Projekt", "type": "table", "hint": "Jede Daueraufgabe vor Projektende einer Rolle in der Linie übergeben.",
         "columns": [col("Daueraufgabe", 26), col("Leitfrage", 55), col("Rolle in der Linie", 28), col("Person", 22), col("Rhythmus", 18)],
         "rows": [("Inhalte pflegen", "Wer ergänzt und korrigiert?"), ("Inhalte prüfen", "Sind sie noch aktuell und korrekt?"),
                  ("Löschen oder archivieren", "Was ist veraltet? Was ist geschäftsrelevant und muss nach Aufbewahrungsfristen abgelegt oder dem Archiv angeboten werden?"),
                  ("Struktur weiterentwickeln", "Wer entscheidet über Kategorien, Ablageorte und Regeln?"), ("Einführen", "Wer zeigt Neueintretenden, wo was liegt?")]},
    ]),
    ("08", "phasen-meilensteine", "8. Phasen und Meilensteine", [
        {"name": "Zeitplan", "type": "timeline", "hint": "Spalten = Monate oder Quartale. Meilensteine tragen in Zeitplan und Tabelle dieselben Nummern.",
         "rows": ["Phasen", "Arbeitsergebnisse", "Externe Termine und Abhängigkeiten", "Change und Beteiligung (Kapitel 9)", "Ressourcen und Budget", "Meilensteine"], "periods": 12},
        {"name": "Meilensteine", "type": "table", "hint": "Ein Meilenstein ist ein Entscheid: Ergebnis, Kriterium und wer entscheidet.",
         "columns": [col("Nr.", 6), col("Meilenstein", 26), col("Ergebnis, das vorliegen muss", 40), col("Entscheidungskriterium", 40), col("Entscheidet", 24), col("Termin", 14)]},
        {"name": "Meilenstein-Check", "type": "table", "hint": "An jedem Meilenstein drei Fragen; dann weiter, anpassen oder abbrechen.",
         "columns": [col("Meilenstein", 16), col("Ergebnisse da und Kriterium erfüllt?", 18, JA_TEIL_NEIN), col("Bringt der nächste Abschnitt das Zielbild näher, Anforderungen gewahrt?", 22, JA_TEIL_NEIN),
                     col("Mittel freigegeben und Betroffene vorbereitet?", 18, JA_TEIL_NEIN), col("Entscheid", 14, ["weiter", "anpassen", "abbrechen"]), col("Begründung", 45), col("Festgehalten in", 24)]},
        {"name": "Abhängigkeiten", "type": "table", "hint": "Kritisch ist eine Abhängigkeit, wenn ihr Fehlen das Ende verschiebt oder das Zielbild gefährdet.",
         "columns": [col("Abhängigkeit (… braucht …)", 45), col("Art", 22, ["fachlich", "technisch", "rechtlich-organisatorisch", "personell"]), col("Wer steuert sie?", 14, ["Vorhaben", "extern"]),
                     col("Wenn sie fehlt", 36), col("Massnahme", 36), col("Kritisch?", 10, JA_NEIN)]},
        {"name": "Risikoliste", "type": "table", "hint": "Risiken können eintreten, müssen aber nicht. An jedem Meilenstein nachführen.",
         "columns": [col("Risiko", 45), col("Wahrscheinlichkeit", 14, TMH), col("Auswirkung", 12, TMH), col("Strategie", 14, ["vermeiden", "vermindern", "überwälzen", "tragen"]),
                     col("Massnahme", 40), col("Verantwortlich", 20), col("Stand", 18)]},
    ]),
    ("09", "change-management", "9. Change Management", [
        {"name": "Impact und Readiness", "type": "table", "hint": "Skala: tief = kaum spürbar · mittel = einzelne Aufgaben ändern sich · hoch = die tägliche Arbeit oder Rolle ändert sich.",
         "columns": [col("Stakeholder", 28), col("Impact Aufbau", 12, TMH), col("Impact Ablauf", 12, TMH), col("Impact Verhalten", 12, TMH), col("Readiness", 12, TMH),
                     col("Wichtigste Widerstandsquelle", 20, WIDERSTAND), col("Strategie und Massnahme", 45), col("Mit Vertretung geprüft?", 14, JA_NEIN)]},
        {"type": "decision", "file": "e6-change-ansatz"},
        {"name": "Kommunikationsplan", "type": "table", "hint": "Wer erfährt was, über welchen Kanal, von wem, wann, und wie kommt die Rückmeldung zurück?",
         "columns": [col("Zielgruppe", 24), col("Kernbotschaft", 45), col("Kanal", 22), col("Absender", 20), col("Zeitpunkt (Meilenstein)", 16), col("Rückkanal", 26)]},
        {"name": "Change-Plan", "type": "table", "hint": "Fünf Gestaltungsfelder über drei Etappen. Jede Massnahme mit Meilenstein und verantwortlicher Rolle (Blatt Massnahmen).",
         "columns": [col("Gestaltungsfeld", 30), col("Change initiieren (Initialisierung)", 38), col("Change gestalten (Konzept bis Einführung)", 38), col("Change verankern (Abschluss und danach)", 38)],
         "rows": GESTALTUNGSFELDER},
        {"name": "Massnahmen", "type": "table", "hint": "Jede Massnahme des Change-Plans mit Meilenstein und verantwortlicher Rolle.",
         "columns": [col("Massnahme", 45), col("Gestaltungsfeld", 28, GESTALTUNGSFELDER), col("Etappe", 14, ["initiieren", "gestalten", "verankern"]),
                     col("Gegen Widerstandsquelle", 18, WIDERSTAND), col("Meilenstein", 12), col("Verantwortliche Rolle", 24)]},
    ]),
    ("10", "leadership-kultur", "10. Leadership und Kultur", [
        {"name": "Führungshandlungen", "type": "table", "hint": "Pro Rolle wenige beobachtbare Handlungen, je einem Meilenstein zugeordnet.",
         "columns": [col("Rolle", 26), col("Person", 22), col("Führungshandlung", 20, FUEHRUNGSHANDLUNGEN), col("Beobachtbar heisst …", 50), col("Wirkt gegen", 16, WIDERSTAND), col("Meilenstein", 12)]},
        {"name": "Kulturzielbild", "type": "table", "hint": "Kernsatz: «Von … zu …». Pro Ebene das gewünschte Verhalten und einen Hebel; festhalten, was bleibt.",
         "columns": [col("Ebene (nach Schein)", 28), col("Heute", 40), col("Künftig", 40), col("Hebel", 32)],
         "rows": ["Kernsatz: Von … zu …", "Sichtbar – Artefakte", "Gelebt – Werte und Normen", "Geglaubt – Grundannahmen", "Was bleibt"]},
    ]),
    ("11", "wirkung-messen", "11. Wirkung messen", [
        {"name": "Wirkungskette", "type": "table", "hint": "Pro Stufe ein bis zwei Indikatoren, mindestens einer für das Outcome. Den Impact beschreiben statt messen.",
         "columns": [col("Stufe", 12), col("Was geschieht?", 36), col("Indikator", 30), col("Ausgangswert", 14), col("Zielwert", 14), col("Quelle", 20), col("Prüfpunkt", 12), col("Wer misst?", 18)],
         "rows": ["Input", "Output", "Outcome", "Outcome", "Impact"]},
        {"name": "Lern-Check", "type": "table", "hint": "An jedem Meilenstein ausfüllen und den Entscheid festhalten.",
         "columns": [col("Frage", 55), col("Antwort", 60)],
         "rows": ["Meilenstein und Datum", "Was zeigen die Indikatoren im Vergleich zum Ausgangswert?", "Welche Annahmen haben sich bestätigt, welche nicht?",
                  "Gibt es unbeabsichtigte Wirkungen, positiv oder negativ?", "Was folgt daraus: weiterführen, anpassen oder stoppen?", "Wer entscheidet, und wo ist der Entscheid festgehalten?"]},
    ]),
]


# One small workbook per tool, for the download button next to each tool heading on the website.
# Key = file name in public/vorlagen/einzeln/, value = sheet names (as in KAPITEL) that belong to the tool.
EINZELN = {
    "01-problemsatz": ["Problemsatz"],
    "01-strategiebezug": ["Strategiebezug"],
    "01-trends-szenarien-exnovation": ["Trendradar", "Szenarien", "Exnovation"],
    "01-rahmenblatt": ["Rahmenblatt"],
    "01-spannungsfeld-check": ["Spannungsfeld-Check"],
    "02-analyseraster": ["Stakeholder-Liste", "Analyseraster"],
    "02-wissensrisiko": ["Wissensrisiko"],
    "02-stakeholder-map": ["Stakeholder-Map"],
    "02-nutzerbeduerfnisse": ["Nutzerbedürfnisse"],
    "03-zielbild-canvas": ["Zielbild-Canvas"],
    "03-rahmenbedingungen": ["Rahmenbedingungen"],
    "03-messkaskade": ["Messkaskade"],
    "03-zielbild-check": ["Zielbild-Check"],
    "04-priorisierung": ["Priorisierung"],
    "04-profil-und-werte": ["Profil und Werte"],
    "04-werteversprechen": ["Werteversprechen", "Zielkonflikte"],
    "04-wertdimensionen": ["Wertdimensionen"],
    "05-anforderungsliste": ["Anforderungsliste"],
    "07-gremien-und-rollen": ["Gremien", "AKV-Rollen", "Handlungsspielraum"],
    "07-eskalationstreppe": ["Eskalationstreppe"],
    "07-stakeholder-matrix": ["Stakeholder-Matrix"],
    "07-betrieb-nach-dem-projekt": ["Betrieb nach dem Projekt"],
    "08-zeitplan": ["Zeitplan"],
    "08-meilensteine": ["Meilensteine"],
    "08-meilenstein-check": ["Meilenstein-Check"],
    "08-abhaengigkeiten": ["Abhängigkeiten"],
    "08-risikoliste": ["Risikoliste"],
    "09-impact-und-readiness": ["Impact und Readiness"],
    "09-kommunikationsplan": ["Kommunikationsplan"],
    "09-change-plan": ["Change-Plan", "Massnahmen"],
    "10-fuehrungshandlungen": ["Führungshandlungen"],
    "10-kulturzielbild": ["Kulturzielbild"],
    "11-wirkungskette": ["Wirkungskette"],
    "11-lern-check": ["Lern-Check"],
}


def add_validation(ws, options, col_idx, first_row, last_row):
    letter = get_column_letter(col_idx)
    dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True)
    dv.error = "Bitte einen Wert aus der Liste wählen."
    dv.add(f"{letter}{first_row}:{letter}{last_row}")
    ws.add_data_validation(dv)


def title_block(ws, title, hint, ncols):
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=14, color=BLUE)
    ws["A2"] = hint
    ws["A2"].font = Font(italic=True, color="555555")
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max(ncols, 2))
    ws.row_dimensions[2].height = 34


def style_cell(cell, header=False, label=False):
    cell.border = BORDER
    cell.alignment = WRAP
    if header:
        cell.font = Font(bold=True)
        cell.fill = HEAD_FILL
    elif label:
        cell.fill = LABEL_FILL


def page_setup(ws):
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "4:4"


def build_table(ws, spec):
    cols = spec["columns"]
    title_block(ws, spec["title"], spec["hint"], len(cols))
    for i, c in enumerate(cols, start=1):
        cell = ws.cell(row=4, column=i, value=c["header"])
        style_cell(cell, header=True)
        ws.column_dimensions[get_column_letter(i)].width = c["width"]
    rows = spec.get("rows")
    n = len(rows) if rows else spec.get("rows_empty", 15)
    for r in range(n):
        values = rows[r] if rows else ()
        if isinstance(values, str):
            values = (values,)
        for i in range(len(cols)):
            v = values[i] if i < len(values) else None
            style_cell(ws.cell(row=5 + r, column=i + 1, value=v), label=v is not None)
        ws.row_dimensions[5 + r].height = 45
    for i, c in enumerate(cols, start=1):
        if c["options"]:
            add_validation(ws, c["options"], i, 5, 4 + n)
    ws.freeze_panes = "B5" if len(cols) > 4 else "A5"
    page_setup(ws)


def build_form(ws, spec):
    title_block(ws, spec["title"], spec["hint"], 2)
    ws.column_dimensions["A"].width = 40
    ws.column_dimensions["B"].width = 100
    for i, h in enumerate(("Feld", "Eintrag"), start=1):
        style_cell(ws.cell(row=4, column=i, value=h), header=True)
    for r, f in enumerate(spec["fields"]):
        style_cell(ws.cell(row=5 + r, column=1, value=f), label=True)
        style_cell(ws.cell(row=5 + r, column=2))
        ws.row_dimensions[5 + r].height = 60
    page_setup(ws)


def build_timeline(ws, spec):
    periods = spec["periods"]
    title_block(ws, spec["title"], spec["hint"], periods + 1)
    ws.column_dimensions["A"].width = 30
    style_cell(ws.cell(row=4, column=1, value="Ebene"), header=True)
    for p in range(periods):
        style_cell(ws.cell(row=4, column=2 + p, value=f"Periode {p + 1}"), header=True)
        ws.column_dimensions[get_column_letter(2 + p)].width = 16
    for r, name in enumerate(spec["rows"]):
        style_cell(ws.cell(row=5 + r, column=1, value=name), label=True)
        for p in range(periods):
            style_cell(ws.cell(row=5 + r, column=2 + p))
        ws.row_dimensions[5 + r].height = 45
    ws.freeze_panes = "B5"
    page_setup(ws)


def build_decision(ws, e):
    opts = e["optionen"]
    if e["typ"] == "fragenfolge":
        hint = "Die Fragen der Reihe nach beantworten: Das erste «Ja» entscheidet; bei «Nein» weiter mit der nächsten Frage. Zusatzfragen gelten zusätzlich."
        title_block(ws, e["titel"], hint, 4)
        heads = [("Frage", 60), ("Antwort", 12), ("Wenn ja", 26), ("Folge", 60)]
        for i, (h, w) in enumerate(heads, start=1):
            style_cell(ws.cell(row=4, column=i, value=h), header=True)
            ws.column_dimensions[get_column_letter(i)].width = w
        rows = [(f"{i + 1}. {f['frage']}", f["wennJa"]) for i, f in enumerate(e["fragen"])]
        if e.get("sonst"):
            rows.append((f"{len(e['fragen']) + 1}. Sonst", e["sonst"]))
        rows += [(f"Zusatzfrage: {f['frage']}", f["wennJa"]) for f in e.get("zusatzfragen", [])]
        for r, (frage, key) in enumerate(rows):
            vals = (frage, None, opts[key]["titel"], opts[key].get("folge"))
            for i, v in enumerate(vals, start=1):
                style_cell(ws.cell(row=5 + r, column=i, value=v), label=(i != 2))
            ws.row_dimensions[5 + r].height = 48
        add_validation(ws, JA_NEIN, 2, 5, 4 + len(rows))
        end = 5 + len(rows)
    else:
        pole = e["pole"]
        title_block(ws, e["titel"], "Pro Kriterium einschätzen, wohin das Vorhaben zeigt. Die Kriterien sind eine Entscheidungsgrundlage, keine Rechenregel.", 5)
        heads = [("Kriterium", 26)] + [(f"Spricht für {opts[p]['titel']}", 40) for p in pole] + [("Einschätzung", 18), ("Begründung", 40)]
        for i, (h, w) in enumerate(heads, start=1):
            style_cell(ws.cell(row=4, column=i, value=h), header=True)
            ws.column_dimensions[get_column_letter(i)].width = w
        for r, k in enumerate(e["kriterien"]):
            vals = [k["name"]] + [k[p] for p in pole] + [None, None]
            for i, v in enumerate(vals, start=1):
                style_cell(ws.cell(row=5 + r, column=i, value=v), label=v is not None)
            ws.row_dimensions[5 + r].height = 48
        add_validation(ws, [opts[p]["titel"].split(" (")[0] for p in pole] + ["unklar"], len(pole) + 2, 5, 4 + len(e["kriterien"]))
        end = 5 + len(e["kriterien"])
        if e.get("lesart"):
            ws.cell(row=end + 1, column=1, value="Lesart: " + e["lesart"].replace("**", "")).alignment = WRAP
            ws.merge_cells(start_row=end + 1, start_column=1, end_row=end + 1, end_column=len(heads))
            ws.row_dimensions[end + 1].height = 48
            end += 1
    r = end + 1
    style_cell(ws.cell(row=r, column=1, value="Entscheid"), header=True)
    style_cell(ws.cell(row=r, column=2))
    add_validation(ws, [o["titel"].split(" (")[0] for o in opts.values()], 2, r, r)
    style_cell(ws.cell(row=r + 1, column=1, value="Begründung"), header=True)
    style_cell(ws.cell(row=r + 1, column=2))
    ws.merge_cells(start_row=r + 1, start_column=2, end_row=r + 1, end_column=4)
    ws.row_dimensions[r + 1].height = 60
    style_cell(ws.cell(row=r + 2, column=1, value="Entschieden von / am"), header=True)
    style_cell(ws.cell(row=r + 2, column=2))
    page_setup(ws)


def sheet_specs(chapter_title, sheets):
    for s in sheets:
        if s["type"] == "decision":
            e = json.loads((DATA / f"{s['file']}.json").read_text(encoding="utf-8"))
            yield e["titel"].split(" –")[0] + " Entscheidungshilfe", {"type": "decision", "data": e}
        else:
            yield s["name"], {**s, "title": f"{chapter_title} · {s['name']}"}


def fill(ws, spec):
    t = spec["type"]
    if t == "decision":
        build_decision(ws, spec["data"])
    elif t == "form":
        build_form(ws, spec)
    elif t == "timeline":
        build_timeline(ws, spec)
    else:
        build_table(ws, spec)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    alle = Workbook()
    uebersicht = alle.active
    uebersicht.title = "Übersicht"
    uebersicht["A1"] = "Playbook Digitale Transformation im Wissensmanagement – alle Vorlagen"
    uebersicht["A1"].font = Font(bold=True, size=14, color=BLUE)
    uebersicht["A2"] = "Ein Blatt pro Vorlage. Anleitung und ausgefülltes Beispiel stehen im jeweiligen Kapitel auf der Website."
    uebersicht.column_dimensions["A"].width = 50
    uebersicht.column_dimensions["B"].width = 40
    style_cell(uebersicht.cell(row=4, column=1, value="Kapitel"), header=True)
    style_cell(uebersicht.cell(row=4, column=2, value="Blatt"), header=True)
    row = 5
    for nr, slug, chapter_title, sheets in KAPITEL:
        wb = Workbook()
        wb.remove(wb.active)
        for name, spec in sheet_specs(chapter_title, sheets):
            fill(wb.create_sheet(name[:31]), spec)
            full = f"{int(nr)} {name}"[:31]
            fill(alle.create_sheet(full), spec)
            style_cell(uebersicht.cell(row=row, column=1, value=chapter_title))
            style_cell(uebersicht.cell(row=row, column=2, value=full))
            row += 1
        wb.save(OUT / f"kapitel-{nr}-{slug}.xlsx")
    alle.save(OUT / "playbook-vorlagen-alle.xlsx")
    # single-tool workbooks
    einzeln = OUT / "einzeln"
    einzeln.mkdir(exist_ok=True)
    specs = {}
    for nr, slug, chapter_title, sheets in KAPITEL:
        for name, spec in sheet_specs(chapter_title, sheets):
            specs[name] = spec
            if spec["type"] == "decision":
                wb = Workbook()
                fill(wb.active, spec)
                wb.active.title = name[:31]
                wb.save(einzeln / f"{spec['data']['id']}-entscheidungshilfe.xlsx")
    for file, names in EINZELN.items():
        wb = Workbook()
        wb.remove(wb.active)
        for name in names:
            fill(wb.create_sheet(name[:31]), specs[name])
        wb.save(einzeln / f"{file}.xlsx")
    print("ok", len(KAPITEL), "chapter workbooks +", row - 5, "sheets in playbook-vorlagen-alle.xlsx")


if __name__ == "__main__":
    main()
