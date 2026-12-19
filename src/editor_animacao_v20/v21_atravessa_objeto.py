"""Versão 21 do editor de animação (19/12/2026): aviso de quando o corpo atravessa o objeto do cenário.

Chamado pelo v20_patch.py depois da etapa 4: aplica_v21(troca).
Com um objeto do cenário na tela (mesa, sofá, xerox...), o editor confere a animação de 0,1 em 0,1 s
e, onde algum pedaço do corpo entra no objeto, aparece na linha do tempo uma linha "⚠ <parte>" para cada parte que entra (até 5)
com trechos laranja. Clicar num trecho leva a tela para aquele momento e diz quais partes entram e quanto.
É só um aviso: nada muda na animação nem no save. Quem corrige é o David.
"""


def aplica_v21(troca):
    troca('<span class="selo">versão 20</span>', '<span class="selo">versão 21</span>')

    # o detector
    troca("""function presosLT(st) {""", r"""// ⚠ atravessa o objeto do cenário: pontos da malha do personagem que ficam dentro do objeto
let atrObj = null, atrChave = '', atrRodando = false, atrTs = 0;
const ATR_FUNDO = 0.015, ATR_PASSO = 0.1, ATR_CEL = 0.04;
function atrMontaObj() {
 const o = objAtual && objLista && objLista.find(x => x.id === objAtual); if (!o || o.mao) return null;
 objG.updateMatrixWorld(true);
 const T = [], a = new V3(), b = new V3(), c = new V3();
 objG.traverse(m => {
  if (!m.isMesh) return; const p = m.geometry.attributes.position, ix = m.geometry.index, n = ix ? ix.count : p.count;
  for (let i = 0; i + 2 < n; i += 3) {
   a.fromBufferAttribute(p, ix ? ix.getX(i) : i).applyMatrix4(m.matrixWorld);
   b.fromBufferAttribute(p, ix ? ix.getX(i + 1) : i + 1).applyMatrix4(m.matrixWorld);
   c.fromBufferAttribute(p, ix ? ix.getX(i + 2) : i + 2).applyMatrix4(m.matrixWorld);
   T.push([a.x, a.y, a.z, b.x, b.y, b.z, c.x, c.y, c.z]);
  }
 });
 // uma grade por eixo: para cada ponto, olha as faces na reta que passa por ele em x, em y e em z
 const grade = (u, v) => { const G = new Map(); T.forEach((t, k) => {
  const u0 = Math.floor(Math.min(t[u], t[u + 3], t[u + 6]) / ATR_CEL), u1 = Math.floor(Math.max(t[u], t[u + 3], t[u + 6]) / ATR_CEL);
  const v0 = Math.floor(Math.min(t[v], t[v + 3], t[v + 6]) / ATR_CEL), v1 = Math.floor(Math.max(t[v], t[v + 3], t[v + 6]) / ATR_CEL);
  for (let x = u0; x <= u1; x++) for (let z = v0; z <= v1; z++) { const q = x + ',' + z; if (!G.has(q)) G.set(q, []); G.get(q).push(k); }
 }); return G; };
 const G = [grade(1, 2), grade(0, 2), grade(0, 1)]; // reta em x (plano y,z) · em y (plano x,z) · em z (plano x,y)
 return { T, G, nome: (o.icone ? o.icone + ' ' : '') + o.nome };
}
// numa reta pelo eixo e (0 x, 1 y, 2 z): a face mais perto de cada lado do ponto
function atrReta(M, e, P) {
 const u = e === 0 ? 1 : 0, v = e === 2 ? 1 : 2, L = M.G[e].get(Math.floor(P[u] / ATR_CEL) + ',' + Math.floor(P[v] / ATR_CEL));
 let mais = 1e9, menos = 1e9, nMais = 0; if (!L) return null;
 for (const k of L) {
  const t = M.T[k], au = t[u], av = t[v], bu = t[u + 3], bv = t[v + 3], cu = t[u + 6], cv = t[v + 6];
  const d = (bv - cv) * (au - cu) + (cu - bu) * (av - cv); if (Math.abs(d) < 1e-12) continue;
  const l1 = ((bv - cv) * (P[u] - cu) + (cu - bu) * (P[v] - cv)) / d, l2 = ((cv - av) * (P[u] - cu) + (au - cu) * (P[v] - cv)) / d, l3 = 1 - l1 - l2;
  if (l1 < 0 || l2 < 0 || l3 < 0) continue;
  const h = l1 * t[e] + l2 * t[e + 3] + l3 * t[e + 6] - P[e];
  if (h > 0 && h < mais) { mais = h; const ax = t[3] - t[0], ay = t[4] - t[1], az = t[5] - t[2], bx = t[6] - t[0], by = t[7] - t[1], bz = t[8] - t[2]; nMais = e === 0 ? ay * bz - az * by : e === 1 ? az * bx - ax * bz : ax * by - ay * bx; }
  else if (h <= 0 && -h < menos) menos = -h;
 }
 return { mais, menos, dentro: mais < 1e9 && nMais > 0 };
}
// dentro = a primeira face acima do ponto está virada para cima (o ponto está do lado de dentro dela).
// Quanto entrou = o menor caminho para sair, olhando para os 6 lados.
function atrDentro(M, x, y, z) {
 const P = [x, y, z], up = atrReta(M, 1, P); if (!up || !up.dentro) return 0;
 let f = Math.min(up.mais, up.menos);
 for (const e of [0, 2]) { const r = atrReta(M, e, P); if (r) f = Math.min(f, r.mais, r.menos); }
 return f;
}
let atrPts = null;
function atrPontos() { // um em cada 3 vértices, com a parte do corpo que mais o move
 if (atrPts && atrPts.m === malha) return atrPts.L;
 const g = malha.geometry, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, ossos = malha.skeleton.bones, L = [];
 for (let i = 0; i < g.attributes.position.count; i += 3) {
  let mx = -1, mb = 0; for (let k = 0; k < 4; k++) { const w = sw.getComponent(i, k); if (w > mx) { mx = w; mb = si.getComponent(i, k); } }
  const n = ossos[mb].name.replace('mixamorig', '').replace(/^:/, '');
  let p = parteDoOsso(n); if (!p) { const h = n.match(/^(Left|Right)Hand/); if (h) p = 'mao' + (h[1] === 'Left' ? 'E' : 'D'); }
  if (p && PARTES[p]) L.push(i, p);
 }
 atrPts = { m: malha, L }; return L;
}
async function atrConfere() {
 if (atrRodando) return;
 const id = atual && atual.id, chave = id && !modoSeq && objAtual ? PERS.id + '|' + id + '|' + objAtual + '|' + JSON.stringify(estado.clips[id] || {}) : '';
 if (chave === atrChave) return;
 if (!chave) { atrChave = ''; if (atrObj) { atrObj = null; desenhaTrilha(); } return; }
 if (Date.now() - atrTs < 700) return; // espera a pessoa parar de mexer
 const M = atrMontaObj(); if (!M || !malha) { atrChave = chave; atrObj = null; desenhaTrilha(); return; }
 atrRodando = true;
 try {
  const L = atrPontos(), d = clipes[id].duration, v = new V3(), fr = [];
  for (let t0 = 0; t0 <= d + 1e-6; t0 += ATR_PASSO * 8) {
   if (!atual || atual.id !== id || objAtual !== chave.split('|')[2]) return;
   for (let tt = t0; tt < t0 + ATR_PASSO * 8 - 1e-6 && tt <= d + 1e-6; tt += ATR_PASSO) {
    poseCorrigida(id, Math.min(tt, d), true); raiz.updateMatrixWorld(true);
    const P = {}, N = {};
    for (let j = 0; j < L.length; j += 2) {
     malha.getVertexPosition(L[j], v); v.applyMatrix4(malha.matrixWorld);
     const f = atrDentro(M, v.x, v.y, v.z);
     if (f > ATR_FUNDO) { const p = L[j + 1]; N[p] = (N[p] || 0) + 1; if (!(P[p] >= f)) P[p] = f; }
    }
    for (const p in N) if (N[p] < 3) delete P[p];
    fr.push({ t: Math.min(tt, d), P });
   }
   aplica(); await new Promise(r => setTimeout(r, 0));
  }
  // por parte do corpo: junta os momentos seguidos em trechos
  const partes = {};
  for (const f of fr) for (const p in f.P) {
   const L = partes[p] ||= { parte: p, pior: 0, segs: [] }; let g = L.segs[L.segs.length - 1];
   if (!g || f.t - g.fim > ATR_PASSO * 1.5) { g = { parte: p, ini: f.t, fim: f.t, pior: 0, tPior: f.t }; L.segs.push(g); }
   g.fim = f.t; if (f.P[p] > g.pior) { g.pior = f.P[p]; g.tPior = f.t; } L.pior = Math.max(L.pior, f.P[p]);
  }
  const linhas = Object.values(partes).sort((a, b) => b.pior - a.pior);
  for (const L of linhas) for (const g of L.segs) { g.ini = Math.max(0, g.ini - ATR_PASSO / 2); g.fim = Math.min(d, g.fim + ATR_PASSO / 2); }
  atrObj = { nome: M.nome, linhas }; atrChave = chave;
 } finally { atrRodando = false; aplica(); desenhaTrilha(); }
}
setInterval(() => { atrConfere(); }, 400);
function atrDesc(g) {
 const tr = g.fim - g.ini >= dur() - 0.11 ? 'na animação toda' : 'de ' + fmt(g.ini, 1) + ' s a ' + fmt(g.fim, 1) + ' s';
 return '⚠ ' + nomeCurto({ parte: g.parte }) + ' entra em ' + atrObj.nome + ' ' + tr + ' (até ' + fmt(Math.max(1, g.pior * 100), 0) + ' cm, aos ' + fmt(g.tPior, 1) + ' s)';
}
function presosLT(st) {""")
    # a linha do aviso entra por último nas faixas
    troca("""  L.push({ id: 'obj', tipo: 'obj', a: st.obj, nome: o ? o.icone + ' ' + o.nome : '✋ Objeto', cor: '46,140,80', ini: st.obj.ini ?? 0, fim: st.obj.fim ?? d });
 }
 return L;""", """  L.push({ id: 'obj', tipo: 'obj', a: st.obj, nome: o ? o.icone + ' ' + o.nome : '✋ Objeto', cor: '46,140,80', ini: st.obj.ini ?? 0, fim: st.obj.fim ?? d });
 }
 if (atrObj && atual && atrChave.split('|')[1] === atual.id) for (const A of atrObj.linhas.slice(0, 5)) L.push({ id: 'atr' + A.parte, tipo: 'atr', nome: '⚠ ' + nomeCurto({ parte: A.parte }), cor: '226,116,18', ini: 0, fim: d, fixo: true, segs: A.segs });
 return L;""")
    troca(""" if (p.tipo === 'mao') return p.nome + ' na animação toda (para soltar: botão direito ou "Mãos no lugar")';""",
          """ if (p.tipo === 'atr') return p.seg ? atrDesc(p.seg) : '⚠ Atravessa o objeto';
 if (p.tipo === 'mao') return p.nome + ' na animação toda (para soltar: botão direito ou "Mãos no lugar")';""")
    # desenho: cada trecho é uma faixa laranja separada
    troca(""" presosLT(st).forEach((p, r) => {
  const y = Y0 + r * LIN + LIN / 2,""", """ presosLT(st).forEach((p, r) => {
  if (p.segs) {
   const y = Y0 + r * LIN + LIN / 2;
   g.fillStyle = 'rgba(' + p.cor + ',.10)'; g.fillRect(G0, y - 4, w - G0, 8);
   for (const s of p.segs) {
    const x0 = xDe(s.ini, w), x1 = Math.max(x0 + 3, xDe(s.fim, w));
    g.fillStyle = 'rgba(' + p.cor + ',.85)'; g.beginPath(); g.roundRect(x0, y - 4, x1 - x0, 8, 3); g.fill();
    faixas.push({ x0, x1, y, p: Object.assign({}, p, { ini: s.ini, fim: s.fim, seg: s }) });
   }
   g.font = '800 10px Nunito, sans-serif'; g.fillStyle = 'rgb(' + p.cor + ')'; g.fillText(p.nome, 5, y + 3.5);
   return;
  }
  const y = Y0 + r * LIN + LIN / 2,""")
    # clicar num trecho vai para o pior momento dele; botão direito não tira (é só aviso)
    troca("""  else { const r = trilha.getBoundingClientRect(); t = tDe(e.clientX - r.left, r.width); aplica(); desenhaTrilha(); aviso(descFaixa(a0.p) + (a0.p.fixo ? '' : '. Arraste as pontas para mudar; botão direito tira.'), 3500); }""",
          """  else if (a0.p.tipo === 'atr') { t = a0.p.seg.tPior; tocando = false; botaoTocar(); aplica(); desenhaTrilha(); aviso(descFaixa(a0.p) + '. É só um aviso: corrija com as marcas.', 6000); }
  else { const r = trilha.getBoundingClientRect(); t = tDe(e.clientX - r.left, r.width); aplica(); desenhaTrilha(); aviso(descFaixa(a0.p) + (a0.p.fixo ? '' : '. Arraste as pontas para mudar; botão direito tira.'), 3500); }""")
    troca("""function tiraFaixa(p) {
 const st = ec();""", """function tiraFaixa(p) {
 if (p.tipo === 'atr') { aviso('⚠ Esse é só um aviso: ele some quando o corpo parar de entrar no objeto', 3000); return; }
 const st = ec();""")
    # o relógio da última mudança, para o aviso esperar a pessoa parar de mexer
    troca("""function depoisDeMudar(rotulo) {""", """function depoisDeMudar(rotulo) {
 atrTs = Date.now();""")
