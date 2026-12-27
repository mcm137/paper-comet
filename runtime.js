// Loads the data files and runs the page's drawings. Replaces the Claude dashboard runtime.
(() => {
  const D = {}, C = {}, W = {}, L = [];
  const all = () => { L.forEach((f) => f()); Object.keys(W).forEach(run); };
  const run = (n) => document.querySelectorAll('[data-draw="' + n + '"]').forEach((e) => { if (!e.closest('[hidden]')) W[n](e); });
  const cache = {};
  window.dash = {
    colors: ['#28a9e0', '#ef6729'],
    calc: (id, o) => { C[id] = o; },
    data: (id) => {
      if (C[id]) {
        const src = C[id].inputs.map((i) => dash.data(i)), bad = src.find((s) => s.status !== 'ok');
        if (bad) return { status: bad.status, data: [] };
        return { status: 'ok', data: cache[id] || (cache[id] = C[id].fn(...src.map((s) => s.data))) };
      }
      return D[id] || { status: 'loading', data: [] };
    },
    onData: (f) => { L.push(f); f(); },
    draw: (n, f) => { if (f) W[n] = f; run(n); },
  };
  ['daily', 'nayax', 'actions', 'notes'].forEach((id) =>
    d3.csv('data/' + id + '.csv', { cache: 'no-store' })
      .then((r) => { D[id] = { status: 'ok', data: r }; })
      .catch(() => { D[id] = { status: 'error', data: [] }; })
      .finally(all));
  let w = innerWidth, t;
  addEventListener('resize', () => { if (innerWidth === w) return; w = innerWidth; clearTimeout(t); t = setTimeout(all, 120); });
})();
