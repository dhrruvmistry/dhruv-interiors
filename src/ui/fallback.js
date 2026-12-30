import { pictureOf } from '../data/projects.js';
/* A plain, readable version for browsers without 3D support. */
export function fallbackPage(el, projects, site) {
  document.body.dataset.view = 'plain'; document.body.classList.add('plain');
  const h = (t, a = {}, ...c) => { const e = document.createElement(t); Object.assign(e, a); e.append(...c); return e; };
  const main = h('main', {}, h('h1', { textContent: site.name }), h('p', { textContent: site.headline }));
  for (const p of projects) { const s = h('section', {}, h('h2', { textContent: p.name }), h('p', { textContent: (p.sample ? 'Sample project. ' : '') + p.type }), h('p', { textContent: p.story }));
    for (const r of p.rooms.filter(r => !r.closed)) { s.append(h('h3', { textContent: r.name }), h('p', { textContent: r.text })); (r.photos ?? []).forEach((f, i) => s.append(h('img', { src: pictureOf(p, f, false, document.documentElement.dataset.mode), alt: `${r.name}, photo ${i + 1}`, loading: 'lazy' }))); }
    main.append(s); }
  if (site.email) main.append(h('p', {}, h('a', { href: `mailto:${site.email}`, textContent: site.email })));
  el.append(main);
}
