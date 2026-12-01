// Reusable signed comparison chart. Bars transition between normalised coordinates.
import { euro } from './ui.js';
export function compare(host, rows) {
    if (!host.children.length)
        host.innerHTML = rows.map((r, i) => `<div class="cmp"><div class="cmp-label">${r.name}</div><div class="cmp-track"><i class="axis"></i><span class="bar base" id="b${i}"></span><span class="bar active" id="a${i}"></span></div><div class="cmp-values"><span id="bv${i}"></span><strong id="av${i}"></strong></div></div>`).join('');
    const lo = Math.min(0, ...rows.flatMap(r => [r.base, r.value])), hi = Math.max(1, ...rows.flatMap(r => [r.base, r.value])), span = hi - lo;
    const x = (v) => (v - lo) / span * 100;
    host.querySelectorAll('.axis').forEach(e => e.style.left = x(0) + '%');
    rows.forEach((r, i) => { for (const [id, v] of [['b', r.base], ['a', r.value]]) {
        const e = host.querySelector('#' + id + i);
        e.style.left = x(Math.min(v, 0)) + '%';
        e.style.width = Math.abs(v) / span * 100 + '%';
        e.classList.toggle('loss', v < 0);
    } host.querySelector('#bv' + i).textContent = euro(r.base); host.querySelector('#av' + i).textContent = euro(r.value); });
}
