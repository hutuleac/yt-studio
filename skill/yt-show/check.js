// Fit check. Open a built deck, run: () => import('/skill/yt-show/check.js').then(m => m.default())
// In another project, copy this file next to the served folder and import it from there.
// Walks every scene and beat; reports text outside the stage, text over other text, and text too wide for its box.
export default async function () {
  await document.fonts.ready;
  const deck = window.sceneDeck, problems = [], seen = new Set();
  const add = m => { if (!seen.has(m)) { seen.add(m); problems.push(m) } };
  const visible = el => { for (let p = el; p && p.tagName !== 'svg'; p = p.parentNode) if (+getComputedStyle(p).opacity < .1) return false; return true };
  let beats = 0;
  for (let n = 0; n < deck.scenes.length; n++) {
    const s = deck.scenes[n], svg = s.querySelector('svg');
    for (let b = 0; b <= deck.last(s); b++) {
      beats++;
      deck.set(n, b);
      const dots = [...document.querySelectorAll('.dots i')], full = dots.filter(d => d.classList.contains('on')).length;
      if (dots.length !== deck.last(s) || full !== b) add(`scene ${n + 1} beat ${b}: progress shows ${full} of ${dots.length}`);
      s.classList.add('instant');
      const m = svg.getScreenCTM().inverse();
      const box = el => {
        const r = el.getBoundingClientRect(), p = (x, y) => new DOMPoint(x, y).matrixTransform(m), a = p(r.left, r.top), z = p(r.right, r.bottom), h = z.y - a.y;
        return { x: a.x, y: a.y + h * .22, r: z.x, b: z.y - h * .22, el, t: el.textContent };
      };
      const texts = [...svg.querySelectorAll('text')].filter(visible).map(box).filter(t => t.t.trim());
      const where = `scene ${n + 1} beat ${b}`;
      texts.forEach((t, i) => {
        if (t.x < 20 || t.r > 1580 || t.y < 5 || t.b > 895) add(`${where}: "${t.t}" leaves the stage`);
        if (+t.el.getAttribute('font-size') < 20) add(`${where}: "${t.t}" is set at ${t.el.getAttribute('font-size')}, under 20`);
        texts.slice(i + 1).forEach(u => {
          if (!((t.t.includes(u.t) || u.t.includes(t.t)) && Math.abs(t.y - u.y) < 2) && Math.min(t.r, u.r) - Math.max(t.x, u.x) > 4 && Math.min(t.b, u.b) - Math.max(t.y, u.y) > 4) add(`${where}: "${t.t}" overlaps "${u.t}"`);
        });
        const prev = t.el.previousElementSibling; // pills and highlights: a rect straight before its label
        if (prev && prev.tagName === 'rect' && t.el.getAttribute('text-anchor') === 'middle') {
          const r = box(prev);
          if (t.x < r.x + 4 || t.r > r.r - 4) add(`${where}: "${t.t}" is wider than its box`);
        }
      });
      s.classList.remove('instant');
    }
  }
  deck.go(0);
  return { scenes: deck.scenes.length, beats, problems };
}
