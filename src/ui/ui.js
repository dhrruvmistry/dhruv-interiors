import gsap from 'gsap';
import { TOTAL_FLOORS } from '../data/projects.js';
import { site } from '../data/site.js';

const el = (html) => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

export class UI {
  constructor(app) {
    this.app = app; this.marks = []; const root = $('#ui'), byFloor = n => app.projects.find(p => p.floor === n); this.byFloor = byFloor;
    root.append(el(`<header class="bar"><a class="mark" href="#/">${esc(site.name)}</a><div class="acts"><button class="wide" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="open" d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><path class="shut" d="M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5"/></svg><span>Full view</span></button><button class="mode" type="button" role="switch"><svg viewBox="0 0 24 24" aria-hidden="true"><defs><mask id="moon"><rect width="24" height="24" fill="#fff"/><circle class="bite" cx="17" cy="8" r="6.4" fill="#000"/></mask></defs><circle class="orb" cx="12" cy="12" r="5" mask="url(#moon)"/><g class="rays"><path d="M12 2v2.4M12 19.6V22M2 12h2.4M19.6 12H22M4.9 4.9l1.7 1.7M17.4 17.4l1.7 1.7M4.9 19.1l1.7-1.7M17.4 6.6l1.7-1.7"/></g></svg><span></span></button><button class="enq" type="button">Enquire</button></div></header>`));
    root.append(el(`<main class="home"><h1>${esc(site.headline)}</h1><p class="lead"><span class="fine">From scratch to the finished home. Choose a floor to go inside.</span><span class="coarse">From scratch to the finished home. Tap a floor to go inside.</span></p><button class="cta" type="button"></button></main>`));
    root.append(el(`<nav class="floors" aria-label="Floors"><ol>${Array.from({ length: TOTAL_FLOORS }, (_, i) => { const n = TOTAL_FLOORS - i, p = byFloor(n); return `<li><button type="button" data-n="${n}" ${p ? '' : 'aria-disabled="true"'}><b>${n}</b><span>${p ? esc(p.name) : 'Coming soon'}</span></button></li>`; }).join('')}</ol></nav>`));
    root.append(this.$tag = el('<div class="tag" aria-hidden="true"><b></b><div><strong></strong><span></span></div></div>'), this.$rtag = el('<div class="rtag" aria-hidden="true"></div>'), this.$marks = el('<div class="marks"></div>'));
    root.append(this.$panel = el('<aside class="panel" aria-label="Project" tabindex="-1"></aside>'));
    root.append(this.$room = el(`<section class="room" aria-label="Room"><div class="r-title"><h2 tabindex="-1"></h2><p></p><p class="variant" hidden></p></div><div class="r-tools"><button class="back" type="button" aria-label="Back to the plan">Plan</button><div class="pick"><button class="now" type="button" aria-haspopup="true" aria-expanded="false" aria-controls="rooms"><span></span><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 7.5 6 4l3.5 3.5"/></svg></button><ul id="rooms" aria-label="Rooms" hidden></ul></div><div class="shots" hidden><button type="button" data-d="-1" aria-label="Previous photo">←</button><span></span><button type="button" data-d="1" aria-label="Next photo">→</button></div></div></section>`));
    root.append(this.$note = el('<div class="note" role="dialog" aria-label="Design note" hidden><button type="button" aria-label="Close note">×</button><h3></h3><p></p></div>'), this.$wait = el('<p class="wait" role="status" hidden>Opening the home…</p>'), this.$live = el('<p class="sr" aria-live="polite"></p>'));
    const first = app.projects[0], cta = $('.cta'); cta.textContent = `Open floor ${first.floor}`; cta.onclick = () => app.nav({ project: first.id });
    $$('.floors button').forEach(b => { const n = +b.dataset.n, p = byFloor(n); b.onmouseenter = b.onfocus = () => app.hoverFloor(n); b.onmouseleave = b.onblur = () => app.hoverFloor(null); b.onclick = () => p && app.nav({ project: p.id }); });
    $('.room .back').onclick = () => app.nav({ project: app.where().project });
    $$('.shots button').forEach(b => b.onclick = () => app.photo(+b.dataset.d));
    this.picker();
    $('.note button').onclick = () => this.closeNote(true);
    $('.wide').onclick = () => app.full();
    $('.mode').onclick = () => app.turn(); this.mode();
    this.enquire(root);
  }
  title({ project, room }) { const p = this.app.projects.find(x => x.id === project), r = p?.rooms.find(x => x.id === room); document.title = [r?.name, p?.name, site.name].filter(Boolean).join(', '); }
  mode() { const night = this.app.mode() === 'night', b = $('.mode'); b.setAttribute('aria-checked', night); b.setAttribute('aria-label', 'Night'); $('span', b).textContent = night ? 'Night' : 'Day'; }
  full(on) { $('.wide span').textContent = on ? 'Exit full view' : 'Full view'; $('.wide').setAttribute('aria-label', on ? 'Exit full view' : 'Full view'); this.closeNote(); this.say(on ? 'Full view. Press Escape to go back.' : 'Full view closed.'); }
  // each number stands beside its real floor on the tower
  placeFloors(pic, tall) { if (tall) return; this.$li ??= $$('.floors li'); let edge = 0; for (const s of Object.values(pic.shapes)) for (const q of s) edge = Math.max(edge, q[0]); const x = Math.min(innerWidth - 250, pic.toScreen([edge, 0])[0] + 34);
    this.$li.forEach(li => { const n = li.firstElementChild.dataset.n, c = pic.centre(n); if (c) li.style.transform = `translate(${x.toFixed(1)}px,${pic.toScreen(c)[1].toFixed(1)}px)`; }); }
  leave() { this.pick(false); this.tag(null); this.roomTag(null); this.closeNote(); this.setMarks([]); }
  wait(on) { this.$wait.hidden = !on; }
  say(t) { this.$live.textContent = t; }
  // after keyboard travel, move focus into the view that just opened
  focus(node, tries = 40) { if (!this.usedKeys || !tries) return; node.focus({ preventScroll: true }); if (document.activeElement !== node) requestAnimationFrame(() => this.focus(node, tries - 1)); }   // a view cannot take focus until it has faded in

  showBuilding() { this.say('Building. Choose a floor.'); this.focus($('.cta')); }
  markFloor(n) { $$('.floors button').forEach(b => b.classList.toggle('on', +b.dataset.n === n)); }
  tag(n, e) { const t = this.$tag; if (!n || !e) return t.classList.remove('on'); const p = this.byFloor(n); $('b', t).textContent = n; $('strong', t).textContent = p ? p.name : 'Coming soon'; $('span', t).textContent = p ? p.type : 'Next project'; t.classList.toggle('soon', !p); t.classList.add('on'); this.follow(t, e); }
  roomTag(r, e, p) { const t = this.$rtag; if (!r || !e) { $$('.panel li button').forEach(b => b.classList.remove('hi')); return t.classList.remove('on'); } if (this.tagged !== r) { this.tagged = r; const src = p && this.app.thumb(p, r); t.textContent = ''; t.classList.toggle('pic-tag', !!src); if (src) { const i = new Image(); i.src = src; i.alt = ''; t.append(i); } t.append(r.name); } t.classList.toggle('soon', !!r.closed); t.classList.add('on'); this.follow(t, e); $$('.panel li button').forEach(b => b.classList.toggle('hi', b.dataset.room === r.id)); }
  follow(t, e) { const w = t.offsetWidth, h = t.offsetHeight; t.style.transform = `translate(${Math.max(8, Math.min(innerWidth - w - 8, e.clientX + 20))}px,${e.clientY + 24 + h > innerHeight ? e.clientY - h - 14 : e.clientY + 22}px)`; }

  showPlan(p, centres) {
    const open = p.rooms.filter(r => !r.closed);
    this.$panel.classList.toggle('many', open.length > 7); this.$panel.innerHTML = `${''}<h2>${esc(p.name)}</h2><p class="type">Floor ${p.floor}. ${esc(p.type)}${p.sample ? '<b class="sample">Sample project</b>' : ''}</p><dl>${Object.entries(p.facts).map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl><p class="story">${esc(p.story)}</p><ul>${open.map(r => `<li><button type="button" data-room="${r.id}">${esc(r.name)}</button></li>`).join('')}</ul><button class="back" type="button">Back to building</button>`;
    $$('li button', this.$panel).forEach(b => { const r = open.find(x => x.id === b.dataset.room); b.onclick = () => this.app.nav({ project: p.id, room: r.id }); b.onmouseenter = b.onfocus = () => this.app.hoverRoom(r); b.onmouseleave = b.onblur = () => this.app.hoverRoom(null); });
    $('.back', this.$panel).onclick = () => this.app.nav({});
    this.setMarks(open.filter(r => centres[r.id]).map(r => ({ at: centres[r.id], label: r.name, room: true, over: on => this.app.hoverRoom(on ? r : null), go: () => this.app.nav({ project: p.id, room: r.id }) })));
    this.say(`${p.name}, seen from above. ${open.length} rooms to enter.`); this.focus(this.$panel);
  }

  showRoom(p, r) {
    $('.r-title h2').textContent = r.name; $('.r-title p').textContent = r.text;
    const list = $('#rooms'); $('.now span').textContent = r.name; $('.now').setAttribute('aria-label', `${r.name}. Choose another room`); list.innerHTML = '';
    p.rooms.filter(x => !x.closed).forEach(x => { const li = el(`<li><button type="button" ${x.id === r.id ? 'aria-current="true"' : ''}>${esc(x.name)}</button></li>`); li.firstElementChild.onclick = () => { this.pick(false); if (x.id !== r.id) this.app.nav({ project: p.id, room: x.id }); }; list.append(li); });
    this.say(`${r.name}. ${r.text}`); this.focus($('.r-title h2'));
  }
  // the room menu opens upwards from one small button
  pick(on, back) { const l = $('#rooms'), b = $('.now'); if (l.hidden === !on) return; l.hidden = !on; b.setAttribute('aria-expanded', on); if (on) $('[aria-current]', l)?.focus({ preventScroll: false }); else if (back) b.focus({ preventScroll: true }); }
  picker() {
    const l = $('#rooms'), b = $('.now'); b.onclick = () => this.pick(l.hidden);
    addEventListener('pointerdown', e => { if (l.hidden || e.target.closest('.pick')) return; this.pick(false); const eat = c => { if (c.target.closest('#stage')) { c.stopPropagation(); c.preventDefault(); } }; addEventListener('click', eat, { capture: true, once: true }); setTimeout(() => removeEventListener('click', eat, true), 400); }, true);
    addEventListener('keydown', e => { if (l.hidden) return; const all = $$('button', l), i = all.indexOf(document.activeElement), to = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: all.length - 1 }[e.key]; if (e.key === 'Escape') this.pick(false, true); else if (e.key === 'Tab') return this.pick(false); else if (to !== undefined) all[(to + all.length) % all.length].focus(); else return; e.preventDefault(); e.stopImmediatePropagation(); }, true);
  }
  // which photo is showing; design notes belong to the picture they were placed on
  showPhoto(r, i, notes) { const n = r.photos?.length ?? 0; $('.shots').hidden = n < 2; const v = $('.variant'); v.hidden = !r.photos?.some(x => x.label); v.textContent = r.photos?.[i]?.label || '\u00a0'; $('.shots span').textContent = `${i + 1} of ${n}`; this.closeNote(); this.setMarks(notes.map(n => ({ at: n.at, label: n.title, go: b => this.openNote(n, b) }))); }

  setMarks(list) { this.$marks.innerHTML = ''; this.$marks.hidden = false; this.marks = list.map(m => { const b = el(`<button type="button" class="dot ${m.room ? 'rm' : ''}" aria-label="${esc(m.label)}"><i></i><span>${esc(m.label)}</span></button>`); b.onclick = () => m.go(b); if (m.over) { b.onmouseenter = b.onfocus = () => m.over(true); b.onmouseleave = b.onblur = () => m.over(false); } this.$marks.append(b); return { b, at: m.at }; }); }
  place(toScreen) { if (!this.marks.length) return; for (const m of this.marks) { const s = toScreen(m.at); const on = s && s[0] > 10 && s[0] < innerWidth - 10 && s[1] > 60 && s[1] < innerHeight - 20; m.b.style.visibility = on ? '' : 'hidden'; if (on) m.b.style.transform = `translate(${s[0].toFixed(1)}px,${s[1].toFixed(1)}px)`; } }
  openNote(n, b) { const t = this.$note; this.noteFrom = b; $('h3', t).textContent = n.title; $('p', t).textContent = n.text; t.hidden = false; const r = b.getBoundingClientRect(), w = t.offsetWidth, h = t.offsetHeight; const x = r.left + 36 + w > innerWidth - 12 ? r.left - w - 14 : r.left + 36; t.style.left = Math.max(12, Math.min(innerWidth - w - 12, x)) + 'px'; t.style.top = Math.max(70, Math.min(innerHeight - h - 190, r.top - 20)) + 'px'; gsap.fromTo(t, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: .3 }); $('button', t).focus({ preventScroll: true }); }
  closeNote(back) { this.$note.hidden = true; if (back) this.noteFrom?.focus({ preventScroll: true }); }

  enquire(root) {
    const ready = site.whatsapp || site.email, d = el(`<dialog class="ask" aria-labelledby="ask-h"><form method="dialog"><button class="x" type="button" aria-label="Close">×</button><h2 id="ask-h">Tell us about your home</h2><p class="about"></p><label>Your name<input name="name" autocomplete="name" required></label><label>What are you planning?<textarea name="msg" rows="4" required></textarea></label>${ready ? `<button class="send" type="submit">${site.whatsapp ? 'Continue in WhatsApp' : 'Write the email'}</button>` : '<p class="todo">Contact details have not been added yet, so this form cannot send. Add a WhatsApp number or email in src/data/site.js.</p>'}</form></dialog>`);
    root.append(d); const ctx = () => { const w = this.app.where(), p = this.app.projects.find(x => x.id === w.project), r = p?.rooms.find(x => x.id === w.room); return p ? [r?.name, p.name].filter(Boolean).join(' in ') : ''; };
    $('.enq').onclick = () => { const c = ctx(); $('.about', d).textContent = c ? `You were looking at: ${c}.` : ''; d.showModal(); };
    $('.x', d).onclick = () => d.close(); d.onclick = e => { if (e.target === d) d.close(); };
    $('form', d).onsubmit = e => { e.preventDefault(); if (!ready) return; const f = new FormData(e.target), c = ctx(), text = `Hello ${site.name}, I'm ${f.get('name')}. ${f.get('msg')}${c ? `\n\n(I was looking at: ${c})` : ''}`;
      const url = site.whatsapp ? `https://wa.me/${site.whatsapp.replace(/\D/g, '')}?text=${encodeURIComponent(text)}` : `mailto:${site.email}?subject=${encodeURIComponent('Interior design enquiry')}&body=${encodeURIComponent(text)}`; if (site.whatsapp) open(url, '_blank', 'noopener'); else location.href = url; d.close(); };
    addEventListener('keydown', e => { if (['Tab', 'Enter', ' '].includes(e.key)) this.usedKeys = true; if (e.key === 'Escape' && !this.$note.hidden) { e.stopImmediatePropagation(); this.closeNote(true); } }, true); addEventListener('pointerdown', () => { this.usedKeys = false; }, true);
  }
}
