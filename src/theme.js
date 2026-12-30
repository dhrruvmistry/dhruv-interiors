/* Day or night. index.html picks the first one (last choice, or the time of day). */
const root = document.documentElement, bar = document.querySelector('meta[name=theme-color]'), paint = () => { bar.content = theme.mode === 'day' ? '#c9dbea' : '#0a1424'; };
export const theme = {
  get mode() { return root.dataset.mode; },
  set mode(m) { root.dataset.mode = m; try { localStorage.setItem('mode', m); } catch { /* private window */ } paint(); },
  get other() { return this.mode === 'day' ? 'night' : 'day'; },
};
paint();
