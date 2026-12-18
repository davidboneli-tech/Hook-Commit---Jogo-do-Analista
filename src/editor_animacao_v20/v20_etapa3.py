# Etapa 3 do plano 23 (18/12/2026): fantasma do original, copiar e colar (com espelho) e aviso de atravessar.
# É chamado pelo v20_patch.py (usa as funções troca e bloco de lá).

def aplica_etapa3(troca):
    troca("import { TransformControls } from 'three/addons/controls/TransformControls.js';",
          "import { TransformControls } from 'three/addons/controls/TransformControls.js';\nimport * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';")
    troca("let parteSel = null, ajSel = null, ladoSel = 'E', passo = 5, verOrig = false;",
          "let parteSel = null, ajSel = null, ladoSel = 'E', passo = 5, verOrig = false;\nlet fantasma = null, fOssos = [], verFant = false, area = null, capsulas = null;")
    # 👻 fantasma: uma cópia do personagem, azul e transparente, sempre na pose original do Mixamo
    troca(" esqueleto = new THREE.SkeletonHelper(r); esqueleto.visible = false; cena.add(esqueleto);",
          """ esqueleto = new THREE.SkeletonHelper(r); esqueleto.visible = false; cena.add(esqueleto);
 fantasma = SkeletonUtils.clone(r); fantasma.visible = false;
 { const fp = {}; fantasma.traverse(o => { if (o.isBone) fp[o.name] = o; if (o.isMesh) { o.material = new THREE.MeshBasicMaterial({ color: 0x2f7be0, transparent: true, opacity: 0.32, depthWrite: false, polygonOffset: true, polygonOffsetFactor: 2, polygonOffsetUnits: 8 }); o.frustumCulled = false; o.renderOrder = 3; } });
  fOssos = malha.skeleton.bones.map(b => [b, fp[b.name]]).filter(x => x[1]); }
 cena.add(fantasma);""")
    troca(" if (modoSeq) poseSeq(tv); else poseCorrigida(atual.id, tv);",
          """ if (modoSeq) { poseSeq(tv); if (fantasma) fantasma.visible = false; }
 else {
  if (fantasma) { // o fantasma mostra o original do Mixamo; só aparece onde a correção mudou alguma coisa
   const s = estado.clips[atual.id], mostra = verFant && !verOrig && !!s && (!!(s.marcas || []).length || !!(s.ajustes || []).length || !!(s.maos && (s.maos.E || s.maos.D)));
   fantasma.visible = mostra;
   if (mostra) { posePura(tv); fantasma.position.copy(raiz.position); fantasma.quaternion.copy(raiz.quaternion); fantasma.scale.copy(raiz.scale); for (const [b, f] of fOssos) { f.position.copy(b.position); f.quaternion.copy(b.quaternion); f.scale.copy(b.scale); } }
  }
  poseCorrigida(atual.id, tv);
 }""")
    troca(" if (!ea.hidden) ea.textContent = '⚠ Aqui o braço ' + (falta.Left >= falta.Right ? 'esquerdo' : 'direito') + ' não alcança o lugar da mão (falta ' + fmt(fl * 100, 1) + ' cm)';",
          " if (!ea.hidden) ea.textContent = '⚠ Aqui o braço ' + (falta.Left >= falta.Right ? 'esquerdo' : 'direito') + ' não alcança o lugar da mão (falta ' + fmt(fl * 100, 1) + ' cm)';\n atravessa();")
    troca('<span class="etq ouro" id="etq-alcance" hidden></span>',
          '<span class="etq ouro" id="etq-alcance" hidden></span><span class="etq atrav so-poses" id="etq-atrav" hidden title="Conta feita pelas juntas: confira olhando de frente e de lado"></span>')
    troca('<button class="bt cinza peq so-poses" id="bt-orig" title="Enquanto você segura, mostra a animação sem as correções">👁 Segure para ver o original</button>',
          '<button class="bt cinza peq so-poses" id="bt-orig" title="Enquanto você segura, mostra a animação sem as correções">👁 Segure para ver o original</button>\n <label class="chk so-poses fant"><input type="checkbox" id="ck-fant"><span title="Mostra o original do Mixamo em azul transparente junto com a sua correção, para comparar sem soltar">👻 Mostrar o original junto (azul)</span></label>')
    troca("$('#bt-mk-ant').onclick = () => irMarca(-1, false);",
          "$('#ck-fant').onchange = e => { verFant = e.target.checked; aplica(); aviso(verFant ? '👻 O azul transparente é o original do Mixamo' : '', 1800); };\n$('#bt-mk-ant').onclick = () => irMarca(-1, false);")
    troca(".lt-mk:hover{background:#ddd3bf}",
          ".lt-mk:hover{background:#ddd3bf}\n.etq.atrav{background:#c4452c;color:#fff}\nlabel.fant{margin:2px 4px 4px;font-size:13px}\n.area{font-size:12px;color:var(--mut);font-weight:700;margin-top:-2px}")

    # 📋 copiar e colar (com 🪞 espelho) no cartão da parte
    troca(""" // quanto por clique
 const ehPos = P.tipo === 'posicao';""", """ // 📋 copiar e colar: leva a correção deste momento para outro momento, outra animação ou o outro lado (🪞)
 { const lin = document.createElement('div'); lin.className = 'linha-bt';
  const bc = document.createElement('button'); bc.className = 'bt cinza mini'; bc.textContent = '📋 Copiar';
  bc.title = 'Guarda a correção desta parte, neste momento, para colar em outro lugar'; bc.disabled = !Lp.length; bc.onclick = copiaPose; lin.append(bc);
  const ok = area && PARTES[area.parte].tipo === P.tipo;
  const b1 = document.createElement('button'); b1.className = 'bt verde mini'; b1.textContent = '📥 Colar'; b1.disabled = !ok; b1.onclick = () => colaPose(false);
  const b2 = document.createElement('button'); b2.className = 'bt verde mini'; b2.textContent = '🪞 Espelho'; b2.disabled = !ok; b2.onclick = () => colaPose(true);
  b1.title = 'Cola aqui, igual'; b2.title = 'Cola aqui como num espelho (para passar do lado esquerdo para o direito, e vice-versa)';
  lin.append(b1, b2); CC.append(lin);
  if (area) { const s = document.createElement('div'); s.className = 'area'; s.textContent = '📋 Guardado: ' + PARTES[area.parte].nome + ' · ' + area.de + (ok ? '' : ' (só cola numa parte do mesmo tipo)'); CC.append(s); } }
 // quanto por clique
 const ehPos = P.tipo === 'posicao';""")
    troca("function moveMarca(m, v) {", r"""function copiaPose() {
 const v = valorAgora(); if (!v) { aviso('Esta parte não tem marca para copiar', 1600); return; }
 area = { parte: parteSel, q: v.q.toArray(), pos: v.pos ? v.pos.toArray() : null, de: atual.nome + ' aos ' + fmt(Math.min(tVisto(), dur())) + ' s' };
 const P = PARTES[parteSel], outro = P.lado ? PARTES[P.membro + (P.lado === 'E' ? 'D' : 'E')].nome : null;
 aviso('📋 Copiado. Vá até onde quer colar e toque em 📥 Colar' + (outro ? ', ou escolha ' + outro + ' e toque em 🪞 Espelho' : ''), 4000);
 desenhaPoses();
}
function colaPose(esp) {
 if (!area || !parteSel || PARTES[area.parte].tipo !== PARTES[parteSel].tipo) return;
 let q = area.q.slice(), pos = area.pos && area.pos.slice();
 if (esp) { q = [q[0], -q[1], -q[2], q[3]]; if (pos) pos[0] = -pos[0]; } // espelho: troca esquerda e direita do personagem
 muda(() => { const m = ajusteParaEditar(); m.q = q; if (PARTES[parteSel].tipo === 'posicao') m.pos = pos || [0, 0, 0]; },
  (esp ? '🪞 Colado espelhado em ' : '📥 Colado em ') + PARTES[parteSel].nome + ' aos ' + fmt(Math.min(tVisto(), dur())) + ' s');
}
// ⚠ atravessar: mãos, dedos e antebraços contra o tronco e as coxas. O corpo vira "tubos" medidos na própria malha do personagem.
function sobreSeg(p, A, B) { const ax = B.clone().sub(A), s = THREE.MathUtils.clamp(p.clone().sub(A).dot(ax) / Math.max(ax.lengthSq(), 1e-9), 0, 1); return { off: p.clone().sub(A.clone().addScaledVector(ax, s)), n: ax.normalize() }; }
function eixosTubo(n) { const lat = wp(ossoPor.LeftUpLeg).sub(wp(ossoPor.RightUpLeg)).projectOnPlane(n).normalize(); return [lat, new V3().crossVectors(n, lat)]; }
function medeCapsulas() {
 raiz.updateMatrixWorld(true);
 const g = malha.geometry, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, n = g.attributes.position.count, idx = {};
 malha.skeleton.bones.forEach((b, i) => { idx[b.name.replace('mixamorig', '')] = i; });
 const defs = [['tronco', 'Hips', 'Spine2', ['Hips', 'Spine', 'Spine1', 'Spine2'], true], ['coxa esquerda', 'LeftUpLeg', 'LeftLeg', ['LeftUpLeg'], false], ['coxa direita', 'RightUpLeg', 'RightLeg', ['RightUpLeg'], false]];
 const v = new V3(), pc = (a, f) => { a.sort((x, y) => x - y); return a.length ? a[Math.min(a.length - 1, Math.floor(a.length * f))] : 0.08; };
 return defs.filter(d => ossoPor[d[1]] && ossoPor[d[2]]).map(([nome, a, b, set, oval]) => {
  const ids = new Set(set.map(s => idx[s])), A = wp(ossoPor[a]), B = wp(ossoPor[b]), xs = [], zs = [], rs = [];
  const [lat, dep] = eixosTubo(B.clone().sub(A).normalize());
  for (let i = 0; i < n; i += 2) {
   let mx = 0, mb = -1; for (let k = 0; k < 4; k++) { const w = sw.getComponent(i, k); if (w > mx) { mx = w; mb = si.getComponent(i, k); } }
   if (!ids.has(mb)) continue;
   malha.getVertexPosition(i, v); v.applyMatrix4(malha.matrixWorld);
   const { off } = sobreSeg(v, A, B); xs.push(Math.abs(off.dot(lat))); zs.push(Math.abs(off.dot(dep))); rs.push(off.length());
  }
  return oval ? { nome, a, b, rx: pc(xs, 0.85), rz: pc(zs, 0.85) } : { nome, a, b, r: pc(rs, 0.6) };
 });
}
function dentroDe(p, c) { // quanto (m) o ponto entrou no tubo
 const { off, n } = sobreSeg(p, wp(ossoPor[c.a]), wp(ossoPor[c.b]));
 if (c.rx) { const [lat, dep] = eixosTubo(n), e = Math.hypot(off.dot(lat) / c.rx, off.dot(dep) / c.rz); return e < 1 ? (1 - e) * Math.min(c.rx, c.rz) : 0; }
 const d = off.length(); return d < c.r ? c.r - d : 0;
}
function atravessa() {
 const e = $('#etq-atrav'); if (!e) return;
 if (modoSeq || verOrig || !malha || !document.body.classList.contains('m-poses')) { e.hidden = true; return; }
 capsulas ||= medeCapsulas(); raiz.updateMatrixWorld(true);
 let pior = null;
 for (const [L, f, m] of [['Left', 'esquerda', 'esquerdo'], ['Right', 'direita', 'direito']]) {
  const pts = [['a mão ' + f, wp(ossoPor[L + 'Hand'])], ['o antebraço ' + m, wp(ossoPor[L + 'ForeArm']).lerp(wp(ossoPor[L + 'Hand']), 0.5)]];
  if (ossoPor[L + 'HandIndex2']) pts.push(['os dedos da mão ' + f, wp(ossoPor[L + 'HandIndex2'])]);
  for (const [qn, p] of pts) for (const c of capsulas) { const d = dentroDe(p, c); if (d > 0.03 && (!pior || d > pior.d)) pior = { d, qn, c: c.nome }; }
 }
 e.hidden = !pior;
 if (pior) e.textContent = '⚠ Aqui ' + pior.qn + (pior.qn.startsWith('os ') ? ' entram n' : ' entra n') + (pior.c === 'tronco' ? 'o tronco' : 'a ' + pior.c) + ' (uns ' + fmt(pior.d * 100, 0) + ' cm)';
}
function moveMarca(m, v) {""")
