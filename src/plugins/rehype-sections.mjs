/**
 * Wraps every chapter section (an h2 and everything up to the next h2) in
 * <section class="pb-section pb-section--<type>">, so CSS can mark the section type
 * with a coloured stripe. Pages without known section headings stay unchanged.
 */
const TYPES = [
	['Kurz erklärt', 'theorie'],
	['So gehen wir vor', 'schritte'],
	['Werkzeug', 'werkzeug'],
	['Beispiel aus dem Anwendungsfall', 'beispiel'],
	['Typische Fehler', 'fehler'],
	['Prüfen und weiter', 'pruefen'],
	['Quellen', 'quellen'],
];

const textOf = (node) =>
	node.type === 'text' ? node.value : (node.children ?? []).map(textOf).join('');

const findH2 = (node) => {
	if (node.type !== 'element') return null;
	if (node.tagName === 'h2') return node;
	if (node.tagName === 'div') return (node.children ?? []).find((c) => c.type === 'element' && c.tagName === 'h2') ?? null;
	return null;
};

export default function rehypeSections() {
	return (tree) => {
		const out = [];
		let current = null;
		let found = false;
		for (const node of tree.children) {
			const h2 = findH2(node);
			if (h2) {
				const text = textOf(h2).trim();
				const type = TYPES.find(([start]) => text.startsWith(start))?.[1];
				if (type) {
					found = true;
					current = {
						type: 'element',
						tagName: 'section',
						properties: { className: ['pb-section', `pb-section--${type}`] },
						children: [node],
					};
					out.push(current);
					continue;
				}
				current = null;
			}
			if (current) current.children.push(node);
			else out.push(node);
		}
		if (found) tree.children = out;
	};
}
