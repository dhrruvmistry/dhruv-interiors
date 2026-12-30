import gsap from 'gsap';

/* One picture fills the screen. Its outlines share its box, so they stay on the floors and
   rooms however the picture is cropped, zoomed or moved. */
const NS = 'http://www.w3.org/2000/svg', cache = new Map();
export function load(src) {
  if (!cache.has(src)) cache.set(src, new Promise((ok, no) => { const im = new Image(); im.onload = () => (im.decode?.() ?? Promise.resolve()).catch(() => {}).then(() => ok(im)); im.onerror = () => { cache.delete(src); no(new Error('Picture not found: ' + src)); }; im.src = src; }));
  return cache.get(src);
}
export class Picture {
  static full = false;   // full view: rooms are shown whole, with nothing over them
  constructor(im, shapes, open, look = '') {   // look: '' fills the screen, 'scene' is a rendered room, 'photo' stays nearly whole
    this.w = im.naturalWidth; this.h = im.naturalHeight; this.s = 1; this.x = .5; this.y = .5; this.px = this.py = this.oy = 0; this.look = look; this.shapes = shapes || {};
    this.el = document.createElement('div'); this.el.className = 'pic ' + look; if (look === 'photo') { this.back = new Image(); this.back.className = 'back-fill'; this.back.src = im.src; this.back.alt = ''; this.el.append(this.back); } const i = new Image(); i.src = im.src; i.alt = ''; i.draggable = false; this.el.append(i);
    const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', '0 0 1000 1000'); svg.setAttribute('preserveAspectRatio', 'none'); this.paths = {};
    for (const [k, pts] of Object.entries(this.shapes)) { const p = document.createElementNS(NS, 'path'); p.setAttribute('d', 'M' + pts.map(([x, y]) => `${(x * 1000).toFixed(1)} ${(y * 1000).toFixed(1)}`).join('L') + 'Z'); if (!open(k)) p.classList.add('soon'); svg.append(p); this.paths[k] = p; }
    this.el.append(svg); this.fit();
  }
  fit() { const W = innerWidth, H = innerHeight, cover = Math.max(W / this.w, H / this.h), whole = Math.min(W / this.w, H / this.h), tall = W / H < .8; let k = cover; this.oy = 0;
    if (Picture.full && (this.look === 'photo' || this.look === 'scene')) k = whole; else if (this.look === 'photo') { k = Math.min(cover, whole * (tall ? 1.55 : 1.3)); if (tall && this.h * k < H * .8) this.oy = -H * .13; }
    this.bw = this.w * k; this.bh = this.h * k; this.el.style.width = this.bw + 'px'; this.el.style.height = this.bh + 'px'; if (this.back) { this.back.style.width = Math.max(W, this.w * cover) * 1.3 + 'px'; this.back.style.height = H * 1.7 + 'px'; } this.draw(); }
  get whole() { return Picture.full && (this.look === 'photo' || this.look === 'scene'); }
  // s = zoom, x/y = the point of the picture that zooming heads towards
  draw() { const z = this.s - 1, lim = (v, box, win) => { const m = Math.max(0, (box * this.s - win) / 2); return Math.max(-m, Math.min(m, v)); };
    const a = Math.min(1, z / 1.2), tx = -(this.x - .5) * this.bw * this.s * a + this.px, ty = -(this.y - .5) * this.bh * this.s * a + this.py; this.tx = lim(tx, this.bw, innerWidth); this.ty = lim(ty, this.bh, innerHeight) + this.oy;
    this.el.style.transform = `translate(-50%,-50%) translate(${this.tx.toFixed(2)}px,${this.ty.toFixed(2)}px) scale(${this.s.toFixed(5)})`; }
  toScreen([u, v]) { return [innerWidth / 2 + this.tx + (u - .5) * this.bw * this.s, innerHeight / 2 + this.ty + (v - .5) * this.bh * this.s]; }
  toPic(x, y) { return [(x - innerWidth / 2 - this.tx) / this.bw / this.s + .5, (y - innerHeight / 2 - this.ty) / this.bh / this.s + .5]; }
  // where outlines overlap the lower floor is in front, so the first match wins
  hit(x, y) { const [u, v] = this.toPic(x, y); for (const [k, p] of Object.entries(this.shapes)) { let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > v) !== (p[j][1] > v) && u < (p[j][0] - p[i][0]) * (v - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]) c = !c; if (c) return k; } return null; }
  centre(k) { const p = this.shapes[k]; if (!p) return null; const xs = p.map(q => q[0]), ys = p.map(q => q[1]); return [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2]; }
  light(k) { for (const [n, p] of Object.entries(this.paths)) p.classList.toggle('on', n === String(k)); }
}
// pictures sit still but never feel frozen: they lean gently towards the pointer
export function drift(get, still) {
  const m = { x: 0, y: 0 }, c = { x: 0, y: 0 }; if (still) return;
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { m.x = e.clientX / innerWidth - .5; m.y = e.clientY / innerHeight - .5; } }, { passive: true });
  gsap.ticker.add(() => { c.x += (m.x - c.x) * .05; c.y += (m.y - c.y) * .05; const p = get(); if (p) { p.px = -c.x * 26; p.py = -c.y * 16; p.draw(); } });
}
