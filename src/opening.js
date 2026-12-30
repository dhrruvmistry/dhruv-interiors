import gsap from 'gsap';
import { load } from './stage.js';

/* The opening. An architect's sheet: the tower is drawn floor by floor, shaded in pencil, then
   colour soaks through the paper until the drawing is the real place. By night it is a blueprint.
   ink.webp holds the lines, depth.webp the distance (red) and height up the tower (green). */
const VERT = `#version 300 es
in vec2 p; out vec2 v; void main(){ v = vec2(p.x, 1. - p.y); gl_Position = vec4(p * 2. - 1., 0, 1); }`;
const FRAG = `#version 300 es
precision highp float; in vec2 v; out vec4 o;
uniform sampler2D pic, ink, depth; uniform float base, draw, shadeIn, colour, zoom, guide, night, aspect; uniform vec2 eye, sides; uniform vec3 paper, pen;
float h2(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float ns(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h2(i), h2(i + vec2(1, 0)), f.x), mix(h2(i + vec2(0, 1)), h2(i + 1.), f.x), f.y); }
float fbm(vec2 p){ return .5 * ns(p) + .27 * ns(p * 2.1 + 7.) + .15 * ns(p * 4.3 + 3.) + .08 * ns(p * 9.1); }
float line(float d, float w){ float f = fwidth(d); return 1. - smoothstep(w, w + 1.5 * f, abs(d)); }
void main(){
  vec2 u = eye + (v - .5) / zoom, q = u * vec2(aspect, 1.);
  vec2 d = texture(depth, u).rg; float far = d.r, hgt = d.g, sky = smoothstep(.97, .99, far), mid = (sides.x + sides.y) * .5, away = abs(u.x - mid) / max(mid, 1. - mid);
  bool tower = hgt > .05; float up = clamp((hgt - .08) / .92, 0., 1.);
  // when each mark is made: ground, then every floor from one side to the other, then the hills outwards
  float across = clamp((u.x - sides.x) / (sides.y - sides.x), 0., 1.), storey = floor(up * 13.), way = mod(storey, 2.) < .5 ? across : 1. - across;
  float when = tower ? .1 + .56 * (storey + way * 1.5) / 14.5 : far < .3 ? .2 * away : .42 + .5 * away;
  float made = smoothstep(when - .004, when + .02, draw * 1.04 + (ns(q * 60.) - .5) * .02 - .012);
  // hand-drawn lines wander a little
  vec2 wob = (vec2(ns(q * 38.), ns(q * 38. + 40.)) - .5) * .0016 * (1. - colour);
  float l = texture(ink, u + wob).r; l = max(l, .45 * texture(ink, u - wob * 1.7 + .0007).r) * made * (.72 + .5 * ns(q * 160.));
  // long pencil guides, as if ruled before the drawing began
  float g = 0.; g += line(u.x - sides.x, .0003) * step(1. - v.y * .0 - guide * 1.1, 1. - abs(u.y - base)); g += line(u.x - sides.y, .0003) * step(1. - guide * 1.1, 1. - abs(u.y - base)); g += line(u.y - base, .0004) * step(abs(u.x - mid), guide);
  vec2 gr = q * 40.; float grid = max(line(fract(gr.x + .5) - .5, .004), line(fract(gr.y + .5) - .5, .004)) * .075;
  // pencil shading follows the light in the photograph
  float lum = dot(textureLod(pic, u, 3.).rgb, vec3(.3, .59, .11)), tone = night > .5 ? smoothstep(.05, .62, lum) * .85 : smoothstep(.86, .22, lum);
  float a = (q.x + q.y * (tower ? .2 : .9)) * 210. + ns(q * 9.) * 2.2, b = (q.x - q.y * .7) * 210. + ns(q * 11.) * 2.;
  float hs = smoothstep(1. - tone * .95, 1.25 - tone * .6, .5 + .5 * sin(a * 3.14)) + .7 * smoothstep(1.35 - tone * .9, 1.6 - tone * .7, .5 + .5 * sin(b * 3.14));
  float hw = (tower ? .5 * up : .25 + .6 * away); hs *= (1. - sky) * smoothstep(hw, hw + .12, shadeIn * 1.15) * (.5 + .6 * ns(q * 120.)) * (tower ? .34 : .6);
  float fib = fbm(q * 210.) - .5; vec3 sheet = paper + fib * .035 + (fbm(q * 3.) - .5) * .03; sheet = mix(sheet, pen, grid);
  vec3 art = mix(sheet, pen, clamp(max(l * .95, hs) + g * .3, 0., 1.));
  // colour soaks in: tower first, then the lake, the snow and last the sky
  float soak = tower ? .3 * up : far < .3 ? .1 + .28 * away : mix(.24 + .4 * away, .5 + .25 * away, sky); soak += (fbm(q * 5.) - .5) * .3 + (fbm(q * 26.) - .5) * .05 + .06;
  float k = colour * 1.5 - soak - .001; float wet = smoothstep(0., .018, k), dry = smoothstep(.14, .52, k), rim = smoothstep(0., .012, k) * (1. - smoothstep(.012, .06, k));
  vec3 real = texture(pic, u).rgb, soft = textureLod(pic, u + (vec2(ns(q * 14.), ns(q * 14. + 9.)) - .5) * .012, 3.2).rgb; float gy = dot(soft, vec3(.3, .59, .11));
  vec3 wash = clamp(mix(vec3(gy), soft, 1.35), 0., 1.); wash = night > .5 ? mix(sheet, wash * 1.15, .78) + fib * .05 : sheet * mix(vec3(1.), wash, .86) + fib * .06;
  wash *= 1. - rim * (night > .5 ? -.35 : .22); wash = mix(wash, pen, clamp(max(l * .8, hs * .5), 0., 1.));
  o = vec4(mix(mix(art, wash, wet), real, dry), 1.);
}`;
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);

export async function opening(pic, base, night, tall) {
  const T = tall ? '-tall' : '', ground = tall ? .703 : .862;   // where the building meets the ground in each picture
  const [ink, depth, real] = await Promise.all([load(`${base}media/ink${T}.webp`), load(`${base}media/depth${T}.webp`), load(pic.el.querySelector('img').src)]);
  const el = document.createElement('div'), cv = document.createElement('canvas'); el.className = 'pic reel'; el.append(cv);
  const gl = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'high-performance' }); if (!gl) throw new Error('No WebGL');
  const pr = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, FRAG]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); gl.attachShader(pr, x); }
  gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error('Opening could not be prepared'); gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW); const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  [[real, 'pic', 1], [ink, 'ink', 1], [depth, 'depth', 0]].forEach(([im, n, smooth], i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); if (smooth) gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, smooth ? gl.LINEAR_MIPMAP_LINEAR : gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, smooth ? gl.LINEAR : gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.uniform1i(U(n), i); });
  const xs = Object.values(pic.shapes).flat().map(q => q[0]), side = [Math.min(...xs), Math.max(...xs)], mid = (side[0] + side[1]) / 2, css = getComputedStyle(document.documentElement);
  gl.uniform2f(U('sides'), ...side); gl.uniform1f(U('base'), ground); gl.uniform1f(U('night'), night ? 1 : 0); gl.uniform1f(U('aspect'), pic.w / pic.h); gl.uniform3f(U('paper'), ...rgb(css.getPropertyValue('--paper').trim())); gl.uniform3f(U('pen'), ...rgb(css.getPropertyValue('--pen').trim()));
  const s = { draw: 0, shadeIn: 0, colour: 0, zoom: 2.5, guide: 0, x: mid, y: ground - .062 }, at = ['draw', 'shadeIn', 'colour', 'zoom', 'guide'].map(n => [n, U(n)]), eye = U('eye');
  let fine = 1, slow = 0; const size = () => { const k = Math.min(devicePixelRatio || 1, 2, 2400 / pic.bw) * fine; cv.width = Math.round(pic.bw * k); cv.height = Math.round(pic.bh * k); gl.viewport(0, 0, cv.width, cv.height); el.style.width = pic.el.style.width; el.style.height = pic.el.style.height; el.style.transform = pic.el.style.transform; paint(); };
  const paint = () => { const m = .5 / s.zoom, c = v => Math.max(m, Math.min(1 - m, v)); at.forEach(([n, u]) => gl.uniform1f(u, s[n])); gl.uniform2f(eye, c(s.x), c(s.y)); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); };
  size(); addEventListener('resize', size);
  const tl = gsap.timeline({ paused: true, onUpdate: () => { slow = gsap.ticker.deltaRatio(60) > 1.9 ? slow + 1 : Math.max(0, slow - .5); if (slow > 6 && fine > .4) { fine *= .7; slow = 0; size(); } else paint(); } });   // a slow computer gets fewer pixels, not a jerky film
  tl.to(s, { guide: 1, duration: 1.5, ease: 'power2.inOut' }, 0)
    .to(s, { draw: 1, duration: 5, ease: 'sine.inOut' }, .5)
    .to(s, { y: .34, duration: 3.4, ease: 'sine.inOut' }, 1.1)
    .to(s, { zoom: 1, x: .5, duration: 4.2, ease: 'power2.inOut' }, 2.3)
    .to(s, { shadeIn: 1, duration: 3, ease: 'sine.inOut' }, 3.1)
    .to(s, { colour: 1, duration: 4, ease: 'sine.inOut' }, 5.4);
  return { el, tl, end() { removeEventListener('resize', size); el.remove(); gl.getExtension('WEBGL_lose_context')?.loseContext(); } };
}
