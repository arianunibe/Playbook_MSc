// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import rehypeSections from './src/plugins/rehype-sections.mjs';

// On GitHub Actions, derive the GitHub Pages URL and base path from the repository
// (e.g. https://<user>.github.io/Playbook_MSc/). Locally the site is served from "/".
const [owner, repo] = (process.env.GITHUB_REPOSITORY ?? '').split('/');

export default defineConfig({
	site: owner ? `https://${owner}.github.io` : undefined,
	base: repo ? `/${repo}` : '/',
	// Wraps chapter sections so each kind of section gets its own coloured stripe (see custom.css).
	markdown: { rehypePlugins: [rehypeSections] },
	integrations: [
		starlight({
			title: 'Playbook Wissensmanagement',
			logo: { src: './src/assets/logo.svg' },
			description:
				'Wiederverwendbarer Leitfaden für Transformationsprojekte im Wissensmanagement – MSc Digital Government, BFH',
			defaultLocale: 'root',
			locales: {
				root: { label: 'Deutsch', lang: 'de' },
			},
			customCss: ['./src/styles/custom.css'],
			// Page sections are shown in the left sidebar (SidebarWithToc) instead of a right-hand column.
			tableOfContents: false,
			components: { Sidebar: './src/components/SidebarWithToc.astro' },
			sidebar: [
				{ label: 'Einstieg', items: [{ label: 'Übersicht', link: '/' }] },
				{
					label: 'Teil 1 · Warum und wohin?',
					collapsed: true,
					items: [
						'kapitel/transformationsnotwendigkeit',
						'kapitel/anspruchsgruppen-stakeholder',
						'kapitel/zielbild',
						'kapitel/werteversprechen',
						'kapitel/anforderungen',
					],
				},
				{
					label: 'Teil 2 · Wie?',
					collapsed: true,
					items: [
						'kapitel/projektorganisation-vorgehen',
						'kapitel/governance-rollen',
						'kapitel/phasen-meilensteinplanung',
						'kapitel/change-management',
						'kapitel/leadership-kultur',
					],
				},
				{
					label: 'Abschluss',
					collapsed: true,
					items: [
						'kapitel/indikatoren-lernen',
						'kapitel/gestaltungsprinzipien-grenzen',
						'kapitel/glossar',
						'kapitel/quellen-ki-deklaration',
					],
				},
			],
		}),
	],
});
