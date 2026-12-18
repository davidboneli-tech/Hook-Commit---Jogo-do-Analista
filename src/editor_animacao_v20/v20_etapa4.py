"""Etapa 4 da versão 20 (18/12/2026): pontos presos e objeto na mão como faixas na linha do tempo.

Chamado pelo v20_patch.py depois da etapa 3: aplica_etapa4(troca).
Na linha do tempo, acima das marcas, cada coisa presa ganha uma linha com uma faixa:
  📌 pose mantida / 🔒 pontos bloqueados (vermelho), ✋ mão presa (azul), objeto na mão (verde).
Arrastar as pontas muda quando começa e termina; arrastar o meio leva a faixa inteira;
clicar leva a tela para aquele momento; botão direito tira (Ctrl+Z volta).
O formato do save não muda: usa os mesmos campos ini/fim/toda de antes.
"""


def aplica_etapa4(troca):
    # altura: linhas das faixas + linhas das marcas
    troca("""let losangos = [], G0 = 0, ltTodas = false;""",
          r"""let losangos = [], G0 = 0, ltTodas = false, faixas = [], YP = 0, arrF = null;
// 📌🔒✋: o que fica preso, cada um numa linha com a faixa de onde vale
function presosLT(st) {
 const L = [], d = dur();
 for (const a of st.ajustes || []) if (a.fixa != null) {
  const nome = a.ossosFixos ? '🔒 ' + a.ossosFixos.length + (a.ossosFixos.length > 1 ? ' pontos' : ' ponto') : '📌 ' + (a.parte === 'corpo' ? 'Corpo todo' : PARTES[a.parte] ? nomeCurto(a) : a.parte);
  L.push({ id: a.id, tipo: 'fixa', a, nome, cor: '214,59,42', ini: a.toda ? 0 : a.ini, fim: a.toda ? d : a.fim, suave: a.toda ? 0 : (a.suave ?? 0.3) });
 }
 for (const l of ['E', 'D']) if (st.maos && st.maos[l]) L.push({ id: 'mao' + l, tipo: 'mao', l, nome: '✋ Mão ' + (l === 'E' ? 'esq.' : 'dir.') + ' presa', cor: '47,123,224', ini: 0, fim: d, fixo: true });
 if (st.obj && st.obj.id) {
  let o = null; try { o = MAO.lista && MAO.lista.find(x => x.id === st.obj.id); } catch (e) {}
  L.push({ id: 'obj', tipo: 'obj', a: st.obj, nome: o ? o.icone + ' ' + o.nome : '✋ Objeto', cor: '46,140,80', ini: st.obj.ini ?? 0, fim: st.obj.fim ?? d });
 }
 return L;
}
function descFaixa(p) {
 const tr = p.ini <= 1e-3 && p.fim >= dur() - 1e-3 ? 'a animação toda' : 'de ' + fmt(p.ini, 1) + ' s a ' + fmt(p.fim, 1) + ' s';
 if (p.tipo === 'fixa') return p.nome + ': parado como em ' + fmt(p.a.fixa, 2) + ' s, ' + tr;
 if (p.tipo === 'mao') return p.nome + ' na animação toda (para soltar: botão direito ou "Mãos no lugar")';
 return p.nome + ' na mão ' + ((p.a.lado || 'D') === 'E' ? 'esquerda' : 'direita') + ', ' + tr;
}""")
    troca("""nG = !modoSeq && atual ? Math.max(1, linhasLT(ec()).length) : 0; tr.style.height = nG ? Math.max(30, Y0 + nG * LIN + 8) + 'px' : '';""",
          """nP = !modoSeq && atual ? presosLT(ec()).length : 0, nG = !modoSeq && atual ? Math.max(1, linhasLT(ec()).length) : 0; YP = nP * LIN + (nP ? 3 : 0); tr.style.height = nG ? Math.max(30, Y0 + YP + nG * LIN + 8) + 'px' : '';""")
    # a faixa fina antiga embaixo sai; as faixas novas entram depois do fundo dos nomes
    troca(""" // 📌/🔒: faixa fina embaixo, onde vale
 st.ajustes.forEach(a => {
  g.fillStyle = 'rgba(214,59,42,.55)'; const y = h - 4;
  if (a.toda) { g.fillRect(G0, y, w - G0, 3); return; }
  const X = s => xDe(s, w); g.fillRect(X(a.ini), y, Math.max(2, X(a.fim) - X(a.ini)), 3);
 });
""", "")
    troca(""" if (!G.length) { g.fillStyle = '#8a8170'; g.font = '700 11px Nunito, sans-serif'; g.fillText('Sem marcas. Pare num momento, toque numa parte do corpo e gire.', 8, Y0 + 14); }""",
          r""" faixas = [];
 presosLT(st).forEach((p, r) => {
  const y = Y0 + r * LIN + LIN / 2, x0 = xDe(p.ini, w), x1 = Math.max(x0 + 3, xDe(p.fim, w)), at = arrF && arrF.p.id === p.id;
  if (p.suave) { g.fillStyle = 'rgba(' + p.cor + ',.16)'; const s0 = xDe(Math.max(0, p.ini - p.suave), w), s1 = xDe(Math.min(dur(), p.fim + p.suave), w); g.fillRect(s0, y - 3, s1 - s0, 6); }
  g.fillStyle = 'rgba(' + p.cor + ',' + (at ? .9 : .6) + ')'; g.beginPath(); g.roundRect(x0, y - 4, x1 - x0, 8, 4); g.fill();
  if (!p.fixo) { g.fillStyle = 'rgba(' + p.cor + ',1)'; g.fillRect(x0, y - 5, 2, 10); g.fillRect(x1 - 2, y - 5, 2, 10); }
  if (p.tipo === 'fixa') { const xf = xDe(p.a.fixa, w); g.fillStyle = '#fff'; g.beginPath(); g.arc(xf, y, 2.6, 0, 7); g.fill(); g.strokeStyle = 'rgba(' + p.cor + ',1)'; g.lineWidth = 1; g.stroke(); }
  g.font = '800 10px Nunito, sans-serif'; g.fillStyle = 'rgb(' + p.cor + ')'; g.fillText(p.nome.length > 17 ? p.nome.slice(0, 16) + '…' : p.nome, 5, y + 3.5);
  faixas.push({ x0, x1, y, p });
 });
 if (YP) { g.fillStyle = 'rgba(42,64,89,.18)'; g.fillRect(0, Y0 + YP - 2, w, 1); }
 if (!G.length) { g.fillStyle = '#8a8170'; g.font = '700 11px Nunito, sans-serif'; g.fillText('Sem marcas. Pare num momento, toque numa parte do corpo e gire.', G0 + 8, Y0 + YP + 9); }""")
    troca("""  const y = Y0 + r * LIN + LIN / 2, sel = L[0].parte === parteSel""",
          """  const y = Y0 + YP + r * LIN + LIN / 2, sel = L[0].parte === parteSel""")

    # mexer nas faixas com o mouse
    troca("""trilha.addEventListener('pointerdown', e => {""", r"""function achaFaixa(e) {
 const r = trilha.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
 for (const f of faixas) {
  if (Math.abs(y - f.y) > LIN / 2 || x < f.x0 - 6 || x > f.x1 + 6) continue;
  if (f.p.fixo) return { f, onde: 'meio' };
  const d0 = Math.abs(x - f.x0), d1 = Math.abs(x - f.x1);
  return { f, onde: d0 <= 6 && d0 <= d1 ? 'ini' : d1 <= 6 ? 'fim' : 'meio' };
 }
 return null;
}
function tiraFaixa(p) {
 const st = ec();
 if (p.tipo === 'fixa') muda(() => { st.ajustes = st.ajustes.filter(a => a.id !== p.id); }, '🗑 Tirado: ' + p.nome + ' (Ctrl+Z volta)');
 else if (p.tipo === 'mao') muda(() => { st.maos[p.l] = false; }, '✋ Mão ' + (p.l === 'E' ? 'esquerda' : 'direita') + ' solta (Ctrl+Z volta)');
 else muda(() => { delete st.obj; }, '✋ Mão vazia (Ctrl+Z volta)');
}
trilha.addEventListener('pointerdown', e => {
 if (!modoSeq && e.button !== 2) { const fx = achaFaixa(e);
  if (fx) { trilha.setPointerCapture(e.pointerId); tocando = false; botaoTocar();
   arrF = { p: fx.f.p, onde: fx.f.p.fixo ? 'nada' : fx.onde, antes: JSON.stringify(estado), x0: e.clientX, i0: fx.f.p.ini, f0: fx.f.p.fim, mexeu: false };
   desenhaTrilha(); return; } }""")
    troca("""trilha.addEventListener('pointermove', e => {
 if (!trilha.hasPointerCapture(e.pointerId)) { trilha.style.cursor = !modoSeq && achaLosango(e) ? 'grab' : ''; return; }""",
          r"""trilha.addEventListener('pointermove', e => {
 if (!trilha.hasPointerCapture(e.pointerId)) { const fx = !modoSeq && achaFaixa(e); trilha.style.cursor = fx ? (fx.f.p.fixo ? 'pointer' : fx.onde === 'meio' ? 'grab' : 'ew-resize') : !modoSeq && achaLosango(e) ? 'grab' : ''; return; }
 if (arrF) {
  if (arrF.onde === 'nada' || (!arrF.mexeu && Math.abs(e.clientX - arrF.x0) < 4)) return;
  const r = trilha.getBoundingClientRect(), d = dur(), Q = v => Math.round(v * 30) / 30, um = 1 / 30;
  const dt = (e.clientX - arrF.x0) / Math.max(1, r.width - G0) * d;
  let ini = arrF.i0, fim = arrF.f0;
  if (arrF.onde === 'ini') ini = Math.max(0, Math.min(fim - um, Q(ini + dt)));
  else if (arrF.onde === 'fim') fim = Math.min(d, Math.max(ini + um, Q(fim + dt)));
  else { const k = Math.max(-ini, Math.min(d - fim, dt)); ini = Q(ini + k); fim = Q(fim + k); }
  const p = arrF.p, st = ec(), a = p.tipo === 'fixa' ? st.ajustes.find(z => z.id === p.id) : st.obj; if (!a) return;
  const toda = ini <= 1e-3 && fim >= d - 1e-3;
  if (p.tipo === 'fixa') { if (toda) { a.toda = true; a.modo = 'toda'; delete a.ini; delete a.fim; } else { a.toda = false; a.ini = ini; a.fim = fim; a.suave ??= 0.3; a.modo = fim >= d - 1e-3 ? 'fim' : 'perto'; } }
  else if (toda) { delete a.ini; delete a.fim; } else { a.ini = ini; a.fim = fim; }
  p.ini = ini; p.fim = fim; arrF.mexeu = true;
  t = arrF.onde === 'fim' ? fim : ini; aplica(); desenhaTrilha(); return;
 }""")
    troca("""trilha.addEventListener('pointerup', () => {
 if (!arrM) return;""",
          r"""trilha.addEventListener('pointerup', e => {
 if (arrF) { const a0 = arrF; arrF = null;
  if (a0.mexeu && a0.antes !== JSON.stringify(estado)) { hist.push(a0.antes); if (hist.length > 300) hist.shift(); futuro.length = 0; const p = presosLT(ec()).find(z => z.id === a0.p.id); depoisDeMudar(p ? descFaixa(p) : ''); }
  else { const r = trilha.getBoundingClientRect(); t = tDe(e.clientX - r.left, r.width); aplica(); desenhaTrilha(); aviso(descFaixa(a0.p) + (a0.p.fixo ? '' : '. Arraste as pontas para mudar; botão direito tira.'), 3500); }
  return; }
 if (!arrM) return;""")
    troca("""trilha.addEventListener('contextmenu', e => { e.preventDefault(); const hit""",
          """trilha.addEventListener('contextmenu', e => { e.preventDefault(); const fx = !modoSeq && achaFaixa(e); if (fx) { tiraFaixa(fx.f.p); return; } const hit""")
    troca("""<span class="lt-dica">◆ clique para ir · arraste para mudar o momento · botão direito tira</span>""",
          """<span class="lt-dica">◆ clique para ir · arraste para mudar o momento · faixas: arraste as pontas · botão direito tira</span>""")

    # ✋ objeto na mão: aponta para a faixa verde
    troca("""dica.textContent = 'Vale só para esta animação. Vai para o jogo junto com ela (🎮 Mandar para o jogo).';""",
          """dica.textContent = 'Na linha do tempo, a faixa verde mostra quando o objeto está na mão: arraste as pontas para ele aparecer ou sumir em outro momento. Vale só para esta animação.';""")
