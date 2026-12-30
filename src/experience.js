import gsap from 'gsap';
import { projects, pictureOf } from './data/projects.js';
import { Director, parse, toHash } from './state.js';
import { Picture, load, drift } from './stage.js';
import { UI } from './ui/ui.js';
import { films, reel } from './films.js';
import { theme } from './theme.js';
import { opening } from './opening.js';

const REST = 1.035;           // pictures rest slightly zoomed so they have room to drift
const base = import.meta.env.BASE_URL;

export async function start() {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches, body = document.body, stage = document.querySelector('#stage'), skip = new URLSearchParams(location.search).has('skip');
    const [map] = await Promise.all([fetch(`${base}media/map.json`).then(r => r.json()), films.init()]);
  const isTall = () => !!map['building-tall'] && innerWidth / innerHeight < .8; let tall = isTall(), cur = null, photo = 0;
  const byId = id => projects.find(p => p.id === id), roomOf = (p, id) => p.rooms.find(r => r.id === id), firstPhoto = p => p.rooms.find(r => r.photos?.length)?.photos[0];

  /* ---- the picture for each place ---- */
  const T = () => tall ? '-tall' : '', outside = (m = theme.mode) => `${base}media/${m}-building${T()}.webp`;
  const key = n => map[tall && map[n + '-tall'] ? n + '-tall' : n]?.shapes;
  async function pictureFor(s, i = 0) {
    if (!s.project) return new Picture(await load(outside()), key('building'), n => projects.some(p => p.floor === +n));
    const p = byId(s.project), r = s.room && roomOf(p, s.room), src = r ? pictureOf(p, r.photos?.[i], tall, theme.mode) : pictureOf(p, p.top ?? firstPhoto(p), tall, theme.mode);
    const spare = pictureOf(p, p.top ?? firstPhoto(p), tall, theme.mode);
    const im = await load(src ?? spare).catch(e => { console.warn(e.message); return spare === src ? load(outside()) : load(spare); });
    return new Picture(im, !r && p.top?.outlines ? key(p.top.outlines) : null, k => !roomOf(p, k)?.closed, r ? (p.fit ? 'photo' : 'scene') : '');
  }
  const rest = pic => pic.whole ? 1 : REST;
  const show = pic => { stage.append(pic.el); pic.draw(); };
  // words lie straight on the photo, so they turn dark over a pale corner and stay white over a dark one
  const dab = Object.assign(document.createElement('canvas'), { width: 24, height: 12 }).getContext('2d', { willReadFrequently: true });
  function pale(pic, node) {
    const r = node.getBoundingClientRect(); if (!r.width) return false; dab.fillStyle = '#777'; dab.fillRect(0, 0, 24, 12);
    for (const im of pic.el.querySelectorAll('img')) { const b = im.getBoundingClientRect(); dab.filter = im.className === 'back-fill' ? 'brightness(.8)' : 'none'; dab.drawImage(im, (b.x - r.x) / r.width * 24, (b.y - r.y) / r.height * 12, b.width / r.width * 24, b.height / r.height * 12); }
    const d = dab.getImageData(0, 0, 24, 12).data; let sum = 0, deep = 0; const n = d.length / 4; for (let i = 0; i < d.length; i += 4) { const v = .299 * d[i] + .587 * d[i + 1] + .114 * d[i + 2]; sum += v; if (v < 105) deep++; } return sum / n > 150 && deep / n < .12;
  }
  const ink = pic => pic.look && requestAnimationFrame(() => { if (cur === pic) for (const q of ['.mark', '.r-title']) { const n = document.querySelector(q); n.classList.toggle('dark', pale(pic, n)); } });
  const settle = pic => { [...stage.children].forEach(c => c !== pic.el && c.remove()); pic.el.style.opacity = 1; pic.s = rest(pic); pic.x = pic.y = .5; pic.draw(); cur = pic; ink(pic); };
  drift(() => ui?.at === 'fly' ? null : cur, still);

  /* ---- moving between places ---- */
  let ui = null; const setView = v => { ui.at = v; body.dataset.view = v; };
  const run = tl => new Promise(res => { tl.eventCallback('onComplete', res); tl.play(); });
  // zoom into a point of one picture while the next one opens out
  function dive(tl, a, b, at, deep = 3.4) {
    b.el.style.opacity = 0; b.s = 1.22; if (at) { a.x = at[0]; a.y = at[1]; } const d = () => { a.draw(); b.draw(); };
    if (still) return tl.to(b.el, { opacity: 1, duration: .3 });
    tl.to(a, { s: deep, duration: 1.5, ease: 'power3.in', onUpdate: d }, 0).to(b.el, { opacity: 1, duration: .5, ease: 'none' }, 1.05).to(b, { s: rest(b), duration: 1.5, ease: 'power3.out', onUpdate: d }, 1.05);
  }
  // the reverse: the current picture shrinks back into its place in the next one
  function rise(tl, a, b, at, deep = 3.4) {
    b.el.style.opacity = 0; if (still) return tl.to(b.el, { opacity: 1, duration: .3 });
    b.s = deep; if (at) { b.x = at[0]; b.y = at[1]; } tl.to(a, { s: 1.16, duration: .7, ease: 'power2.in', onUpdate: () => a.draw() }, 0).to(b.el, { opacity: 1, duration: .5, ease: 'none' }, .3).to(b, { s: rest(b), duration: 1.7, ease: 'power3.out', onUpdate: () => b.draw() }, .3);
  }
  // one unbroken camera move: the film starts on the picture on screen and stops on the next one
  async function travel(file, next, setTl, passing, intoPhoto, fromPhoto) {
    // a photo has its own shape, so its film uses the plan's box and the two melt into each other while the camera is still moving
    const box = fromPhoto ? next : cur, melt = intoPhoto && !passing() ? .5 : 0; if (fromPhoto) { next.s = REST; next.draw(); }
    const f = await reel(await films.get(file), box); if (intoPhoto) next.s = still ? rest(next) : 1.13; else if (!fromPhoto) { next.px = cur.px; next.py = cur.py; next.s = cur.s; } next.el.style.opacity = 0; f.el.style.opacity = 0; stage.append(f.el);
    const pace = passing() ? 1.6 : 1; f.v.playbackRate = pace; setTl({ timeScale: k => { f.v.playbackRate = Math.min(4, k); } });
    // the fade follows the film's own clock, so on a busy computer the old picture never lingers over a moving film
    const seen = () => { if (fromPhoto) return void gsap.to(f.el, { opacity: 1, duration: .35 / pace, ease: 'none' }); const grow = () => { const k = Math.min(1, f.v.currentTime / .2); f.el.style.opacity = k; if (k < 1 && f.el.isConnected) requestAnimationFrame(grow); }; grow(); };
    f.v.requestVideoFrameCallback ? f.v.requestVideoFrameCallback(seen) : f.v.addEventListener('timeupdate', seen, { once: true });
    let early = null; const bring = () => early ??= (stage.append(next.el), next.draw(), Promise.all([gsap.to(next.el, { opacity: 1, duration: passing() ? .08 : melt || .4, ease: 'none' }), intoPhoto && gsap.to(next, { s: rest(next), duration: 1.3, ease: 'power3.out', onUpdate: () => next.draw() })]));
    const watch = melt && setInterval(() => { if (f.v.duration && f.v.currentTime > f.v.duration - melt) { clearInterval(watch); bring(); } }, 30);
    try { await f.play(); } finally { clearInterval(watch); } gsap.killTweensOf(f.el); f.el.style.opacity = 1; await bring();
  }
  async function steps(from, to, setTl, passing) {
    ui.leave(); cur.light(null); setView('fly'); const p = byId(to.project ?? from.project);
    const shot = !p.films || still ? null : !from.project ? 'out' : !to.project ? 'out-back' : !from.room ? to.room : !to.room ? from.room + '-back' : null, file = shot && filmFile(shot, p), film = file && films.has(file);
    const slow = setTimeout(() => ui.wait(true), 500), [next] = await Promise.all([pictureFor(to), film && films.get(file).catch(() => {})]); clearTimeout(slow); ui.wait(false); photo = 0;
    let done = false; if (film) done = await travel(file, next, setTl, passing, !!to.room && p.fit, !!from.room && p.fit).then(() => true, err => { console.warn(err.message); return false; });
    if (!done) {
      const tl = gsap.timeline({ paused: true }); setTl(tl); show(next);
      if (!from.project) dive(tl, cur, next, cur.centre(p.floor), 4.2); else if (!to.project) rise(tl, cur, next, next.centre(p.floor), 4.2);
      else if (!from.room) dive(tl, cur, next, cur.centre(to.room), 3.2); else if (!to.room) rise(tl, cur, next, next.centre(from.room), 3.2);
      else { next.el.style.opacity = 0; next.s = still ? rest(next) : 1.14; tl.to(next.el, { opacity: 1, duration: .7, ease: 'power1.inOut' }, 0).to(next, { s: rest(next), duration: 1.3, ease: 'power3.out', onUpdate: () => next.draw() }, 0); }
      await run(tl);
    }
    settle(next); if (!passing()) arrive(to);
  }
  // the films someone is likely to need next, fetched one after another while they look around
  let queue = Promise.resolve(); const ready = (p, ...shots) => { if (still || navigator.connection?.saveData) return; for (const s of shots) { const n = filmFile(s, p); if (films.has(n)) queue = queue.then(() => films.get(n)).catch(() => {}); } };
  // every slide-out on a computer; on a phone only the first, the others load when a floor is chosen
  const soon = () => projects.filter(p => p.films).slice(0, tall ? 1 : undefined).forEach(p => ready(p, 'out'));
  const filmFile = (shot, p) => `${theme.mode}-f${p.floor}-${shot.replace(/(-back)?$/, `${T()}$1`)}`;
  function arrive(s) {
    const p = byId(s.project);
    if (!p) { full(false); setView('building'); ui.showBuilding(); soon(); }
    else if (!s.room) { setView('plan'); ui.showPlan(p, Object.fromEntries(Object.keys(cur.shapes).map(k => [k, cur.centre(k)]))); p.rooms.forEach(r => r.photos?.[0] && load(pictureOf(p, r.photos[0], tall, theme.mode)).catch(() => {})); if (p.films) ready(p, ...p.rooms.filter(r => !r.closed).map(r => r.id), 'out-back'); }
    else { if (p.films) ready(p, s.room + '-back'); const r = roomOf(p, s.room); setView('room'); ui.showRoom(p, r); ui.showPhoto(r, photo, notes(r)); }
  }
  const notes = r => photo || (tall && r.photos?.[0]?.tall) ? [] : r.notes ?? [];

  const director = new Director(steps, id => !still && byId(id)?.films && films.has(filmFile('living', byId(id))));
  const valid = s => { const p = byId(s.project); if (!p) return { project: null, room: null }; const r = roomOf(p, s.room); return { project: p.id, room: r && !r.closed ? r.id : null }; };
  const route = () => { if (turning) return; const s = valid(parse(location.hash)); ui.title(s); return director.go(s); };
  const nav = s => { const h = toHash(s); if (location.hash !== h) location.hash = h; else route(); };
  let hot = null;
  const hoverFloor = n => { if (body.dataset.view !== 'building' || hot === n) return; hot = n; cur.light(n); ui.markFloor(n); const p = projects.find(x => x.floor === n), f = p?.films && !still && filmFile('out', p); if (f && films.has(f)) films.get(f).catch(() => {}); };
  ui = new UI({ full: () => full(!Picture.full), thumb: (p, r) => p.fit && r.photos?.length ? pictureOf(p, r.photos[0]) : null, projects, nav, turn, mode: () => theme.mode, where: () => director.want, hoverFloor, hoverRoom: r => body.dataset.view === 'plan' && cur.light(r?.id),
    photo: async d => { if (director.busy) return; const { project, room } = director.cur, r = roomOf(byId(project), room); photo = (photo + d + r.photos.length) % r.photos.length; const mine = photo, n = await pictureFor(director.cur, photo); if (mine !== photo || director.busy) return; show(n); n.el.style.opacity = 0; n.s = rest(n); n.draw(); const old = cur; cur = n; ui.showPhoto(r, photo, notes(r)); ink(n); gsap.to(n.el, { opacity: 1, duration: still ? .01 : .6, onComplete: () => old.el.remove() }); } });

  /* ---- day and night ---- both pictures are the same view, so light can sweep across them */
  let turning = false;
  async function turn() {
    if (turning || director.busy || intro) return; turning = true; const s = director.cur, before = theme.mode; theme.mode = theme.other; ui.mode();
    try {
      const next = await pictureFor(s, photo); if (director.busy) return; next.s = cur.s; next.px = cur.px; next.py = cur.py; next.x = cur.x; next.y = cur.y; show(next); const o = { t: 0 }, old = cur, dusk = theme.mode === 'night';
      const mask = () => { const v = -30 + o.t * 160, m = `linear-gradient(${dusk ? 200 : 20}deg,#000 ${v}%,transparent ${v + 30}%)`; next.el.style.maskImage = next.el.style.webkitMaskImage = m; }; mask(); cur = next;
      await gsap.to(o, { t: 1, duration: still ? .01 : 1.8, ease: 'power1.inOut', onUpdate: () => { mask(); old.px = next.px; old.py = next.py; old.draw(); } }); next.el.style.maskImage = next.el.style.webkitMaskImage = ''; old.el.remove();
      const p = byId(s.project); if (p?.films) s.room ? ready(p, s.room + '-back') : ready(p, ...p.rooms.filter(r => !r.closed).map(r => r.id), 'out-back'); else if (!p) soon();
    } catch (err) { console.warn(err.message); theme.mode = before; ui.mode(); } finally { turning = false; route(); }
  }

  /* ---- full view ---- the picture on its own; the controls fade when the pointer rests */
  let idle = 0; const wake = () => { delete body.dataset.idle; clearTimeout(idle); if (Picture.full) idle = setTimeout(() => { body.dataset.idle = 1; }, 2600); };
  function full(on) {
    if (on === Picture.full || (on && !['plan', 'room'].includes(body.dataset.view))) return; Picture.full = on; on ? body.dataset.full = 1 : delete body.dataset.full; ui.full(on); wake();
    if (on) document.documentElement.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    if (!cur) return; const pic = cur, w = pic.bw * pic.s, oy = pic.oy; pic.fit(); const o = { oy: pic.oy }; pic.s = w / pic.bw; pic.oy = oy; gsap.killTweensOf(pic, 's,oy'); gsap.to(pic, { s: rest(pic), oy: o.oy, duration: still ? .01 : .8, ease: 'power3.out', onUpdate: () => pic.draw() });
  }
  document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) full(false); });
  addEventListener('pointermove', wake, { passive: true }); addEventListener('pointerdown', wake, { passive: true }); addEventListener('keydown', wake);
  // swipe between photos on a touch screen
  let down = null, swiped = false; const many = () => { const w = director.cur, r = w.room && roomOf(byId(w.project), w.room); return body.dataset.view === 'room' && r?.photos?.length > 1; };
  stage.addEventListener('pointerdown', e => { swiped = false; down = e.pointerType === 'mouse' ? null : [e.clientX, e.clientY]; });
  stage.addEventListener('pointerup', e => { if (!down) return; const x = e.clientX - down[0], y = e.clientY - down[1]; down = null; if (many() && Math.abs(x) > 46 && Math.abs(x) > 1.5 * Math.abs(y)) { swiped = true; ui.app.photo(x < 0 ? 1 : -1); } });

  /* ---- pointing and clicking ---- */
  const at = e => cur.hit(e.clientX, e.clientY);
  stage.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; const v = body.dataset.view;
    if (v === 'building') { const n = +at(e) || null; hoverFloor(n); ui.tag(n, e); stage.style.cursor = projects.some(p => p.floor === n) ? 'pointer' : ''; }
    else if (v === 'plan') { const p = byId(director.cur.project), r = roomOf(p, at(e)); cur.light(r?.id); ui.roomTag(r, e, p); stage.style.cursor = r && !r.closed ? 'pointer' : ''; } else stage.style.cursor = v === 'room' ? (Picture.full ? 'zoom-out' : 'zoom-in') : ''; });
  stage.addEventListener('pointerleave', () => { hoverFloor(null); ui.tag(null); ui.roomTag(null); });
  stage.addEventListener('click', e => { if (intro) return intro(); const v = body.dataset.view;
    if (v === 'building') { const n = +at(e) || null, p = projects.find(x => x.floor === n); hoverFloor(n); p ? nav({ project: p.id }) : ui.tag(n, e); }
    else if (v === 'plan') { const p = byId(director.cur.project), r = roomOf(p, at(e)); if (r && !r.closed) nav({ project: p.id, room: r.id }); }
    else if (v === 'room' && !swiped) full(!Picture.full); });
  addEventListener('keydown', e => { if (document.querySelector('dialog[open]')) return; const w = director.want; if (e.key === 'Escape' && Picture.full) return full(false); if (/^f$/i.test(e.key) && !e.metaKey && !e.ctrlKey && !e.altKey) return full(!Picture.full); if (e.key === 'Escape') w.room ? nav({ project: w.project }) : w.project && nav({}); if (w.room && !director.busy && /Arrow(Left|Right)/.test(e.key) && roomOf(byId(w.project), w.room).photos?.length > 1) ui.app.photo(e.key === 'ArrowLeft' ? -1 : 1); });
  addEventListener('hashchange', route);
  addEventListener('resize', async () => { [...stage.children].length && cur?.fit(); if (isTall() !== tall && !director.busy && !intro) { tall = isTall(); const s = director.cur, n = await pictureFor(s, photo); if (director.busy) return; show(n); settle(n); ui.leave(); arrive(s); } });
  gsap.ticker.add(() => { if (!cur) return; ui.place(q => cur.toScreen(q)); if (body.dataset.view === 'building') ui.placeFloors(cur, tall); });

  /* ---- opening ---- the name on a blank sheet, then the tower is drawn, shaded and coloured until it is real */
  let intro = null; const loader = document.querySelector('#loader'), name = loader.querySelector('p'), mark = document.querySelector('.mark');
  window.__di = { director, theme, get pic() { return cur; } };
  const plays = !still && !skip && !valid(parse(location.hash)).project;
  const [first] = await Promise.all([pictureFor({}), document.fonts?.load('900 40px "Big Shoulders Variable"').catch(() => {})]);
  show(first); settle(first);
  const show1 = plays && await opening(first, base, theme.mode === 'night', tall).catch(e => { console.warn(e.message); return null; });
  if (show1) {
    const { el, tl, end } = show1; window.__di.opening = tl; stage.append(el); setView('intro'); gsap.ticker.lagSmoothing(0);   // keep to real time, even on a busy computer
    await new Promise(ok => {
      intro = () => gsap.to(tl, { timeScale: 7, duration: .3 }); addEventListener('keydown', intro, { once: true }); tl.eventCallback('onComplete', ok);
      const a = name.getBoundingClientRect(), b = mark.getBoundingClientRect(), k = parseFloat(getComputedStyle(mark).fontSize) / parseFloat(getComputedStyle(name).fontSize);
      gsap.delayedCall(.9, () => { loader.classList.add('clear'); tl.play(); gsap.to(name, { x: b.left - a.left, y: b.top + b.height / 2 - a.top - a.height / 2, scale: k, duration: 1.7, ease: 'power3.inOut' }); gsap.to(name, tall ? { color: '#fff', textShadow: '0 0 6px rgba(6,12,22,.6)', duration: .8, delay: 5.4 } : { color: getComputedStyle(mark).color, duration: 1.5, delay: 6 }); });
    });
    removeEventListener('keydown', intro); intro = null; end(); gsap.ticker.lagSmoothing(500, 33);
  }
  loader.classList.add('gone'); setTimeout(() => loader.remove(), 1200);
  arrive({}); if (show1) gsap.from('.floors button', { opacity: 0, x: -14, duration: .5, ease: 'power3.out', stagger: { each: .045, from: 'end' }, clearProps: 'opacity,transform' }); route();
}
