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

## Status (19 Oct 2026)

- Done and live: **4. Zielbild** and **5. Werteversprechen** (part due 18 Oct 2026).
- Overview page: knowledge-management focus, "Work in Progress" note, links professors to these two chapters.
- Other 8 chapters are placeholders (`Entwurf`). Chapter list is a first draft and may change.
- Chapter 3 "Anspruchsgruppen & Stakeholder" owns the Stakeholder-Map; Zielbild and Werteversprechen refer to it.

Decisions made:
- Chapter is called "Zielbild" (not "Vision / Zielbild").
- Sentence limit for the Zielbild: "höchstens drei Sätzen".
- Werteversprechen formula ends "unter Wahrung der [nicht verhandelbaren Anforderungen]"; the price section uses "Zusicherung".
- Course term is "Value Wheel" (Schwartz); Hedonismus is included (staff happiness matters; changed Nov 2026 after feedback).
- Text Claude drafts in `konzept/` is wrapped in `<!-- ▼ CLAUDE NEU -->` / `<!-- ▲ CLAUDE -->` markers so the user can edit it.
- `konzept/` may be public.

## Open points

- Feedback from Christian Geiger (23 Oct 2026, `konzept/Feedback_chapter1&2.txt`) is worked into both chapters
  (Nov 2026). Still open from it: graphics (user does them), chapter 3 Stakeholder (user is writing it).
- Zielbild: Werkzeuge & Vorlagen still lacks Stakeholder-Map and Transformations-Canvas (user researching).
- Map strategies table (eng einbinden / zufriedenstellen / …) has no source yet; usually attributed to Johnson &
  Scholes' version of Mendelow's matrix. Settle in chapter 3.
- Werteversprechen: what happens to groups that don't get their own value proposition (optional).
- Cosmetic: browser tab on the overview shows the site title twice.
- Later the playbook will be shaped by a real-world case and the repo may go private. GitHub Pages on a private
  repo needs a paid plan (GitHub Education is free with unibe.ch) – otherwise the site goes offline. Alternative:
  a separate private repo for the case material.
- Obsidian vault material: copy selected notes (convert wikilinks/callouts), don't link the vault.
- Workflow warnings (Node.js 20 actions deprecated) – harmless for now; update action versions some time.
