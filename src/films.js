/* Camera films. Each one starts on the exact picture that is on screen and ends on the exact
   picture that comes next, so the move has no cut. They are downloaded whole before playing. */
const base = import.meta.env.BASE_URL, cache = new Map(); let names = new Set();
export const films = {
  async init() { try { names = new Set(await (await fetch(`${base}media/films.json`)).json()); } catch { /* the site still works with plain fades */ } },
  has: n => names.has(n),
  get(n, onProgress) {
    if (!names.has(n)) return Promise.reject(new Error('No film ' + n));
    if (!cache.has(n)) cache.set(n, (async () => {
      const r = await fetch(`${base}media/films/${n}.mp4`); if (!r.ok) throw new Error('Film not found: ' + n);
      const size = +r.headers.get('content-length') || 0, rd = r.body.getReader(), parts = []; let got = 0;
      for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); got += value.length; if (size) onProgress?.(got / size); }
      return URL.createObjectURL(new Blob(parts, { type: 'video/mp4' }));
    })().catch(e => { cache.delete(n); throw e; }));
    return cache.get(n);
  },
};
/* A film sits in the same box as the pictures, with the same zoom and lean. */
export async function reel(url, pic) {
  const el = document.createElement('div'), v = document.createElement('video'); el.className = 'pic reel'; v.muted = v.playsInline = true; v.preload = 'auto'; v.src = url; el.append(v);
  el.style.width = pic.el.style.width; el.style.height = pic.el.style.height; el.style.transform = pic.el.style.transform;
  await new Promise((ok, no) => { v.oncanplaythrough = ok; v.onerror = () => no(new Error('Film could not play')); v.load(); setTimeout(() => no(new Error('Film took too long')), 8000); });
  return { el, v, play: () => new Promise((ok, no) => { let last = -1; const check = setInterval(() => { if (v.currentTime === last && !v.paused && !document.hidden) { clearInterval(check); ok(); } last = v.currentTime; }, 2500); v.onended = () => { clearInterval(check); ok(); }; v.onerror = no; v.play().catch(no); }) };
}
