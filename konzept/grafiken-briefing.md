# Briefing: Grafiken für das Playbook (Kapitel Zielbild und Werteversprechen)

Copy everything below the line into a new chat. Attach `zielbild.md` and `werteversprechen.md` from this folder as context.

---

## Context

I am writing a German-language playbook for digital transformation in **knowledge management in the public sector** (MSc Digital Government, BFH, Switzerland). It is published as an Astro Starlight website. I need concept diagrams for two chapters: **4. Zielbild** and **5. Werteversprechen**. The attached files contain the full chapter texts. Each chapter ends with milestones (completion criteria); the diagrams should help readers work through these milestones, not just decorate the page.

Please create the diagrams **one at a time**, in the order below. After each one, wait for my feedback before starting the next.

## General requirements (apply to every diagram)

- **Format:** a single self-contained SVG file (`<svg>` with `viewBox`, no external fonts, images or scripts). Text must be real `<text>` elements, not converted to paths, so I can still edit it.
- **Language:** all visible text in German, Swiss spelling (ss instead of ß, e.g. «Grösse», «Massstab»). Use the exact labels given below. Do not invent extra content.
- **Size and readability:** `viewBox` width 800. The page column on the website is about 700 px wide and shrinks to about 350 px on phones, so use **font size at least 18** in the viewBox, keep labels short and avoid long sentences inside the graphic.
- **Light and dark mode:** the website switches between a light and a dark background. Use a **transparent background**. Put all text on filled shapes (boxes, circles) with a fixed fill and a fixed, high-contrast text colour, so that it reads on both backgrounds. Lines and arrows outside boxes: mid-grey (#888) so they are visible on both.
- **Colours:** a calm, consistent palette across all diagrams. Suggested: blue #3b6fb6, teal #2a9d8f, amber #e9a23b, rose #c8553d, grey #6c757d, with light tints of these as box fills and dark text (#1a1a1a) on the tints. Do not rely on colour alone to carry meaning; also use labels or position.
- **Font:** `font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif"`.
- **Style:** flat, clean, no shadows, no 3D, no clip-art or icons unless they clearly help, rounded corners (rx 8).
- With each SVG, give me a **German alt text** (1–2 sentences) and a **German caption** (one short line).

## Diagram 1: Zielbild-Canvas (Kapitel Zielbild, Meilensteine 1–2)

**Purpose:** a fillable template that shows the building blocks of a Zielbild and how they lead to the short form. Readers will print it or copy it and fill it in.

**Content:**
- An outer frame labelled **«Rahmenbedingungen»**, with a small note on the frame: «hart: nicht verhandelbar · weich: mit Aufwand veränderbar».
- Inside the frame, five boxes connected left to right (or top to bottom) by arrows, each with a heading and a guiding question:
  1. **Ist-Zustand**: «Was ist das Problem heute?»
  2. **Soll-Zustand**: «Wie sieht der Umgang mit Wissen danach aus?»
  3. **Wirkung**: «Was bringt der Zustand wem?»
  4. **Veränderung bei Gruppen**: «Was ändert sich konkret für wen?»
  5. **Qualitätsmerkmale**: «Woran messen wir es, bis wann?»
- All five lead into a highlighted box below: **«Zielbild in höchstens drei Sätzen»** with three small checkmarks: «Zeitpunkt», «Wirkung», «Anspruchsgruppen», and a crossed-out item «keine Lösung».
- Leave visible empty space in each box so it works as a template.

## Diagram 2: Messkaskade (Kapitel Zielbild, Meilenstein 3 «Zielbild operationalisiert»)

**Purpose:** show how an abstract quality characteristic becomes a measurable indicator, using the chapter's running example.

**Content:** three steps from top to bottom (or left to right), each a box with a generic label and an example underneath:

| Stufe | Beispiel |
|---|---|
| **Qualitätsmerkmal** | «Neue Mitarbeitende arbeiten sich schneller ein» |
| **Überprüfbare Anforderung** | «Weniger Nachfragen zu Speicherorten» |
| **Indikator** | «Anzahl Nachfragemails zu Speicherorten pro Monat, Abnahme innerhalb von drei Monaten nach Einführung» |

- Below or beside the cascade, a small timeline: «Ist-Zustand (Ausgangswert)» → «Einführung» → «Messung nach 3 Monaten» → «Review-Termin».
- A small side note: «Prüfhilfe: SMART – spezifisch, messbar, zugeordnet, realistisch, terminiert».

## Diagram 3: Ablauf Werteversprechen (Kapitel Werteversprechen, alle vier Meilensteine)

**Purpose:** a road map at the top of the chapter that shows the steps and which milestone each step completes.

**Content:** six steps in a row (wrap to two rows if needed for readability), connected by arrows:

1. **Stakeholder-Map** («Wer bekommt ein Versprechen?»)
2. **Profil** («Aufgaben, Belastungen, Erwartungen»)
3. **Werte** («Was motiviert, was ist gefährdet?»)
4. **Formel** («Ein Satz pro Gruppe»)
5. **Preis** («Aufwand und Zusicherung»)
6. **Validierung** («Würde die Gruppe unterschreiben?»)

Group the steps under four milestone brackets or coloured bands:
- Meilenstein 1 «Anspruchsgruppen priorisiert»: step 1
- Meilenstein 2 «Profile erstellt»: steps 2–3
- Meilenstein 3 «Werteversprechen formuliert»: steps 4–5
- Meilenstein 4 «Werteversprechen validiert»: step 6

Add a small dashed arrow from step 6 back to step 4, labelled «bei Zielkonflikt anpassen».

## Diagram 4: Wertekreis nach Schwartz, angewendet auf Wissensmanagement (Kapitel Werteversprechen, Meilenstein 2)

**Purpose:** explain the theory (Schwartz, 2012) and show where resistance to a knowledge-management change comes from.

**Content:**
- A circle divided into **10 sectors**, in exactly this order clockwise (this order matters in the theory, do not change it):
  Selbststeuerung → Stimulation → Hedonismus → Erfolg → Macht → Sicherheit → Konformität → Tradition → Wohlwollen → Universalismus → (back to Selbststeuerung).
  Konformität and Tradition may share one sector (Tradition on the outside), as in Schwartz's original figure.
- An outer ring with the **four higher-order groups**:
  - **Offenheit für Veränderung**: Selbststeuerung, Stimulation
  - **Selbstverstärkung**: Erfolg, Macht
  - **Bewahrung**: Sicherheit, Konformität, Tradition
  - **Selbsttranszendenz**: Wohlwollen, Universalismus
  - **Hedonismus** sits on the border between Offenheit für Veränderung and Selbstverstärkung; show it as belonging partly to both.
- Two axes through the centre, labelled at both ends: «Offenheit für Veränderung ↔ Bewahrung» and «Selbstverstärkung ↔ Selbsttranszendenz». Note at the axes: «gegenüberliegende Werte stehen in Spannung».
- Short callouts outside the circle next to each group (typical concern in knowledge management):
  - Bewahrung: «Die gewohnte Ablage geht verloren»
  - Offenheit für Veränderung: «Die eigene Ordnung wird fremdbestimmt»
  - Selbstverstärkung: «Wer Wissen teilt, wird ersetzbar»
  - Selbsttranszendenz: «Teilen hilft dem Team – oft der stärkste Antrieb»
  - Hedonismus: «Frust durch ungewohnte Ablage»
- Small source line at the bottom: «nach Schwartz (2012)».

## Diagram 5: Die Formel als Bausteine (Kapitel Werteversprechen, Meilenstein 3)

**Purpose:** show the four parts of the value-proposition sentence and where each part comes from in the playbook. This connects the chapters.

**Content:**
- The formula as four coloured blocks in one row (wrap if needed):
  «Für **[Anspruchsgruppe]**» · «ermöglicht die Transformation **[Nutzen oder Wirkung]**» · «indem **[Veränderung]**» · «unter Wahrung der **[nicht verhandelbaren Anforderungen]**»
- Below each block, an arrow pointing up from its source:
  - Anspruchsgruppe ← «Stakeholder-Map (Kap. 3)»
  - Nutzen oder Wirkung ← «Wirkung im Zielbild (Kap. 4)»
  - Veränderung ← «Belastungen und Erwartungen aus dem Profil»
  - nicht verhandelbare Anforderungen ← «Rahmenbedingungen im Zielbild (Kap. 4)»
- Underneath, the example sentence with the same colour coding for each part:
  «Für **Neueintretende** ermöglicht die Transformation **einen schnellen und selbstständigen Einstieg**, indem **Vorlagen und Ansprechpersonen an einem bekannten Ort auffindbar sind**, unter Wahrung von **Datenschutz und Informationssicherheit**.»

## Diagram 6 (optional): Zwei Ebenen von Werten (Kapitel Werteversprechen, Abschnitt «Werte im öffentlichen Sektor»)

**Purpose:** answer the question whether Schwartz fits the public sector, by showing that two value levels are combined.

**Content:**
- An **inner circle** labelled «Individuelle Werte – Schwartz» with the four groups (Offenheit für Veränderung, Selbstverstärkung, Bewahrung, Selbsttranszendenz) and the note «für Anspruchsgruppen in der Organisation».
- An **outer ring** labelled «Öffentliche Werte – Meynhardt» with the four dimensions «moralisch-ethisch», «politisch-sozial», «utilitaristisch-instrumentell», «hedonistisch-ästhetisch», and the note «für den Beitrag gegenüber der Öffentlichkeit».
- Around the outside, four example public values (Jørgensen & Bozeman, 2007): «Rechtmässigkeit», «Transparenz», «Rechenschaft», «Gleichbehandlung».
- A small link note: «→ Qualitätsmerkmal ‹öffentlich verantwortbar›».
- Source line: «nach Schwartz (2012), Meynhardt (2009), Jørgensen & Bozeman (2007)».

## Diagram 7: Ablauf Zielbild (Kapitel Zielbild, alle vier Meilensteine) — added Nov 2026

**Purpose:** mirror of diagram 3 for chapter 4, placed at the top of the chapter: the steps and which milestone each completes.

**Content:** five steps — 1. **Ausgangslage** («Probleme erfassen, Gruppen einordnen»), 2. **Bausteine** («vom Ist-Zustand zu den Qualitätsmerkmalen»), 3. **Kurzform** («höchstens drei Sätze, keine Lösung»), 4. **Messung** («Merkmal → Anforderung → Indikator»), 5. **Verabschieden** («Freigabe und Review-Termin»). Milestone bands: M1 step 1, M2 steps 2–3, M3 step 4, M4 step 5. Dashed loop from step 5 via a note box «nach dem Review bei Bedarf anpassen» back to step 3.

## Diagram 8: Stakeholder-Map (Kapitel Anspruchsgruppen & Stakeholder) — added Nov 2026

**Purpose:** the Einfluss×Interesse quadrant that chapters 4 and 5 refer to, so the reference leads somewhere even while chapter 3 is a draft.

**Content:** four quadrants — eng einbinden (hoch/hoch), zufriedenstellen (hoch/tief), informieren (tief/hoch), beobachten (tief/tief) — each with its one-line meaning for the Werteversprechen. The five example groups (Datenschutz, Informatik, Abteilungsleitung, Mitarbeitende, Neueintretende) are placed as dots. Source line: «nach Mendelow (1981)».
