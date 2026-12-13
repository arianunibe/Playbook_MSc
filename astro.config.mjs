// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// On GitHub Actions, derive the GitHub Pages URL and base path from the repository
// (e.g. https://<user>.github.io/Playbook_MSc/). Locally the site is served from "/".
const [owner, repo] = (process.env.GITHUB_REPOSITORY ?? '').split('/');

export default defineConfig({
	site: owner ? `https://${owner}.github.io` : undefined,
	base: repo ? `/${repo}` : '/',
	integrations: [
		starlight({
			title: 'Playbook Digitale Transformation im Wissensmanagement',
			description:
				'Wiederverwendbarer Leitfaden für Transformationsprojekte im Wissensmanagement – MSc Digital Government, BFH',
			defaultLocale: 'root',
			locales: {
				root: { label: 'Deutsch', lang: 'de' },
			},
			customCss: ['./src/styles/custom.css'],
			sidebar: [
				{ label: 'Einstieg', items: [{ label: 'Übersicht', link: '/' }] },
				{
					label: 'Teil 1 · Warum und wohin?',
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
					items: [
						'kapitel/indikatoren-lernen',
						'kapitel/gestaltungsprinzipien-grenzen',
						'kapitel/glossar',
						'kapitel/quellen-ki-deklaration',
					],
				},
				{ label: 'Theorie', collapsed: true, items: [{ autogenerate: { directory: 'theorie' } }] },
			],
		}),
	],
});
