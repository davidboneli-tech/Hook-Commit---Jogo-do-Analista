"""Editor de animação, versão 20 (18/12/2026): jeito novo com marcas (estilo Blender).

Uso: py -I -X utf8 v20_patch.py <index.html da v19> <saída> [teste]
  "teste" põe o selo e o aviso de página de teste.
O módulo novo fica em v20_marcas.js (entra antes de "aplicar as correções na pose").
"""
import sys, pathlib

AQUI = pathlib.Path(__file__).parent
src, dst = sys.argv[1], sys.argv[2]
TESTE = len(sys.argv) > 3 and sys.argv[3] == 'teste'
h = open(src, encoding='utf-8').read()


def troca(a, b, n=1):
    global h
    c = h.count(a)
    assert c == n, (c, a[:90])
    h = h.replace(a, b)


def bloco(ini, fim, novo):
    """troca do começo de `ini` até antes de `fim`"""
    global h
    i = h.index(ini)
    assert h.count(ini) == 1, ini[:80]
    j = h.index(fim, i)
    h = h[:i] + novo + h[j:]


# ---------- módulo das marcas ----------
modulo = open(AQUI / 'v20_marcas.js', encoding='utf-8').read()
troca('// ---------- aplicar as correções na pose ----------', modulo + '\n// ---------- aplicar as correções na pose ----------')

# ---------- estado ----------
troca("x.ajustes?.length || x.maos?.E", "x.ajustes?.length || x.marcas?.length || x.maos?.E")
troca(" if (ajSel && !ec().ajustes.find(a => a.id === ajSel)) ajSel = null;",
      " if (ajSel && !ec().ajustes.find(a => a.id === ajSel) && !(ec().marcas || []).find(a => a.id === ajSel)) ajSel = null;")

# ---------- pose corrigida ----------
bloco("function poseCorrigida(id, tv, semComparar) {", "// mão presa: braço e antebraço", r"""function poseCorrigida(id, tv, semComparar) { // a mesma função vai servir para mandar para o jogo (parte 5)
 posePura(tv);
 const st = estado.clips[id]; if (!st || (verOrig && !semComparar)) return;
 const dd = clipes[id].duration;
 if (precisaConverter(st)) converte(st, dd);
 const ativos = (st.ajustes || []).filter(a => peso(a, tv, dd) > 0), G = grupos(st);
 if (!ativos.length && !G.size) return;
 raiz.updateMatrixWorld(true);
 const travas = ['E', 'D'].filter(l => st.maos && st.maos[l]).map(l => {
  const L = l === 'E' ? 'Left' : 'Right', h = ossoPor[L + 'Hand'];
  return { L, p: h.getWorldPosition(new V3()), q: h.getWorldQuaternion(new QT()) };
 });
 // 📌 pose fixa: a parte fica como estava no quadro escolhido (o Mixamo para de mexer nela)
 for (const a of ativos) {
  if (a.fixa == null) continue;
  const w = peso(a, tv, dd), todo = a.parte === 'corpo', nomes = a.ossosFixos ? a.ossosFixos.map(OS) : todo ? null : ossosDe(a).map(([o]) => OS(o));
  for (const am of amostras) {
   if (!am.b.isBone || (nomes && !nomes.includes(am.b.name))) continue;
   if (am.prop === 'quaternion') am.b.quaternion.slerp(_qf.fromArray(am.it.evaluate(a.fixa)), w);
   else if (am.prop === 'position' && am.b.name === 'mixamorigHips' && (todo || (nomes && nomes.includes('mixamorigHips')))) am.b.position.lerp(_vf.fromArray(am.it.evaluate(a.fixa)), w);
  }
 }
 // ◆ marcas: em cada parte, a correção do momento sai da curva entre as marcas
 const contrib = new Map(), desloca = new V3();
 for (const [, L] of G) {
  const v = valorMarcas(L, tv), m0 = L[0];
  if (PARTES[m0.parte].tipo === 'posicao') { if (v.pos) desloca.add(v.pos); continue; }
  for (const [o, s] of ossosDe(m0)) { const qq = new QT().slerp(v.q, s); (contrib.get(o) || contrib.set(o, []).get(o)).push(qq); }
 }
 for (const b of malha.skeleton.bones) { // dos ossos de cima para os de baixo
  const lst = contrib.get(b.name.replace('mixamorig', '')); if (!lst) continue;
  for (const qq of lst) giraNoMundo(b, qq);
 }
 if (desloca.lengthSq() > 0) { // o corpo todo anda em relação ao chão (o quadril leva o resto junto)
  const h = ossoPor.Hips; raiz.updateMatrixWorld(true);
  h.position.copy(h.parent.worldToLocal(wp(h).add(desloca))); h.updateWorldMatrix(false, true);
 }
 for (const tr of travas) maoNoLugar(tr);
}
""")

# ---------- linha do tempo: uma linha por parte, com ◆ nas marcas ----------
troca("""function desenhaTrilha() {
 const cv = $('#trilha-cv'), w = cv.clientWidth, h = cv.clientHeight; if (!w) return;""",
      """let losangos = [], G0 = 0, ltTodas = false;
const LIN = 11, Y0 = 4;
// linhas da linha do tempo: por padrão só as partes que mudam com o tempo (2+ marcas) e a parte escolhida
function linhasLT(st) {
 const T = [...grupos(st)];
 const V = ltTodas ? T : T.filter(([k, L]) => L.length > 1 || (L[0].parte === parteSel && (L[0].osso || null) === ossoEdit()));
 const b = $('#bt-lt-todas'); if (b) { const esc = T.length - V.length; b.hidden = !T.length || (!esc && !ltTodas); b.textContent = ltTodas ? 'Só as que mexem' : '+' + esc + ' paradas'; }
 return V;
}
// com marcas, a linha do tempo ganha uma margem à esquerda para os nomes das partes (o tempo começa depois dela)
const xDe = (tv, w) => G0 + (dur() ? tv / dur() : 0) * (w - G0);
const tDe = (x, w) => Math.max(0, Math.min(1, (x - G0) / (w - G0))) * dur();
function desenhaTrilha() {
 { const tr = $('#trilha'), nG = !modoSeq && atual ? Math.max(1, linhasLT(ec()).length) : 0; tr.style.height = nG ? Math.max(30, Y0 + nG * LIN + 8) + 'px' : ''; G0 = nG ? 104 : 0; }
 const cv = $('#trilha-cv'), w = cv.clientWidth, h = cv.clientHeight; if (!w) return;""")
bloco(" const aj = ec().ajustes, faixa = 4, y0 = 14;", " // o que saiu do lugar: triângulo vermelho", r""" const st = ec(), G = linhasLT(st);
 losangos = [];
 // 📌/🔒: faixa fina embaixo, onde vale
 st.ajustes.forEach(a => {
  g.fillStyle = 'rgba(214,59,42,.55)'; const y = h - 4;
  if (a.toda) { g.fillRect(G0, y, w - G0, 3); return; }
  const X = s => xDe(s, w); g.fillRect(X(a.ini), y, Math.max(2, X(a.fim) - X(a.ini)), 3);
 });
 if (G0) { g.fillStyle = 'rgba(233,226,211,.9)'; g.fillRect(0, 0, G0 - 2, h); }
 if (!G.length) { g.fillStyle = '#8a8170'; g.font = '700 11px Nunito, sans-serif'; g.fillText('Sem marcas. Pare num momento, toque numa parte do corpo e gire.', 8, Y0 + 14); }
 G.forEach(([k, L], r) => {
  const y = Y0 + r * LIN + LIN / 2, sel = L[0].parte === parteSel && (L[0].osso || null) === ossoEdit();
  g.strokeStyle = sel ? 'rgba(230,173,42,.9)' : 'rgba(42,64,89,.25)'; g.lineWidth = sel ? 2 : 1;
  const x0 = xDe(L[0].t, w), x1 = xDe(L[L.length - 1].t, w);
  g.beginPath(); g.moveTo(L.length > 1 ? x0 : G0, y); g.lineTo(L.length > 1 ? x1 : w, y); g.stroke();
  const nm = nomeCurto(L[0]); g.font = '800 10px Nunito, sans-serif';
  g.fillStyle = sel ? '#8a5d00' : '#4a5563'; g.fillText(nm.length > 17 ? nm.slice(0, 16) + '…' : nm, 5, y + 3.5);
  for (const m of L) {
   const at = m.id === ajSel, s = at ? 6 : 5, x = Math.min(w - s, Math.max(G0 + s, xDe(m.t, w)));
   g.fillStyle = at ? '#e6ad2a' : sel ? '#2a4059' : '#7d8794';
   g.beginPath(); g.moveTo(x, y - s); g.lineTo(x + s, y); g.lineTo(x, y + s); g.lineTo(x - s, y); g.closePath(); g.fill();
   if (m.segura) { g.fillRect(x, y - 1, 8, 2); }
   losangos.push({ x, y, m });
  }
 });
""")

# ---------- avisos de cadeia: também com marcas ----------
troca(" const id = atual.id, st = ec(); if (!st.ajustes.length) return [];",
      " const id = atual.id, st = ec(); if (!st.ajustes.length && !(st.marcas || []).length) return [];")
troca(" if (!st || !st.ajustes.length) { const v = document.createElement('div'); v.className = 'sub'; v.textContent = 'Faça uma correção",
      " if (!st || (!st.ajustes.length && !(st.marcas || []).length)) { const v = document.createElement('div'); v.className = 'sub'; v.textContent = 'Faça uma correção")

# ---------- escolher parte ----------
troca(""" parteSel = k; const P = PARTES[k]; if (P.lado) ladoSel = P.lado;
 const lst = ec().ajustes.filter(a => a.parte === k && a.fixa == null && cobreAgora(a)); ajSel = lst.length ? lst[lst.length - 1].id : null;""",
      """ if (parteSel !== k) ossoSel = null;
 parteSel = k; const P = PARTES[k]; if (P.lado) ladoSel = P.lado;
 { const tv = Math.min(tVisto(), dur()), m = (ec().marcas || []).find(z => z.parte === k && (z.osso || null) === ossoSel && Math.abs(z.t - tv) < TOL); ajSel = m ? m.id : null; }""")
troca("(ec().ajustes.some(a => a.parte === k) ? ' tem' : '')", "(ec().ajustes.some(a => a.parte === k) || (ec().marcas || []).some(a => a.parte === k) ? ' tem' : '')")

# ---------- painel de poses ----------
bloco("function desenhaPoses() {", "let ajusteFinoAberto = false", r"""function desenhaPoses() {
 if (!atual) return;
 botoesPartes();
 const st = ec(); st.marcas ||= []; $('#trava-E').checked = st.maos.E; $('#trava-D').checked = st.maos.D;
 $('#n-maos').textContent = st.maos.E && st.maos.D ? 'as duas presas' : st.maos.E ? 'esquerda presa' : st.maos.D ? 'direita presa' : '';
 // lista: uma linha por parte com marcas (e os 📌/🔒)
 const l = $('#lista-corr'); l.innerHTML = ''; const G = [...grupos(st)];
 $('#n-corr').textContent = st.marcas.length ? st.marcas.length + ' ◆' : (st.ajustes.length ? st.ajustes.length : '0');
 if (!G.length && !st.ajustes.length) { const v = document.createElement('div'); v.className = 'sub'; v.textContent = 'Nenhuma marca ainda. Pare num momento, toque numa parte do corpo e gire.'; l.append(v); }
 for (const [, L] of G) {
  const m0 = L[0], r = document.createElement('div'); r.className = 'cr' + (m0.parte === parteSel && (m0.osso || null) === ossoEdit() ? ' at' : '');
  const sp = document.createElement('span'); sp.textContent = PARTES[m0.parte].nome + (m0.osso ? ' · só ' + nomeOsso(m0.osso).split(' (')[0] : '');
  const sm = document.createElement('small'); sm.textContent = L.length === 1 ? '1 marca: vale na animação toda' : L.length + ' marcas: ' + L.map(m => fmt(m.t, 1) + ' s').join(' · '); sp.append(sm);
  const x = document.createElement('button'); x.textContent = '🗑'; x.title = 'Tirar todas as marcas desta parte';
  x.onclick = e => { e.stopPropagation(); tiraGrupo(m0.parte, m0.osso); };
  r.onclick = () => { escolheParte(m0.parte); ossoSel = m0.osso || null; const tv = Math.min(tVisto(), dur()); const m = L.find(z => Math.abs(z.t - tv) < TOL); ajSel = m ? m.id : null; desenhaPoses(); desenhaTrilha(); };
  r.append(sp, x); l.append(r);
 }
 for (const a of st.ajustes) {
  const r = document.createElement('div'); r.className = 'cr';
  const sp = document.createElement('span'); sp.textContent = PARTES[a.parte].nome;
  const sm = document.createElement('small'); sm.textContent = descreve(a) + ' · ' + descTrecho(a); sp.append(sm);
  const x = document.createElement('button'); x.textContent = '🗑'; x.title = 'Apagar';
  x.onclick = e => { e.stopPropagation(); muda(() => { st.ajustes = st.ajustes.filter(z => z.id !== a.id); }, '🗑 Apagado'); };
  r.append(sp, x); l.append(r);
 }
 // cartão da parte escolhida
 const C = $('#cartao-parte');
 if (!parteSel) { C.hidden = true; return; }
 C.hidden = false; C.innerHTML = '';
 { const g = PARTES[parteSel].lado ? $('#grp-membros') : $('#grp-centro'); g.querySelector('.dob-c').append(C); g.open = true; }
 const P = PARTES[parteSel], tv = Math.min(tVisto(), dur()), Lp = marcasDe(st, parteSel, ossoEdit());
 const a = Lp.find(z => Math.abs(z.t - tv) < TOL) || null;
 if (a) ajSel = a.id;
 const tt = document.createElement('div'); tt.className = 'tit2'; tt.textContent = '🎯 ' + P.nome + (ossoEdit() ? ' · só ' + nomeOsso(ossoEdit()).split(' (')[0] : ''); C.append(tt);
 const CC = document.createElement('div'); CC.className = 'dob-c'; C.append(CC);
 // o que acontece se girar agora
 { const n = document.createElement('div'); n.className = 'nota mk';
  n.textContent = a ? '◆ Marca aos ' + fmt(a.t) + ' s. Girar agora muda esta marca.' + (Lp.length === 1 ? ' É a única: vale na animação toda.' : '')
   : Lp.length ? 'Sem marca neste momento (' + Lp.length + (Lp.length > 1 ? ' marcas' : ' marca') + ' nesta parte). Girar cria uma marca aqui.'
   : 'Nenhuma marca nesta parte. Girar cria a primeira, que vale na animação toda.';
  CC.append(n); }
 if (P.lado && st.maos[P.lado] && ['braco', 'antebraco', 'mao'].includes(P.membro)) {
  const n = document.createElement('div'); n.className = 'nota'; n.textContent = '✋ A mão ' + (P.lado === 'E' ? 'esquerda' : 'direita') + ' está presa no lugar, então este braço se ajusta sozinho. Para mexer nele, solte a mão em "Mãos no lugar".'; CC.append(n);
 }
 // andar entre as marcas desta parte e tirar marcas
 { const lin = document.createElement('div'); lin.className = 'linha-bt';
  const b1 = document.createElement('button'); b1.className = 'bt cinza mini'; b1.textContent = '‹◆'; b1.title = 'Vai para a marca anterior desta parte'; b1.disabled = !Lp.length; b1.onclick = () => irMarca(-1, true);
  const b2 = document.createElement('button'); b2.className = 'bt cinza mini'; b2.textContent = '◆›'; b2.title = 'Vai para a próxima marca desta parte'; b2.disabled = !Lp.length; b2.onclick = () => irMarca(1, true);
  const b3 = document.createElement('button'); b3.className = 'bt cinza mini'; b3.textContent = '✕ Tirar'; b3.disabled = !a; b3.title = 'Tira só a marca deste momento (tecla Delete)'; b3.onclick = () => tiraMarca(a);
  const b4 = document.createElement('button'); b4.className = 'bt verm mini'; b4.textContent = '🗑 Todas'; b4.title = 'Tira todas as marcas desta parte'; b4.disabled = !Lp.length; b4.onclick = () => tiraGrupo(parteSel, ossoEdit());
  lin.append(b1, b2, b3, b4); CC.append(lin); }
 // quanto por clique
 const ehPos = P.tipo === 'posicao';
 const pq = document.createElement('div'); pq.className = 'pil';
 { const r = document.createElement('span'); r.textContent = ehPos ? 'Passo (cm)' : 'Passo'; r.style.cssText = 'align-self:center;padding:0 6px;font-weight:800;font-size:12px;color:var(--mut)'; pq.append(r); }
 for (const g of ehPos ? [0.5, 1, 2, 5] : [1, 2, 5, 10]) { const b = document.createElement('button'); b.textContent = ehPos ? fmt(g, g < 1 ? 1 : 0) : g + '°'; b.className = g === (ehPos ? passoCm : passo) ? 'at' : ''; b.onclick = () => { if (ehPos) passoCm = g; else passo = g; desenhaPoses(); }; pq.append(b); }
 CC.append(pq);
 // rotação X, Y, Z: número com ▴ ▾ (segurar repete, rodinha do mouse também) e barra; cores do círculo
 const ex = document.createElement('div'); ex.className = 'eixos2';
 const nomes = ehPos ? ['lado', 'altura', 'frente'] : ['frente', 'virar', 'inclinar'];
 const dicas = ehPos ? ['+ esquerda dele, − direita', '+ sobe, − desce', '+ frente, − trás'] : ['+ para frente, − para trás', '+ vira para a esquerda dele, − direita', '+ inclina para a direita dele, − esquerda'];
 const tit = document.createElement('div'); tit.className = 'tit2'; tit.textContent = ehPos ? '📍 Posição (cm)' : '↻ Rotação (°)'; tit.title = 'Em relação ao original do Mixamo, neste momento: 0 = como veio'; ex.append(tit);
 const vals = valoresEixos(a, ehPos), lim = ehPos ? 50 : 180;
 nomes.forEach((nm, i) => {
  const r = document.createElement('div'); r.className = 'eixo2 ax' + i; r.title = dicas[i];
  const L = document.createElement('b'); L.textContent = 'XYZ'[i];
  const sp = document.createElement('span'); sp.textContent = nm;
  const st2 = document.createElement('span'); st2.className = 'stp';
  const inp = document.createElement('input'); inp.type = 'number'; inp.id = 'eixo-n' + i; inp.step = ehPos ? '0.5' : '1'; inp.value = (+vals[i]).toFixed(1);
  inp.onchange = () => { const v = parseFloat(String(inp.value).replace(',', '.')); if (!isFinite(v)) return; editaInicio(); setEixo(i, THREE.MathUtils.clamp(v, -lim, lim)); editaFim(); };
  const up = document.createElement('button'); up.textContent = '▴'; up.title = 'Aumentar (segure para repetir)';
  const dn = document.createElement('button'); dn.textContent = '▾'; dn.title = 'Diminuir (segure para repetir)';
  for (const [bt, sg] of [[up, 1], [dn, -1]]) segurarRepete(bt, () => passoEixo(i, sg, lim));
  st2.append(inp, up, dn);
  st2.addEventListener('wheel', e => { if (!e.deltaY) return; e.preventDefault(); editaInicio(); passoEixo(i, e.deltaY < 0 ? 1 : -1, lim); clearTimeout(rodaT); rodaT = setTimeout(() => editaFim(), 400); }, { passive: false });
  r.append(L, sp, st2);
  const rg = document.createElement('input'); rg.type = 'range'; rg.className = 'barra ax' + i; rg.id = 'eixo-r' + i; rg.min = -lim; rg.max = lim; rg.step = ehPos ? '0.5' : '1'; rg.value = vals[i];
  rg.addEventListener('pointerdown', () => editaInicio());
  rg.addEventListener('input', () => { editaInicio(); setEixo(i, +rg.value); });
  rg.addEventListener('change', () => editaFim());
  ex.append(r, rg);
 });
 const rs = document.createElement('button'); rs.className = 'bt cinza peq'; rs.textContent = '↺ Voltar ao original aqui';
 rs.title = 'Esta marca fica sem correção (como o Mixamo)';
 rs.onclick = () => muda(() => { const m = ajusteParaEditar(); if (m.pos) m.pos = [0, 0, 0]; m.q = [0, 0, 0, 1]; }, '↺ Como o original neste momento');
 ex.append(rs);
 CC.append(ex);
 // botões de direção (recolhidos)
 const lista = ehPos ? BOTOES_POS : BOTOES[P.tipo];
 const bd = document.createElement('details'); bd.className = 'fino'; bd.open = botoesAbertos; bd.ontoggle = () => { botoesAbertos = bd.open; };
 const bs = document.createElement('summary'); bs.textContent = '↕ Botões de direção'; bd.append(bs);
 const bdc = document.createElement('div'); bd.append(bdc);
 const ds = document.createElement('div'); ds.className = 'tiles' + (lista.length === 6 ? ' t3' : '');
 for (const [k, rot] of lista) { const [ic, tx] = rot.split('|'); const b = document.createElement('button'); const e = document.createElement('em'); e.textContent = ic; b.append(e, tx); b.onclick = () => clicaDirecao(k); ds.append(b); }
 bdc.append(ds); CC.append(bd);
 // 📌 manter a pose desta parte (fica para a etapa dos pontos presos)
 { const b = document.createElement('button'); b.className = 'bt cinza peq'; b.textContent = '📌 Manter esta pose na animação toda';
  b.title = 'A parte fica como está neste quadro, a animação toda. As marcas continuam valendo por cima.';
  b.onclick = () => fixaPose(parteSel); CC.append(b); }
 // ajuste fino
 const fd = document.createElement('details'); fd.className = 'fino'; fd.open = ajusteFinoAberto; fd.ontoggle = () => { ajusteFinoAberto = fd.open; };
 const su = document.createElement('summary'); su.textContent = '🔧 Ajuste fino'; fd.append(su);
 const fi = document.createElement('div'); fd.append(fi);
 if (!ehPos && P.ossos.length > 1) {
  const so = document.createElement('div'); so.className = 'num';
  const sl = document.createElement('span'); sl.textContent = 'Osso'; sl.style.flex = 'none';
  const se = document.createElement('select');
  se.add(new Option('Todos da parte, divididos (suave)', ''));
  for (const [o] of P.ossos) se.add(new Option('Só ' + nomeOsso(o), o));
  se.value = ossoEdit() || ''; se.onchange = () => { ossoSel = se.value || null; ajSel = null; desenhaPoses(); desenhaTrilha(); };
  so.append(sl, se); fi.append(so);
 }
 if (a) {
  const cb = document.createElement('label'); cb.className = 'chk';
  const ci = document.createElement('input'); ci.type = 'checkbox'; ci.checked = !!a.segura;
  ci.onchange = () => muda(() => { const m = ajusteParaEditar(); if (ci.checked) m.segura = true; else delete m.segura; }, ci.checked ? '⏸ Fica parada até a próxima marca' : '〰 Vai suave até a próxima marca');
  const cs = document.createElement('span'); cs.textContent = 'Segurar parado até a próxima marca'; cb.append(ci, cs); fi.append(cb);
  fi.append(campoNum('Momento desta marca (s)', a.t, 1 / 30, 2, v => moveMarca(a, v)));
 }
 const s = document.createElement('div'); s.className = 'sub'; s.textContent = 'Os graus ficam nos eixos X, Y e Z, no alto do cartão, no espaço do personagem (de frente para ele). O original do Mixamo nunca muda: as marcas ficam por cima.'; fi.append(s);
 CC.append(fd);
}
function moveMarca(m, v) {
 const d = dur(), nt = +THREE.MathUtils.clamp(Math.round(v * 30) / 30, 0, d).toFixed(4);
 if ((ec().marcas || []).some(z => z !== m && chaveM(z) === chaveM(m) && Math.abs(z.t - nt) < TOL)) { aviso('Já existe uma marca desta parte nesse momento', 1800); return; }
 muda(() => { const z = ec().marcas.find(x => x.id === m.id); if (z) z.t = nt; }, '◆ Marca movida para ' + fmt(nt) + ' s'); t = nt; aplica();
}
""")

# ---------- editar = criar ou trocar a marca do momento ----------
bloco("const cobreAgora = a =>", "function valoresEixos(a, ehPos)", r"""const cobreAgora = a => peso(a, Math.min(tVisto(), dur()), dur()) > 0.999;
function ajusteDaTela(st) { // a marca desta parte no momento da tela (ou nada: aí a edição cria uma)
 const tv = Math.min(tVisto(), dur()), o = ossoEdit();
 const m = (st.marcas || []).find(z => z.parte === parteSel && (z.osso || null) === o && Math.abs(z.t - tv) < TOL);
 if (m) ajSel = m.id;
 return m || null;
}
""")
troca("function valoresEixos(a, ehPos) { if (!a) return [0, 0, 0]; return ehPos ? a.pos.map(v => v * 100) : eulerDe(a); }",
      """function valoresEixos(a, ehPos) {
 if (!a) { const v = valorAgora(); if (!v) return [0, 0, 0]; return ehPos ? (v.pos ? v.pos.toArray() : [0, 0, 0]).map(x => x * 100) : eulerDe({ q: v.q.toArray() }); }
 return ehPos ? (a.pos || [0, 0, 0]).map(v => v * 100) : eulerDe(a);
}""")
bloco("function novoAjuste(st) {", "function clicaDirecao(k) {", r"""function novoAjuste(st) { // marca nova neste momento, começando do valor que a curva já tem aqui (nada pula)
 const tv = +Math.min(tVisto(), dur()).toFixed(4), o = ossoEdit(), L = marcasDe(st, parteSel, o);
 const v = L.length ? valorMarcas(L, tv) : { q: new QT(), pos: null };
 const m = { id: novoId(), parte: parteSel, osso: o, t: tv, q: v.q.toArray() };
 if (PARTES[parteSel].tipo === 'posicao') m.pos = (v.pos || new V3()).toArray();
 (st.marcas ||= []).push(m); ajSel = m.id;
 aviso('◆ Marca nova: ' + PARTES[parteSel].nome + ' aos ' + fmt(tv) + ' s' + (L.length ? '' : ' (vale na animação toda)'), 1800);
 return m;
}
""")

# ---------- contagens ----------
troca(" const n = (estado.clips[a.id]?.ajustes.length) || 0;\n  if (n) { const i = document.createElement('i'); i.textContent = n + (n > 1 ? ' correções' : ' correção'); b.append(i); }",
      " const n = (estado.clips[a.id]?.marcas?.length || 0) + (estado.clips[a.id]?.ajustes?.filter(z => z.fixa != null).length || 0), velho = estado.clips[a.id] && precisaConverter(estado.clips[a.id]);\n  if (n || velho) { const i = document.createElement('i'); i.textContent = velho ? 'correções antigas' : n + (n > 1 ? ' marcas' : ' marca'); b.append(i); }")
troca("$('#bt-limpar').onclick = () => { if (!ec().ajustes.length) return; muda(() => { ec().ajustes = []; }, '🗑 Correções apagadas (dá para desfazer)'); };",
      "$('#bt-limpar').onclick = () => { if (!ec().ajustes.length && !(ec().marcas || []).length) return; muda(() => { ec().ajustes = []; ec().marcas = []; }, '🗑 Marcas e correções apagadas (dá para desfazer)'); };")
troca("if (!clips[k].ajustes.length && !clips[k].maos.E", "if (!clips[k].ajustes.length && !(clips[k].marcas || []).length && !clips[k].maos.E")
troca("await db.doc(DOC).set({ versao: 3, clips,", "await db.doc(DOC).set({ versao: 4, clips,")
troca("""   const n = Object.values(estado.clips).reduce((x, c) => x + (c.ajustes?.length || 0), 0);
   if (n) aviso('📂 ' + n + (n > 1 ? ' correções salvas foram abertas' : ' correção salva foi aberta'), 2400);""",
      """   const n = Object.values(estado.clips).reduce((x, c) => x + (c.marcas?.length || 0) + (c.ajustes?.length || 0), 0);
   if (n) aviso('📂 O que você salvou foi aberto', 2400);
   converteAbertas();""")
troca("sm.textContent = '← ' + nomeAni(J[k].clip) + ((c?.ajustes?.length) ? ' · ' + c.ajustes.length + ' correç' + (c.ajustes.length > 1 ? 'ões' : 'ão') : '')",
      "sm.textContent = '← ' + nomeAni(J[k].clip) + ((c?.marcas?.length) ? ' · ' + c.marcas.length + (c.marcas.length > 1 ? ' marcas' : ' marca') : '')")
troca("{ versao: 3, clips: {} };", "{ versao: 4, clips: {} };")
troca("d.versao = 3; d.salvo_em", "d.versao = 4; d.salvo_em")
troca("ajustes: estado.clips[id]?.ajustes?.length || 0, de:", "ajustes: estado.clips[id]?.ajustes?.length || 0, marcas: estado.clips[id]?.marcas?.length || 0, de:")

# ao abrir uma animação, as correções antigas dela viram marcas
troca(" atual = a; t = 0; ajSel = null;", " atual = a; t = 0; ajSel = null;\n { const s = estado.clips[a.id]; if (s && precisaConverter(s)) { const n = converte(s, c.duration); if (n) aviso('◆ As correções antigas de ' + a.nome + ' viraram ' + n + ' marcas. O movimento continua igual. Confira e salve (💾).', 5000); } }")

# ---------- arrastar e tirar marcas na linha do tempo ----------
bloco("trilha.addEventListener('pointerdown', e =>", "addEventListener('keydown', e => {", r"""let arrM = null;
function achaLosango(e) {
 const r = trilha.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
 let melhor = null, dm = 9 * 9;
 for (const L of losangos) { const dd = (L.x - x) ** 2 + (L.y - y) ** 2; if (dd < dm) { dm = dd; melhor = L; } }
 return melhor;
}
trilha.addEventListener('pointerdown', e => {
 trilha.setPointerCapture(e.pointerId); tocando = false; botaoTocar();
 if (e.button === 2) return;
 const hit = !modoSeq && achaLosango(e);
 if (hit) {
  const m = hit.m; arrM = { id: m.id, antes: JSON.stringify(estado), mexeu: false };
  if (m.parte !== parteSel || (m.osso || null) !== ossoSel) { if (!document.body.classList.contains('m-poses')) modo('poses'); escolheParte(m.parte); ossoSel = m.osso || null; }
  t = m.t; ajSel = m.id; aplica(); desenhaPoses(); desenhaTrilha(); return;
 }
 arrasta(e);
});
trilha.addEventListener('pointermove', e => {
 if (!trilha.hasPointerCapture(e.pointerId)) { trilha.style.cursor = !modoSeq && achaLosango(e) ? 'grab' : ''; return; }
 if (!arrM) { arrasta(e); return; }
 const m = (ec().marcas || []).find(z => z.id === arrM.id); if (!m) return;
 const r = trilha.getBoundingClientRect(), d = dur();
 const nt = +THREE.MathUtils.clamp(Math.round(tDe(e.clientX - r.left, r.width) * 30) / 30, 0, d).toFixed(4);
 if (nt === m.t || ec().marcas.some(z => z !== m && chaveM(z) === chaveM(m) && Math.abs(z.t - nt) < TOL)) return;
 m.t = nt; t = nt; arrM.mexeu = true; aplica(); desenhaTrilha();
});
trilha.addEventListener('pointerup', () => {
 if (!arrM) return; const a0 = arrM; arrM = null;
 if (a0.mexeu && a0.antes !== JSON.stringify(estado)) { hist.push(a0.antes); if (hist.length > 300) hist.shift(); futuro.length = 0; const m = ec().marcas.find(z => z.id === a0.id); depoisDeMudar(m ? '◆ Marca movida para ' + fmt(m.t) + ' s' : ''); }
});
trilha.addEventListener('contextmenu', e => { e.preventDefault(); const hit = !modoSeq && achaLosango(e); if (hit) tiraMarca(hit.m); });
""")
troca(" else if (e.code === 'Home') { t = 0; aplica(); }",
      """ else if (e.code === 'Home') { t = 0; aplica(); }
 else if ((e.code === 'Delete' || e.code === 'Backspace') && ajSel && atual) { const m = (ec().marcas || []).find(z => z.id === ajSel); if (m) { e.preventDefault(); tiraMarca(m); } }
 else if (e.code === 'BracketLeft' || e.code === 'PageUp') { e.preventDefault(); irMarca(-1, false); }
 else if (e.code === 'BracketRight' || e.code === 'PageDown') { e.preventDefault(); irMarca(1, false); }""")

# botões ◆ na linha do tempo
troca("""<div class="lt-cab">⏱ Linha do tempo <span id="lt-nome"></span><b id="lt-tempo">0,00 s</b></div>""",
      """<div class="lt-cab">⏱ Linha do tempo <span id="lt-nome"></span><button class="lt-mk" id="bt-mk-ant" title="Marca anterior ( [ )">‹◆</button><button class="lt-mk" id="bt-mk-prox" title="Próxima marca ( ] )">◆›</button><button class="lt-mk" id="bt-lt-todas" hidden title="Mostra ou esconde as partes que ficam paradas (com uma marca só)"></button><span class="lt-dica">◆ clique para ir · arraste para mudar o momento · botão direito tira</span><b id="lt-tempo">0,00 s</b></div>""")
troca("$('#bt-desfazer').onclick = desfazer;", "$('#bt-mk-ant').onclick = () => irMarca(-1, false); $('#bt-mk-prox').onclick = () => irMarca(1, false); $('#bt-lt-todas').onclick = () => { ltTodas = !ltTodas; desenhaTrilha(); };\n$('#bt-desfazer').onclick = desfazer;")
troca("</style>\n\n<div id=\"carregando\">", """.lt-mk{border:0;border-radius:8px;background:#e9e2d3;color:#2a4059;font-weight:900;font-size:12px;padding:2px 8px;margin-left:6px;cursor:pointer}
.lt-mk:hover{background:#ddd3bf}
.bt.mini{padding:4px 6px;font-size:12px;border-radius:9px;gap:3px;box-shadow:0 2px 0 rgba(0,0,0,.12)}
.lt-dica{font-size:11px;color:var(--mut);font-weight:700;margin-left:8px}
.nota.mk{background:#f6efdc;border-left:3px solid #e6ad2a}
@media (max-width:1500px){.lt-dica{display:none}}
.selo.teste{background:#c4452c;color:#fff}
</style>

<div id="carregando">""")

troca("'💡 Clique numa parte do personagem e use os botões à direita. Ctrl+Z desfaz.'",
      "'💡 Pare no momento, toque numa parte do corpo e gire: fica uma ◆ marca ali. Uma marca vale na animação toda. Ctrl+Z desfaz.'")
troca("<span class=\"selo\">versão 19</span>", "<span class=\"selo\">versão 20</span>")
troca("versão 17 (todos os NPCs", "versão 20, marcas como no Blender (antes: versão 17, todos os NPCs")

# linha do tempo com margem: régua, cabeça, avisos e arrastar usam o mesmo mapa
troca("  const x = (i / 10) / d * w, seg = i % 10 === 0;", "  const x = xDe(i / 10, w), seg = i % 10 === 0;")
troca("  const x = it.tMax / d * w; g.fillStyle = '#c4452c';", "  const x = xDe(it.tMax, w); g.fillStyle = '#c4452c';")
troca(" $('#cabeca').style.left = (d ? tv / d * 100 : 0) + '%';", " $('#cabeca').style.left = 'calc(' + G0 + 'px + (100% - ' + G0 + 'px) * ' + (d ? tv / d : 0) + ')';")
troca("t = Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * dur(); aplica(); }", "t = tDe(e.clientX - r.left, r.width); aplica(); }")

# ---------- etapa 3: fantasma, copiar e colar, atravessar ----------
sys.path.insert(0, str(AQUI))
from v20_etapa3 import aplica_etapa3
aplica_etapa3(troca)
from v20_etapa4 import aplica_etapa4
aplica_etapa4(troca)
from v21_atravessa_objeto import aplica_v21
aplica_v21(troca)

if TESTE:
    troca("<title>Editor de animação</title>", "<title>Editor de animação · teste</title>")
    troca("<span class=\"selo\">versão 21</span>", "<span class=\"selo teste\" title=\"O que você salvar aqui não muda o editor oficial\">🧪 TESTE · versão 21</span>")

open(dst, 'w', encoding='utf-8').write(h)
print('ok', len(h))
