// Teste lado a lado do CSS (etapa 5): para a tela atual, mede o estilo calculado de todos os elementos
// com o CSS original e com o limpo, e lista o que muda. Uso: await hcComparaCSS()
window.hcComparaCSS = async function () {
  if (!window.__cssTrocas) window.__cssTrocas = await fetch('/css_trocas.json').then(r => r.json());
  const docs = [['fora', document]];
  const ifr = document.querySelector('iframe');
  try { if (ifr && ifr.contentDocument && ifr.contentDocument.body) docs.push(['pc', ifr.contentDocument]); } catch (e) {}
  const res = { telas: [], faltou: 0, elementos: 0, difs: [] };
  for (const [pagina, doc] of docs) {
    const ts = __cssTrocas.filter(t => t.pagina === pagina);
    const estilos = [...doc.querySelectorAll('style')];
    const pares = [];
    for (const t of ts) {
      const el = estilos.find(s => s.textContent === t.original || s.__hcNovo === t.novo);
      if (!el) { res.faltou++; continue; }
      pares.push([el, t]);
    }
    const foto = () => {
      const out = [];
      const els = doc.querySelectorAll('html, body, body *');
      for (const el of els) for (const ps of [null, '::before', '::after']) {
        const cs = doc.defaultView.getComputedStyle(el, ps);
        const v = {};
        for (let i = 0; i < cs.length; i++) { const p = cs[i]; v[p] = cs.getPropertyValue(p); }
        out.push([el, ps, v]);
      }
      return out;
    };
    for (const [el, t] of pares) { el.textContent = t.original; }
    const A = foto();
    for (const [el, t] of pares) { el.textContent = t.novo; el.__hcNovo = t.novo; }
    const B = foto();
    for (const [el, t] of pares) { el.textContent = t.original; }
    res.telas.push(pagina + ': ' + pares.length + ' estilos, ' + A.length / 3 + ' elementos');
    res.elementos += A.length / 3;
    if (A.length !== B.length) { res.difs.push(pagina + ': número de elementos mudou'); continue; }
    for (let i = 0; i < A.length; i++) {
      const [el, ps, a] = A[i], b = B[i][2];
      for (const p in a) if (a[p] !== b[p]) {
        const nome = el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 3).join('.') : '') + (ps || '');
        res.difs.push(pagina + ' ' + nome + ' {' + p + ': ' + a[p] + ' → ' + b[p] + '}');
        if (res.difs.length > 60) return res;
      }
    }
  }
  return res;
};
'ok';
