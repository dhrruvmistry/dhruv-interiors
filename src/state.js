/* One place decides where the visitor is. Any click just asks for a destination;
   the director walks there one step at a time, so clicks during a move are safe. */
export const parse = hash => { const [project, room] = decodeURIComponent(hash.replace(/^#\/?/, '')).split('/'); return { project: project || null, room: room || null }; };
export const toHash = s => '#/' + [s.project, s.room].filter(Boolean).join('/');
const same = (a, b) => a.project === b.project && a.room === b.room;

export class Director {
  constructor(steps, through = () => false) { this.steps = steps; this.through = through; this.cur = { project: null, room: null }; this.want = this.cur; this.busy = false; this.active = null; }
  async go(want) {
    this.want = want;
    if (this.busy) { this.active?.timeScale(3); return; }
    this.busy = true;
    try { while (!same(this.cur, this.want)) { const from = this.cur, to = this.next(from, this.want); await this.steps(from, to, tl => { this.active = tl; }, () => !same(to, this.want)); this.cur = to; this.active = null; } }
    finally { this.busy = false; this.active = null; }
  }
  next(c, w) {
    if (!c.project) return { project: w.project, room: null };
    if (c.project !== w.project) return c.room ? { project: c.project, room: null } : { project: null, room: null };
    if (c.room && w.room && this.through(c.project)) return { project: c.project, room: null };   // rise out of one room before dropping into the next
    return { project: c.project, room: w.room };
  }
}
