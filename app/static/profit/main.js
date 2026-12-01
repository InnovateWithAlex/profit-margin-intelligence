import { $, euro, kpi, animateMoney } from '../engine/ui.js';
import { compare } from '../engine/compare.js';
const fields = [{ id: 'price', label: 'Selling price / unit', min: 0, max: 160, step: 1, value: 100, limit: 10000 }, { id: 'volume', label: 'Sales volume / units', min: 0, max: 3000, step: 1, value: 1000, limit: 1000000 }, { id: 'variable_cost', label: 'Variable cost / unit', min: 0, max: 140, step: 1, value: 60, limit: 10000 }, { id: 'fixed_cost', label: 'Fixed operating costs', min: 0, max: 60000, step: 500, value: 25000, limit: 100000000 }];
const nfmt = (n) => n.toLocaleString('en-IE');
$('#app').innerHTML = `<div class="shell"><header class="topbar"><div class="brand"><span class="mark"><i></i><i></i><i></i></span><span>APP STUDIO <small>/ BUILD. SHOW. SHARE.</small></span></div><div class="studio-actions"><button id="theme" aria-pressed="false">Midnight theme</button><button id="studio-toggle" aria-pressed="false">Studio mode</button><button id="fullscreen" hidden>Full screen</button></div></header><div class="hero"><div><div class="eyebrow accent">02 / COMMERCIAL INTELLIGENCE</div><h1>Profit &amp; Margin<br class="mobile-break"> Intelligence<span>.</span></h1><p>What does winning more customers really cost?</p></div><div class="hero-right"><span class="tag">SYNTHETIC DATA</span><span class="muted" id="theme-name">ALPINE INTELLIGENCE</span></div></div><section id="overview"><div class="section-head"><span>COMMERCIAL PERFORMANCE / EUR</span><span id="status" class="risk" role="status">Calculating</span></div><div class="kpis">${kpi('Revenue', 'revenue', 'Baseline €100,000')}${kpi('Contribution', 'contribution', 'Baseline €40,000')}${kpi('Operating profit', 'profit', 'Baseline €15,000')}${kpi('Operating margin', 'margin', 'Baseline 15.0%')}</div><div class="panel chart-panel"><div class="chart-head"><div><div class="eyebrow">BASELINE VS SCENARIO</div><h2>Profitability comparison</h2></div><div class="legend"><span><i class="base-key"></i> Baseline</span><span><i></i> Scenario</span></div></div><div id="compare" aria-label="Baseline and scenario financial comparisons"></div><div class="chart-foot"><span>Shared linear scale · EUR</span><span id="unit-note">—</span></div></div><div class="analysis-grid"><section class="panel controls"><div class="section-head"><span>COMMERCIAL SCENARIO LAB</span><button id="reset" class="quiet">Reset ↺</button></div>${fields.map(f => `<div class="field"><div class="control-label"><label for="${f.id}">${f.label}</label><input aria-label="${f.label} exact value" id="${f.id}" type="number" min="0" max="${f.limit}" step="${f.id === 'volume' ? 1 : 0.01}" value="${f.value}"></div><input type="range" aria-label="${f.label} slider" id="${f.id}-range" min="0" max="${f.max}" step="${f.step}" value="${f.value}"></div>`).join('')}<div class="preset"><button id="discount">−10% price</button><button id="apply">Apply target volume</button></div><div id="error" role="alert" hidden></div></section><section class="panel insight"><div class="eyebrow accent">PROFIT TARGET / €15,000</div><h2 id="target">—</h2><p id="insight-text">—</p><div class="insight-stats"><div><span>Volume vs baseline</span><strong id="uplift">—</strong></div><div><span>Additional units</span><strong id="additional">—</strong></div><div><span>Unit contribution</span><strong id="unit">—</strong></div></div><div class="muted" id="deferred">Constant unit cost and fixed costs; no capacity or demand forecast.</div></section></div></section><section id="ledger" class="panel ledger"><div class="eyebrow">MODEL EVIDENCE</div><h2>Commercial profit bridge</h2><div class="table-wrap"><table><thead><tr><th>Measure</th><th>Baseline</th><th>Scenario</th></tr></thead><tbody id="rows"></tbody></table></div><a href="/api/sample" class="accent">Download synthetic baseline CSV</a></section><footer><span>BUILD. SHOW. SHARE. / FINANCIAL INTELLIGENCE</span><span>Illustrative model · Not financial advice · No demand prediction</span></footer></div>`;
const inp = (id) => $('#' + id);
let revision = 0, required = null;
function set(id, v) { inp(id).value = String(v); const r = inp(id + '-range'); r.value = String(v); }
function studio(on) { document.body.classList.toggle('studio', on); $('#studio-toggle').textContent = on ? 'Exit studio' : 'Studio mode'; $('#studio-toggle').setAttribute('aria-pressed', String(on)); $('#fullscreen').hidden = !on || !document.fullscreenEnabled; window.scrollTo(0, 0); if (!on && document.fullscreenElement)
    void document.exitFullscreen().catch(() => { }); }
$('#studio-toggle').onclick = () => studio(!document.body.classList.contains('studio'));
$('#fullscreen').onclick = async () => { try {
    if (document.fullscreenElement)
        await document.exitFullscreen();
    else
        await document.documentElement.requestFullscreen();
}
catch {
    $('#fullscreen').textContent = 'Full screen unavailable';
} };
document.addEventListener('fullscreenchange', () => { $('#fullscreen').textContent = document.fullscreenElement ? 'Exit full screen' : 'Full screen'; });
$('#theme').onclick = () => { const on = document.body.classList.toggle('midnight'); $('#theme').textContent = on ? 'Alpine theme' : 'Midnight theme'; $('#theme').setAttribute('aria-pressed', String(on)); $('#theme-name').textContent = on ? 'MIDNIGHT INTELLIGENCE' : 'ALPINE INTELLIGENCE'; };
async function update() {
    const id = ++revision;
    required = null;
    $('#apply').disabled = true;
    document.body.dataset.ready = 'false';
    try {
        const payload = {};
        for (const f of fields) {
            const e = inp(f.id), v = e.valueAsNumber;
            if (!e.value || !Number.isFinite(v) || !e.validity.valid)
                throw Error('Invalid ' + f.label + '; check limits and decimal precision.');
            payload[f.id] = v;
        }
        const r = await fetch('/api/profit', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
        if (!r.ok)
            throw Error('Scenario rejected by calculation engine.');
        const d = await r.json();
        if (id !== revision)
            return;
        const a = d.active, b = d.baseline;
        for (const k of ['revenue', 'contribution', 'profit']) {
            animateMoney(k, Number(a[k]));
            $('#' + k).classList.toggle('danger', a[k] < 0);
        }
        $('#margin').textContent = a.margin === null ? 'N/A' : Number(a.margin).toFixed(1) + '%';
        $('#margin').classList.toggle('danger', a.margin < 0);
        compare($('#compare'), ['revenue', 'contribution', 'profit'].map((k, i) => ({ name: ['Revenue', 'Contribution', 'Operating profit'][i], base: Number(b[k]), value: Number(a[k]) })));
        $('#unit-note').textContent = 'Unit contribution ' + euro(a.unit_contribution);
        required = d.required_volume;
        $('#target').textContent = required === null ? 'Profit target unattainable' : nfmt(required) + ' units required';
        $('#insight-text').textContent = required === null ? 'Zero or negative unit contribution: selling more cannot restore the original profit.' : `At these prices and costs, sell at least ${nfmt(required)} whole units to preserve €15,000 operating profit.`;
        $('#uplift').textContent = required === null ? 'N/A' : (d.volume_change_pct > 0 ? '+' : '') + Number(d.volume_change_pct).toFixed(1) + '%';
        $('#additional').textContent = required === null ? 'N/A' : nfmt(d.additional_units);
        $('#unit').textContent = euro(a.unit_contribution);
        $('#apply').disabled = required === null || required > 1000000;
        $('#status').className = 'risk ' + (a.profit < 15000 ? 'warn' : 'good');
        $('#status').textContent = a.profit < 15000 ? 'BELOW BASELINE PROFIT' : 'BASELINE PROFIT MET';
        $('#rows').innerHTML = ['revenue', 'variable', 'contribution', 'fixed', 'profit'].map((k, i) => `<tr><td>${['Revenue', 'Variable costs', 'Contribution', 'Fixed costs', 'Operating profit'][i]}</td><td>${euro(b[k])}</td><td>${euro(a[k])}</td></tr>`).join('');
        $('#error').hidden = true;
        document.body.dataset.ready = 'true';
        document.body.dataset.profit = String(a.profit);
        document.body.dataset.required = String(required);
    }
    catch (e) {
        if (id !== revision)
            return;
        $('#error').textContent = e.message + ' Last valid results retained.';
        $('#error').hidden = false;
        $('#status').textContent = 'INPUT ERROR / STALE';
        $('#status').className = 'risk warn';
    }
}
for (const f of fields) {
    inp(f.id).oninput = () => { inp(f.id + '-range').value = inp(f.id).value; void update(); };
    inp(f.id + '-range').oninput = () => { inp(f.id).value = inp(f.id + '-range').value; void update(); };
}
$('#reset').onclick = () => { fields.forEach(f => set(f.id, f.value)); void update(); };
$('#discount').onclick = () => { set('price', 90); void update(); };
$('#apply').onclick = () => { if (required !== null && required <= 1000000) {
    set('volume', required);
    void update();
} };
void update();
