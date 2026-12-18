
// ======== versão 20 (18/12/2026): jeito novo, como no Blender — marcas ========
// clips[id].marcas = [{ id, parte, osso, t, q:[x,y,z,w], pos?:[x,y,z], segura? }]
// Cada marca é a correção daquela parte naquele momento (como a "keyframe" do Blender, com o "auto keying" sempre ligado).
// Uma marca só: vale na animação toda. Duas ou mais: a parte vai de uma pose para a outra, entrando e saindo suave
// (curva automática sem passar do ponto, como a "Auto Clamped" do Blender). O original do Mixamo nunca muda.
// clips[id].ajustes fica só com 📌 pose mantida e 🔒 pontos bloqueados.
const TOL = 0.5 / 30;
const chaveM = m => m.parte + '|' + (m.osso || '');
let ossoSel = null;
const ossoEdit = () => ossoSel;
function grupos(st) {
 const G = new Map();
 for (const m of (st && st.marcas) || []) { const k = chaveM(m); (G.get(k) || G.set(k, []).get(k)).push(m); }
 for (const L of G.values()) L.sort((a, b) => a.t - b.t);
 return G;
}
function rotvec(q) { const s = Math.hypot(q.x, q.y, q.z); if (s < 1e-9) return [0, 0, 0]; const a = 2 * Math.atan2(s, q.w); return [q.x / s * a, q.y / s * a, q.z / s * a]; }
function qDeVec(x, y, z) { const a = Math.hypot(x, y, z); if (a < 1e-9) return new QT(); const s = Math.sin(a / 2) / a; return new QT(x * s, y * s, z * s, Math.cos(a / 2)); }
function curva(T, Y, tv, i) { // curva que passa pelas marcas, sem passar do ponto; plana na primeira e na última (entra e sai suave)
 const n = T.length, h = T[i + 1] - T[i], u = (tv - T[i]) / h, dim = Y[0].length, out = new Array(dim);
 const tan = (k, c) => {
  if (k === 0 || k === n - 1) return 0;
  const h0 = T[k] - T[k - 1], h1 = T[k + 1] - T[k], d0 = (Y[k][c] - Y[k - 1][c]) / h0, d1 = (Y[k + 1][c] - Y[k][c]) / h1;
  if (d0 * d1 <= 0) return 0;
  return 3 * (h0 + h1) / ((2 * h1 + h0) / d0 + (h1 + 2 * h0) / d1);
 };
 const u2 = u * u, u3 = u2 * u, a0 = 2 * u3 - 3 * u2 + 1, b0 = u3 - 2 * u2 + u, a1 = -2 * u3 + 3 * u2, b1 = u3 - u2;
 for (let c = 0; c < dim; c++) out[c] = a0 * Y[i][c] + b0 * h * tan(i, c) + a1 * Y[i + 1][c] + b1 * h * tan(i + 1, c);
 return out;
}
function valorMarcas(L, tv) { // L: marcas de uma parte, em ordem de tempo
 const n = L.length, ehPos = L.some(m => m.pos);
 const uma = m => ({ q: new QT().fromArray(m.q), pos: ehPos ? new V3().fromArray(m.pos || [0, 0, 0]) : null });
 if (n === 1 || tv <= L[0].t) return uma(L[0]);
 if (tv >= L[n - 1].t) return uma(L[n - 1]);
 let i = 0; while (i < n - 2 && tv > L[i + 1].t) i++;
 if (L[i].segura) return uma(L[i]);
 let prev = null;
 const Y = L.map(m => {
  const q = new QT().fromArray(m.q);
  if (prev ? q.dot(prev) < 0 : q.w < 0) q.set(-q.x, -q.y, -q.z, -q.w);
  prev = q; const v = rotvec(q);
  return ehPos ? v.concat(m.pos || [0, 0, 0]) : v;
 });
 const y = curva(L.map(m => m.t), Y, tv, i);
 return { q: qDeVec(y[0], y[1], y[2]), pos: ehPos ? new V3(y[3], y[4], y[5]) : null };
}
function marcasDe(st, parte, osso) { return (grupos(st).get(parte + '|' + (osso || ''))) || []; }
function valorAgora() {
 if (!atual || !parteSel) return null;
 const L = marcasDe(ec(), parteSel, ossoEdit()); if (!L.length) return null;
 return valorMarcas(L, Math.min(tVisto(), dur()));
}
// correções antigas (versão 3, com "Vale para") viram marcas: o movimento fica igual ao que se via, sem a pilha
const precisaConverter = st => (st.ajustes || []).some(a => a.fixa == null);
function igualM(a, b) {
 const qa = new QT().fromArray(a.q), qb = new QT().fromArray(b.q);
 const ang = 2 * Math.acos(Math.min(1, Math.abs(qa.dot(qb))));
 const pa = a.pos || [0, 0, 0], pb = b.pos || [0, 0, 0];
 return ang < 0.05 * GRAU && Math.hypot(pa[0] - pb[0], pa[1] - pb[1], pa[2] - pb[2]) < 1e-4;
}
function converte(st, d) {
 const velhos = st.ajustes.filter(a => a.fixa == null), G = new Map();
 for (const a of velhos) { const k = chaveM(a); (G.get(k) || G.set(k, []).get(k)).push(a); }
 st.marcas ||= []; let n = 0;
 for (const [, L] of G) {
  const T = new Set([0, d]);
  for (const a of L) if (!a.toda) { const s = a.suave ?? 0.3; for (const x of [a.ini - s, a.ini, a.fim, a.fim + s]) T.add(Math.min(d, Math.max(0, x))); }
  const ts = [...T].sort((x, y) => x - y).filter((x, i, A) => !i || x - A[i - 1] > 1e-3);
  const ehPos = L.some(a => a.pos);
  const lst = ts.map(tt => {
   const q = new QT(), p = new V3();
   for (const a of L) { const w = peso(a, tt, d); if (a.pos) p.addScaledVector(new V3().fromArray(a.pos), w); else q.premultiply(new QT().slerp(new QT().fromArray(a.q), w)); }
   const m = { id: novoId(), parte: L[0].parte, osso: L[0].osso || null, t: +tt.toFixed(4), q: q.normalize().toArray() };
   if (ehPos) m.pos = p.toArray();
   return m;
  });
  let fica = lst.filter((m, i) => i === 0 || i === lst.length - 1 || !(igualM(m, lst[i - 1]) && igualM(m, lst[i + 1])));
  if (fica.every(m => igualM(m, fica[0]))) fica = [fica[0]];
  if (fica.length === 1 && igualM(fica[0], { q: [0, 0, 0, 1] })) continue; // não mexia em nada
  st.marcas.push(...fica); n += fica.length;
 }
 st.ajustes = st.ajustes.filter(a => a.fixa != null);
 return n;
}
function converteAbertas() {
 let n = 0;
 for (const [id, s] of Object.entries(estado.clips)) if (precisaConverter(s) && clipes[id]) n += converte(s, clipes[id].duration);
 if (n) aviso('◆ Suas correções antigas viraram ' + n + ' marcas. O movimento continua igual. Confira e salve (💾).', 5000);
 return n;
}
function tiraMarca(m) {
 if (!m) return;
 muda(() => { const st = ec(); st.marcas = st.marcas.filter(z => z.id !== m.id); }, '◆ Marca tirada (' + PARTES[m.parte].nome + ', ' + fmt(m.t) + ' s)');
}
function tiraGrupo(parte, osso) {
 muda(() => { const st = ec(); st.marcas = (st.marcas || []).filter(z => !(z.parte === parte && (z.osso || null) === (osso || null))); }, '🗑 Marcas tiradas: ' + PARTES[parte].nome);
}
function irMarca(dir, soParte) {
 if (!acao) return;
 const tv = Math.min(tVisto(), dur()), L = (ec().marcas || []).filter(m => !soParte || (m.parte === parteSel && (m.osso || null) === ossoEdit()));
 const ts = [...new Set(L.map(m => m.t))].sort((a, b) => a - b);
 const alvo = dir > 0 ? ts.find(x => x > tv + TOL) : ts.reverse().find(x => x < tv - TOL);
 if (alvo == null) { aviso(dir > 0 ? 'Não há marca depois daqui' : 'Não há marca antes daqui', 1400); return; }
 tocando = false; botaoTocar(); t = alvo;
 const m = L.find(z => z.t === alvo && (!parteSel || z.parte === parteSel)) || L.find(z => z.t === alvo);
 if (m && m.parte !== parteSel) escolheParte(m.parte);
 ajSel = m ? m.id : null; aplica(); desenhaPoses(); desenhaTrilha();
}
const nomeCurto = m => { const P = PARTES[m.parte]; return (P.lado ? P.curto + (P.lado === 'E' ? ' esq.' : ' dir.') : P.curto) + (m.osso ? ' · ' + nomeOsso(m.osso).split(' (')[0] : ''); };
