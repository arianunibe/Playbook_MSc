# Playbook MSc – context for Claude

Playbook for digital transformation in **knowledge management** projects, written in German, for the course
*Grundlagen Transformation* (MSc Digital Government, BFH). Owner: Arian (git: `arianunibe`).

- Live site: https://arianunibe.github.io/Playbook_MSc/ (GitHub Pages, deployed by `.github/workflows/deploy.yml` on every push to `main`)
- Repo: public. The user pushes with GitHub Desktop; Claude commits locally only.
- **Only the website link is submitted for grading**, so what is live is what gets graded.

## Workflow

1. The user writes each chapter concept in `konzept/<chapter>.md`. It is the original (single source of truth).
2. Claude turns it into `src/content/docs/kapitel/<chapter>.mdx`: same text and headings, examples as `:::note`,
   warnings as `:::caution`, milestones as `<Milestones>` with `{ label, details }` items (completion criteria).
3. Typo/grammar fixes are applied to **both** files. Content changes only after the user agrees.
4. Sources: APA style, links checked before adding.

Build: Node isn't on the Git Bash PATH; run npm from PowerShell after
`$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')`.

## Status (16 Nov 2026)

- Done and live: **4. Zielbild** and **5. Werteversprechen** (part due 18 Oct 2026).
- Overview page: knowledge-management focus, "Work in Progress" note, links professors to these two chapters,
  audience/usage paragraph (public administration, chapters build on each other, iteration is expected).
- Chapter structure realigned (16 Nov 2026) to the course's list of ten "Hilfen" (Entscheidungs-/Gestaltungshilfen).
  Visible chapters: 1 Anlass, 2 Kontext & Systemgrenzen, 3 Anspruchsgruppen & Stakeholder, 4 Zielbild,
  5 Werteversprechen, 6 Projektorganisation & Vorgehen, 7 Governance & Rollen, 8 Phasen- & Meilensteinplanung,
  9 Change Management, 10 Leadership & Kultur, 11 Indikatoren, Lernen und Anpassung. Chapters 6–10 are new
  placeholders with konzept/ skeletons (CLAUDE markers) awaiting the user's rework.
- Chapter 3 "Anspruchsgruppen & Stakeholder" owns the Stakeholder-Map; Zielbild and Werteversprechen refer to it.
- Full consistency review done (1 Nov 2026); fixes applied to both chapters, overview, README, SVGs.
- First theory page exists: `theorie/wertekreis-schwartz.md` (linked from Werteversprechen); `beispieltheorie.md`
  is `draft: true` (hidden on the live site).

Decisions made:
- Chapter is called "Zielbild" (not "Vision / Zielbild").
- Sentence limit for the Zielbild: "höchstens drei Sätzen".
- Werteversprechen formula ends "unter Wahrung der [nicht verhandelbaren Anforderungen]"; the price section uses "Zusicherung".
- Course term is "Value Wheel" (Schwartz); Hedonismus is included (staff happiness matters; changed Nov 2026 after feedback).
- Schwartz labels use the standard German terms: **Selbsterhöhung** (not Selbstverstärkung) and **Leistung**
  (not Erfolg) – in text and SVGs (decided 1 Nov 2026).
- The four criteria of a good Werteversprechen are called **Gütekriterien** (renamed from Qualitätsmerkmale to
  avoid collision with the Zielbild's Qualitätsmerkmale).
- The measurement chain is Qualitätsmerkmal → überprüfbare Anforderung → Indikator; explained in the Zielbild text.
- Example table in Werteversprechen has a "Preis und Zusicherung" column.
- Framing is "öffentliche Organisation" (public sector incl. universities), **not** "öffentliche Verwaltung":
  the user's examples come from their work at a public university; a verwaltungs-only framing falls short
  (decided 1 Nov 2026). The overview names the university origin of the running example.
- Text Claude drafts in `konzept/` is wrapped in `<!-- ▼ CLAUDE NEU -->` / `<!-- ▲ CLAUDE -->` markers so the user can edit it.
- `konzept/` may be public.
- Restructuring (16 Nov 2026): the ten course "Hilfen" map to chapters as follows – points 1+2 → ch. 6
  Projektorganisation & Vorgehen; point 3 → ch. 7 Governance & Rollen (replaces "Umsetzungslogik und
  Verantwortlichkeiten", file renamed to `governance-rollen.mdx`); point 4 → ch. 3 (in progress); point 5 → ch. 8
  Phasen- & Meilensteinplanung; points 6+7+8 → ch. 9 Change Management; points 9+10 → ch. 10 Leadership & Kultur.
  Numbers 3/4/5 stay stable (hardcoded in texts and `formel-bausteine.svg`); Indikatoren moved 10 → 11.
- Public-Value-Dimensionen, Anforderungen & Gestaltungsprinzipien and Risiken & Zielkonflikte are hidden
  (`draft: true`, numbers removed from titles), not deleted (16 Nov 2026). The two links to them in
  Werteversprechen were replaced by link-free wordings (Meynhardt via Werkzeuge & Vorlagen; Zielkonflikte
  resurface "bei der Planung der Umsetzung") – applied to both konzept and mdx.

## Open points

- konzept/ skeletons for chapters 6–10 (16 Nov 2026) are Claude drafts: Ziel der Phase, Hilfen, step outline,
  milestone ideas, theory candidates. Theory candidates (Stacey/Cynefin, HERMES, AKV/RACI, Prosci/ADKAR, Kotter,
  Lewin, Schein) are unverified suggestions – check against course material before citing; APA + link check applies.
- Chapter 7 Governance & Rollen: written 16 Nov 2026 from the user's five literature summaries in
  `C:\Users\aerus\organized\Order\University\Grundlagen Transformation\Literature\md` (Hegele & Stoll 2026
  Sammelband, HERMES 2022, SAFe 6.0, Singler & Guenduez 2025, PM-Guide video 2020 – all governance-focused).
  At the user's request (urgent ungraded interim submission) the .mdx went live WITHOUT the usual user edit of
  the konzept draft; konzept and mdx are in sync, overview links the chapter as "Zwischenstand". Sammelband
  chapter titles/authors were verified against the Springer table of contents (16 Nov 2026). Known soft spots
  for the user's later review: escalation deadlines (5 Arbeitstage / 2 Wochen) are Claude's suggestions, not
  sourced; the PM-Guide video is a practice source (could be backed by PRINCE2/PMI); candidate graphics
  (Eskalationstreppe, Gremienübersicht) not yet in grafiken-briefing.md. Chapters 6, 8, 9, 10 still have no sources.
- Feedback from Christian Geiger (23 Oct 2026, `konzept/Feedback_chapter1&2.txt`) is worked into both chapters
  (Nov 2026). Still open from it: chapter 3 Stakeholder (user is writing it).
- Diagrams: eight SVGs from `konzept/grafiken-briefing.md` are in `src/assets/images/`, embedded via
  `src/components/Figure.astro` (alt + caption). Nos. 7 (Ablauf Zielbild) and 8 (Stakeholder-Map, sits in the
  chapter-3 placeholder) added 1 Nov 2026. Awaiting the user's review.
- Transformations-Canvas: removed from the Zielbild milestone for now (user still researching); re-add to
  milestone 1 and Werkzeuge & Vorlagen once settled.
- Map strategies table (eng einbinden / zufriedenstellen / …): the map itself is now provisionally cited as
  "nach Mendelow, 1981"; the strategies' source is still to settle in chapter 3 (Johnson & Scholes?).
- Chapter numbers are hardcoded in titles AND inside `formel-bausteine.svg` ("Kap. 3", "Kap. 4") – update the SVG
  too if chapters are renumbered.
- Printable/downloadable templates (Zielbild-Canvas as PDF, Werteversprechen table) would strengthen the tool
  character – proposed, not yet decided.
- Later the playbook will be shaped by a real-world case and the repo may go private. GitHub Pages on a private
  repo needs a paid plan (GitHub Education is free with unibe.ch) – otherwise the site goes offline. Alternative:
  a separate private repo for the case material.
- Obsidian vault material: copy selected notes (convert wikilinks/callouts), don't link the vault.
- Workflow warnings (Node.js 20 actions deprecated) – harmless for now; update action versions some time.
