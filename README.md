# Playbook Digitale Transformation

Ein wiederverwendbarer Leitfaden für Projekte der digitalen Transformation im Wissensmanagement – entstanden im Kurs
*Grundlagen Transformation* des MSc Digital Government (BFH).

Das Playbook enthält:

- **Schritt-für-Schritt-Anleitungen** pro Phase (Kapitel)
- **Theorieseiten**, die in den Kapiteln verlinkt sind
- **Meilensteine** pro Kapitel als interaktive Checkliste (Fortschritt wird lokal im Browser gespeichert)

Gebaut mit [Astro Starlight](https://starlight.astro.build) (Open Source, MIT).

## Projektstruktur

```
src/
├── content/docs/
│   ├── index.mdx          Startseite
│   ├── kapitel/           Kapitel (Schritt-für-Schritt-Anleitung + Meilensteine), .mdx
│   └── theorie/           Theorieseiten, .md
├── assets/images/         Bilder, die in Kapiteln und Theorie verwendet werden
├── components/            Web-Komponenten (z. B. Meilenstein-Checkliste)
└── styles/                Eigene CSS-Anpassungen
```

## Lokal starten

Voraussetzung: [Node.js](https://nodejs.org) (LTS).

```sh
npm install
npm run dev       # Entwicklungsserver auf http://localhost:4321
npm run build     # statische Seite nach dist/
```

## Inhalte hinzufügen

- **Neues Kapitel:** `src/content/docs/kapitel/titel.mdx` anlegen (Vorlage: ein bestehendes Kapitel kopieren).
  Reihenfolge über `sidebar.order` im Frontmatter. Dateinamen ohne Nummer, damit Links stabil bleiben, wenn Kapitel umsortiert werden.
- **Neue Theorieseite:** `src/content/docs/theorie/titel.md` anlegen.
- **Bilder/Diagramme:** in `src/assets/images/` ablegen. In Kapiteln (`.mdx`) über die Komponente `Figure` einbinden (Alt-Text und Bildunterschrift), in Theorieseiten (`.md`) als Markdown-Bild, z. B. `![Beschreibung](../../../assets/images/bild.png)`.
- **Meilensteine:** im Kapitel die Komponente `<Milestones id="titel" items={[...]} />` verwenden.
  Die `id` nicht mehr ändern, sonst geht gespeicherter Fortschritt verloren.

## Veröffentlichung

Jeder Push auf `main` wird per GitHub Actions gebaut und auf GitHub Pages veröffentlicht.

## Lizenz

- Inhalte (Texte, Bilder): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de) – siehe `LICENSE-CONTENT`
- Code: [MIT](LICENSE)
