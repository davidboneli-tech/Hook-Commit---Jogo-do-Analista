// ======== versão 22 (26/12/2026): modo diretor ========
// O David aponta e aprova; o editor confere e arruma. Tudo vira ◆ marca, como no ajuste fino.
const DIR = { achados: [], rodando: false, chave: '', comp: null, parte: null, mira: null, escopo: 'hora', fila: null, sample: null, trab: false, ver: 0 };
const dirOn = () => document.body.classList.contains('diretor');
// em que móvel e com que objeto cada animação acontece (o chão vem daqui: não muda mais ao esconder o móvel)
const CENAS = {
 typing: { obj: 'mesa' }, sitting_idle: { obj: 'mesa' }, sitting: { obj: 'mesa' }, sitting_female: { obj: 'mesa' }, sitting_talking: { obj: 'mesa' }, stand_to_sit: { obj: 'cadeira' }, sit_to_stand: { obj: 'cadeira' }, stand_up: { obj: 'cadeira' }, writing: { obj: 'mesa' },
 drinking: { mao: 'copo', alvo: 'boca' }, talking_on_a_cell_phone: { mao: 'celular', alvo: 'orelha' }, talking_on_phone: { mao: 'celular', alvo: 'orelha' }, talking_on_a_cell_phone_1: { mao: 'celular', alvo: 'orelha' }, talking_phone_pacing: { mao: 'celular', alvo: 'orelha' }, pacing_and_talking_on_a_phone: { mao: 'celular', alvo: 'orelha' }, texting: { mao: 'celular' }, texting_and_walking: { mao: 'celular' },
 using_a_filing_cabinet: { obj: 'arquivo' }, searching_files_high: { obj: 'arquivo' }, looking_through_files_low: { obj: 'arquivo' }, sending_fax: { obj: 'xerox' }, using_a_fax_machine: { obj: 'xerox' }, maquina: { obj: 'lanches' }, pegar: { obj: 'lanches', mao: 'lata' },
};
// há "sitting" que é a pessoa sentando de verdade (o quadril desce): esses usam a cadeira, sem mesa
const senteVe = {}; const ehSentar = a => { const c = typeof clipes === 'object' && clipes[a.id]; if (!c) return false; const k = PERS.id + a.id; if (k in senteVe) return senteVe[k]; const h = c.tracks.find(t => /Hips\.position$/.test(t.name)); if (!h) return false; let lo = 1e9, hi = -1e9; for (let i = 1; i < h.values.length; i += 3) { lo = Math.min(lo, h.values[i]); hi = Math.max(hi, h.values[i]); } return senteVe[k] = lo < hi * 0.85; };
const cenaDe = () => { if (!atual) return {}; const c = CENAS[atual.clip || atual.id]; return c && c.obj === 'mesa' && /^sitting/.test(atual.clip || atual.id) && ehSentar(atual) ? CENAS.stand_to_sit : c || {}; };
const O_MAO = { copo: 'o copo', celular: 'o celular', lata: 'a lata' };
const NO_MOVEL = { mesa: 'na mesa ou na cadeira', cadeira: 'na cadeira', arquivo: 'no arquivo', xerox: 'na xerox', lanches: 'na máquina' };
const SENTA = o => o === 'mesa' || o === 'cadeira';
const pisoCena = () => { const o = objLista && objLista.find(x => x.id === cenaDe().obj); return o ? o.chao + (o.ajusteTeclar ? -AJUSTE_JOGO.y : 0) : 0; };
const copia = x => JSON.parse(JSON.stringify(x));
const LADO = { E: 'Left', D: 'Right' };
const MEMBRO = { ombro: 'braco', braco: 'braco', antebraco: 'braco', mao: 'braco', dedos: 'braco', coxa: 'perna', perna: 'perna', pe: 'perna' };
const grupoDe = p => { const P = PARTES[p]; return P.membro ? MEMBRO[P.membro] + P.lado : 'tronco'; };
const NOME_G = { bracoE: 'O braço esquerdo', bracoD: 'O braço direito', pernaE: 'A perna esquerda', pernaD: 'A perna direita', tronco: 'O corpo' };
const cadeia = g => g.startsWith('braco') ? ['Arm', 'ForeArm', 'Hand'].map(o => LADO[g.slice(-1)] + o) : ['UpLeg', 'Leg', 'Foot'].map(o => LADO[g.slice(-1)] + o);
const partesG = g => g.startsWith('braco') ? ['braco', 'antebraco', 'mao'].map(p => p + g.slice(-1)) : ['coxa', 'perna', 'pe'].map(p => p + g.slice(-1));
const _z = new QT();
const pausa = () => new Promise(r => setTimeout(r, 0));

// ---------- marcas: somar uma correção na animação toda ou só num trecho ----------
function dirSoma(st, parte, dq, dp, jan) {
 st.marcas ||= []; const d = clipes[atual.id].duration, ehPos = parte === 'corpo';
 const meus = () => st.marcas.filter(m => m.parte === parte && !m.osso).sort((a, b) => a.t - b.t);
 const valor = (L, tv) => { if (!L.length) return { q: [0, 0, 0, 1], pos: [0, 0, 0] }; const v = valorMarcas(L, tv); return { q: v.q.toArray(), pos: v.pos ? v.pos.toArray() : [0, 0, 0] }; };
 const por = (tv, v) => { const m = { id: novoId(), parte, osso: null, t: +tv.toFixed(4), q: v.q }; if (ehPos) m.pos = v.pos; st.marcas.push(m); };
 const L0 = meus().map(copia);
 if (!jan) { if (!L0.length) por(0, valor([], 0)); }
 else for (const tv of [jan.ini - jan.s, jan.ini, jan.fim, jan.fim + jan.s]) if (tv >= 0 && tv <= d && !meus().some(m => Math.abs(m.t - tv) < TOL)) por(tv, valor(L0, tv));
 if (jan && !meus().some(m => m.t >= jan.ini - TOL && m.t <= jan.fim + TOL)) por(Math.max(0, Math.min(d, (jan.ini + jan.fim) / 2)), valor(L0, (jan.ini + jan.fim) / 2));
 for (const m of meus()) if (!jan || (m.t >= jan.ini - TOL && m.t <= jan.fim + TOL)) {
  if (dq) m.q = dq.clone().multiply(new QT().fromArray(m.q)).normalize().toArray();
  if (dp && ehPos) m.pos = m.pos.map((x, i) => x + dp[i]);
 }
}
const janela = tv => ({ ini: tv - 0.2, fim: tv + 0.2, s: 0.45 });

// ---------- levar a mão (ou o pé) até um ponto: o membro acompanha ----------
function dobra([nA, nB, nC], T, QC) {
 const bA = ossoPor[nA], bB = ossoPor[nB], bC = ossoPor[nC]; raiz.updateMatrixWorld(true);
 const A = wp(bA), B = wp(bB), C = wp(bC), a = A.distanceTo(B), b = B.distanceTo(C), alc = A.distanceTo(T);
 const c = THREE.MathUtils.clamp(alc, Math.abs(a - b) + 1e-4, (a + b) * 0.998), u = A.clone().sub(B), v = C.clone().sub(B);
 let n = new V3().crossVectors(u, v); if (n.lengthSq() < 1e-8) n.set(1, 0, 0).cross(u); n.normalize();
 giraNoMundo(bB, new QT().setFromAxisAngle(n, Math.acos(THREE.MathUtils.clamp((a * a + b * b - c * c) / (2 * a * b), -1, 1)) - u.angleTo(v)));
 giraNoMundo(bA, new QT().setFromUnitVectors(wp(bC).sub(A).normalize(), T.clone().sub(A).normalize()));
 bC.parent.getWorldQuaternion(_z); bC.quaternion.copy(_z.clone().invert().multiply(QC)); bC.updateWorldMatrix(false, true);
 return Math.max(0, alc - (a + b) * 0.998);
}
const qm = n => ossoPor[n].getWorldQuaternion(new QT());
function dirLeva(st, g, alvo, tv, jan, qPonta) { // alvo: ponto do pulso (ou do tornozelo) no mundo
 const guarda = estado.clips[atual.id]; estado.clips[atual.id] = st; poseCorrigida(atual.id, tv, true); raiz.updateMatrixWorld(true);
 const N = cadeia(g), P = partesG(g), W0 = N.map(qm), falta0 = dobra(N, alvo, qPonta || W0[2]), W1 = N.map(qm);
 estado.clips[atual.id] = guarda;
 const G = grupos(st); let R = new QT();
 N.forEach((_, i) => {
  const L = G.get(P[i] + '|'), q0 = L ? valorMarcas(L, tv).q.clone() : new QT();
  const novo = W1[i].clone().multiply(R.clone().multiply(q0.clone().invert()).multiply(W0[i]).invert());
  R = W1[i].clone().multiply(W0[i].clone().invert());
  const d = novo.multiply(q0.invert()).normalize(); if (d.w < 0) d.set(-d.x, -d.y, -d.z, -d.w);
  if (d.angleTo(new QT()) > 0.002) dirSoma(st, P[i], d, null, jan);
 });
 return falta0;
}

// ---------- medidas do corpo ----------
let dirCorpo = null;
function corpo() {
 if (dirCorpo) return dirCorpo;
 const g = malha.geometry, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, B = malha.skeleton.bones, V = {}, n = g.attributes.position.count;
 for (let i = 0; i < n; i++) { let mx = -1, mb = 0; for (let k = 0; k < 4; k++) { const w = sw.getComponent(i, k); if (w > mx) { mx = w; mb = si.getComponent(i, k); } } const nm = B[mb].name.replace(/^mixamorig:?/, ''); (V[nm] ||= []).push(i); }
 const junta = re => Object.keys(V).filter(k => re.test(k)).flatMap(k => V[k]);
 const ralo = (L, m) => { const p = Math.max(1, Math.ceil(L.length / m)); return L.filter((_, i) => i % p === 0); };
 // boca e orelhas, medidas no eixo da própria cabeça (y para cima, z para a frente), em metros: não depende da pose
 raiz.updateMatrixWorld(true);
 const h = ossoPor.Head, ek = 0.01 * ESCALA_JOGO, pts = junta(/^Head/).map(i => h.worldToLocal(malha.getVertexPosition(i, new V3()).applyMatrix4(malha.matrixWorld)).multiplyScalar(ek));
 const y1 = pts.reduce((m, p) => Math.max(m, p.y), 0), frente = (a, b) => pts.filter(p => p.y > a && p.y < b && Math.abs(p.x) < 0.022).reduce((m, p) => !m || p.z > m.z ? p : m, null);
 // o nariz é o ponto mais à frente no meio do rosto; a boca fica logo abaixo. Cabelo comprido e franja não entram na conta
 const nariz = frente(y1 * 0.15, y1 * 0.5) || new V3(0, y1 * 0.33, 0.1), yb = nariz.y - y1 * 0.13, boca = (frente(yb - 0.008, yb + 0.008) || nariz).clone().setX(0);
 const lado = s => { const L = pts.filter(p => p.x * s > 0 && Math.abs(p.y - nariz.y - y1 * 0.05) < y1 * 0.09).map(p => Math.abs(p.x)); return Math.min(Math.max(0.05, ...L), y1 * 0.37); };
 const oy = nariz.y + y1 * 0.05, oE = new V3(lado(1), oy, 0), oD = new V3(-lado(-1), oy, 0);
 const loc = p => p.clone().divideScalar(ek);
 const centro = new V3((oE.x + oD.x) / 2, (oE.y + oD.y) / 2, (oE.z + oD.z) / 2);
 dirCorpo = {
  peE: ralo(junta(/^Left(Foot|Toe)/), 220), peD: ralo(junta(/^Right(Foot|Toe)/), 220), maoE: ralo(junta(/^LeftHand/), 60), maoD: ralo(junta(/^RightHand/), 60),
  boca: loc(boca), orelhaE: loc(oE), orelhaD: loc(oD), cabeca: loc(centro), raioCab: Math.abs(oE.x - oD.x) / 2,
  braco: { E: ralo(junta(/^Left(Fore|Hand)/), 160), D: ralo(junta(/^Right(Fore|Hand)/), 160) }, perna: { E: ralo(junta(/^Left(UpLeg|Leg|Foot|Toe)/), 520), D: ralo(junta(/^Right(UpLeg|Leg|Foot|Toe)/), 520) },
  palmaE: ralo(junta(/^LeftHand$/), 60), palmaD: ralo(junta(/^RightHand$/), 60),
  tronco: ralo(junta(/^(Hips|Spine|Neck)/), 260), coxa: { E: ralo(junta(/^Left(UpLeg|Leg)$/), 900), D: ralo(junta(/^Right(UpLeg|Leg)$/), 900) },
 };
 capsulas ||= medeCapsulas();
 return dirCorpo;
}
const _v = new V3();
const pv = i => malha.getVertexPosition(i, _v).applyMatrix4(malha.matrixWorld);
const naCab = k => ossoPor.Head.localToWorld(corpo()[k].clone());
const maisBaixo = L => { let m = 1e9; for (const i of L) m = Math.min(m, pv(i).y); return m; };
function pose(st, tv) { const g = estado.clips[atual.id]; estado.clips[atual.id] = st; poseCorrigida(atual.id, tv, true); estado.clips[atual.id] = g; raiz.updateMatrixWorld(true); }
function tempos(max = 60) { const d = clipes[atual.id].duration, p = Math.max(0.1, d / max), L = []; for (let x = 0; x <= d + 1e-6; x += p) L.push(Math.min(x, d)); return L; }
const mediana = a => { const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; };
const trecho = (ini, fim) => ini < 0.15 && fim > dur() - 0.15 ? 'o tempo todo' : fim - ini < 0.35 ? 'aos ' + fmt((ini + fim) / 2, 1) + ' s' : 'de ' + fmt(ini, 1) + ' a ' + fmt(fim, 1) + ' s';
let dirM = null, dirMk = '';
function movel() { if (!cenaDe().obj || !objMalha[cenaDe().obj]) return null; const o = objLista.find(x => x.id === cenaDe().obj); if (dirMk !== o.id) { const a = objAtual, pai = objG.children.slice(); objG.clear(); objG.add(objMalha[o.id]); objAtual = o.id; dirM = atrMontaObj(); objAtual = a; objG.clear(); pai.forEach(x => objG.add(x)); dirMk = o.id; } return dirM; }
function noCorpo(lado) { // quanto o braço entra no próprio corpo
 let pior = 0; const L = LADO[lado], pts = [wp(ossoPor[L + 'Hand']), wp(ossoPor[L + 'ForeArm']).lerp(wp(ossoPor[L + 'Hand']), 0.5)]; if (ossoPor[L + 'HandIndex2']) pts.push(wp(ossoPor[L + 'HandIndex2']));
 for (const p of pts) for (const c of capsulas) { if (c.rx) { const s2 = sobreSeg(p, wp(ossoPor[c.a]), wp(ossoPor[c.b])); if (Math.abs(s2.off.dot(s2.n)) > 0.1) continue; } pior = Math.max(pior, dentroDe(p, c)); } // acima do peito não é dentro do tronco
 const cc = naCab('cabeca'), r = corpo().raioCab; for (const p of pts) pior = Math.max(pior, r - p.distanceTo(cc));
 return pior;
}

// ---------- objeto na mão ----------
const dimMao = id => (MAO.lista.find(o => o.id === id).tamanho_cm || [7, 10, 7]).map(x => x / 100);
function palma(l) { // meio da palma e o lado de dentro da mão, no mundo
 const L = LADO[l], h = wp(ossoPor[L + 'Hand']), i1 = wp(ossoPor[L + 'HandIndex1']), i3 = wp(ossoPor[L + 'HandIndex3'] || ossoPor[L + 'HandIndex2']), ao = i1.clone().sub(h).normalize();
 let n = i3.clone().sub(i1); n.addScaledVector(ao, -n.dot(ao));
 const pol = ossoPor[L + 'HandThumb2'] || ossoPor[L + 'HandThumb1']; if (n.length() < 0.008 && pol) { n = wp(pol).sub(h); n.addScaledVector(ao, -n.dot(ao)); }
 n.normalize(); const e = new V3().crossVectors(ao, n).normalize(); if (l === 'E') e.negate(); // e: do dedo mínimo para o polegar, é para onde aponta a boca do copo
 return { p: h.clone().lerp(i1, 0.85), n, ao, e };
}
function maoDoAlvo(st, alvo) { // qual mão chega mais perto da boca ou da orelha, e quando
 let m = null; for (const tv of tempos(80)) { pose(st, tv); for (const l of ['E', 'D']) { const d = wp(ossoPor[LADO[l] + 'HandIndex1']).distanceTo(naCab(alvo === 'boca' ? 'boca' : 'orelha' + l)); if (!m || d < m.d) m = { l, d, t: tv }; } }
 return m;
}
function maoNoMovel(st) { let m = null; const M = movel(); for (const tv of tempos(60)) { pose(st, tv); for (const l of ['E', 'D']) { const h = wp(ossoPor[LADO[l] + 'HandIndex2']), d = distMovel(M, h) - h.z * 0.2; if (!m || d < m.d) m = { l, d, t: tv }; } } return m; }
function perto(st, alvo, l, folga = 0.07) { // trecho em volta do momento em que a mão está mais perto
 const T = tempos(80), D = T.map(tv => { pose(st, tv); return wp(ossoPor[LADO[l] + 'HandIndex1']).distanceTo(naCab(alvo === 'boca' ? 'boca' : 'orelha' + l)); });
 const k = D.indexOf(Math.min(...D)); let a = k, b = k; while (a > 0 && D[a - 1] < D[k] + folga) a--; while (b < D.length - 1 && D[b + 1] < D[k] + folga) b++;
 return { t: T[k], ini: T[a], fim: T[b], d: D[k], longe: T.filter((_, i) => D[i] > D[k] + 0.15) };
}
function poeNaMao(st, id, l, alvo) { // encaixa o objeto na palma: copo em pé, celular virado para o rosto
 const dim = dimMao(id), P = perto(st, alvo === 'orelha' ? 'orelha' : 'boca', l), quando = alvo === 'orelha' ? [(P.ini + P.fim) / 2] : P.longe.length ? P.longe : tempos(20);
 const qs = [], ps = [];
 for (const tv of quando.filter((_, i, A) => i % Math.ceil(A.length / 12) === 0)) {
  pose(st, tv); const h = ossoPor[LADO[l] + 'Hand'], qh = qm(LADO[l] + 'Hand'), pa = palma(l); let q, c;
  if (id === 'celular') {
   const o = naCab(alvo === 'orelha' ? 'orelha' + l : 'boca'), y = alvo === 'orelha' ? o.clone().sub(naCab('boca')).normalize() : pa.ao.clone(), z0 = alvo === 'orelha' ? naCab('cabeca').sub(o) : pa.n.clone();
   const z = z0.addScaledVector(y, -z0.dot(y)).normalize(), x = new V3().crossVectors(y, z); q = new QT().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); c = pa.p.clone().addScaledVector(pa.n, 0.02);
  } else {
   const x = new V3().crossVectors(pa.e, pa.n); q = new QT().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, pa.e, pa.n)); c = pa.p.clone().addScaledVector(pa.n, dim[0] / 2 + 0.005);
  }
  qs.push(qh.clone().invert().multiply(q)); ps.push(c.sub(wp(h)).applyQuaternion(qh.clone().invert()));
 }
 const m = qs[0].clone(); qs.forEach(q => { if (q.dot(m) < 0) q.set(-q.x, -q.y, -q.z, -q.w); m.x += q.x; m.y += q.y; m.z += q.z; m.w += q.w; }); m.normalize();
 const e = new THREE.Euler().setFromQuaternion(m, 'XYZ'), p = ps.reduce((a, b) => a.add(b), new V3()).multiplyScalar(100 / ps.length);
 st.obj = { ...(st.obj || {}), id, lado: l, pos: p.toArray().map(x => +x.toFixed(2)), giro: [e.x, e.y, e.z].map(x => +(x / GRAU).toFixed(1)), escala: st.obj?.escala || 1 };
}
const _op = new V3(), _oq = new QT();
const topoObj = (o, id) => { maoTransform(o, _op, _oq); const u = new V3(0, 1, 0).applyQuaternion(_oq); return { c: _op.clone(), u, topo: _op.clone().addScaledVector(u, dimMao(id)[1] / 2 * (o.escala || 1)) }; };
function faltaAlvo(st, alvo, tv) { // vetor que falta para o objeto chegar (boca ou orelha)
 pose(st, tv); const o = st.obj, X = topoObj(o, o.id), r = dimMao(o.id)[0] / 2;
 if (alvo === 'boca') { const b = naCab('boca'), v = b.clone().sub(X.topo); v.addScaledVector(X.u, -v.dot(X.u)); const borda = X.topo.clone().addScaledVector(v.normalize(), r); return b.sub(borda); }
 const or = naCab('orelha' + o.lado), fora = or.clone().sub(naCab('cabeca')).normalize(); return or.lerp(naCab('boca'), 0.42).addScaledVector(fora, 0.025).sub(X.c);
}

function pertoObj(st, alvo, l) { // o momento em que o próprio objeto chega mais perto da boca ou da orelha
 const P = perto(st, alvo, l, 0.12), T = tempos(80), D = T.map(tv => faltaAlvo(st, alvo, tv).length()); if (alvo === 'orelha') { const L = T.map((_, i) => i).filter(i => T[i] >= P.ini && T[i] <= P.fim).sort((a, b) => D[a] - D[b]); return { ...P, t: T[L[Math.floor(L.length / 2)]] }; }
 const k = D.indexOf(Math.min(...D)); let a = k, b = k; while (a > 0 && D[a - 1] < D[k] + 0.05) a--; while (b < T.length - 1 && D[b + 1] < D[k] + 0.05) b++; return { t: T[k], ini: T[a], fim: T[b] };
}

// ---------- mão no colo: sentado sem mesa, a mão descansa na perna ----------
function sentadoDe(st) { // trecho em que a pessoa já está sentada
 const T = tempos(50), hy = T.map(tv => { pose(st, tv); return wp(ossoPor.Hips).y; }), lo = Math.min(...hy), k = T.map((_, i) => i).filter(i => hy[i] < lo + 0.05); return { ini: T[k[0]], fim: T[k[k.length - 1]] };
}
function folgaColo(l, ponta) { // na pose atual: distância da mão até a perna e a altura dela por cima da coxa
 const B = corpo(), C = B.coxa[l].map(i => pv(i).clone()); let d = 1e9;
 const altura = M => { let alt = 1e9; for (const m of M) { let topo = -1e9; for (const c of C) { d = Math.min(d, m.distanceToSquared(c)); if (Math.hypot(m.x - c.x, m.z - c.z) < 0.03) topo = Math.max(topo, c.y); } if (topo > -1e8) alt = Math.min(alt, m.y - topo); } return alt; };
 const todos = altura(B['mao' + l].map(i => pv(i).clone())), so = altura(B['palma' + l].map(i => pv(i).clone())), alt = ponta ? todos + 0.006 : Math.min(so + 0.004, todos + 0.014); // encosta a palma; um dedo mais baixo pode afundar no tecido até 1,4 cm
 const pa = palma(l).p; let dp = 1e9; for (const c of C) dp = Math.min(dp, pa.distanceTo(c)); // a palma, e não só a ponta do dedo
 return { d: Math.sqrt(d), dp, alt: alt > 1e8 ? null : alt };
}
function palmaFixa(l) { // a palma nos eixos da própria mão, tirada da pose de fábrica (braços abertos, palma para baixo): não depende de como os dedos estão
 const sk = malha.skeleton, L = LADO[l], bind = n => { const i = sk.bones.indexOf(ossoPor[n]); return sk.boneInverses[i].clone().invert(); }, pos = n => new V3().setFromMatrixPosition(bind(n));
 const H = bind(L + 'Hand'), inv = new QT().setFromRotationMatrix(new THREE.Matrix4().extractRotation(H)).invert(), h = pos(L + 'Hand'), ao = pos(L + 'HandIndex1').sub(h).normalize(), n = pos('Hips').sub(pos('Head')).normalize(); n.addScaledVector(ao, -n.dot(ao)).normalize();
 return { ao: ao.applyQuaternion(inv), n: n.applyQuaternion(inv) };
}
function dirColo(st0, l, ponta) { // apoia a mão na coxa enquanto a pessoa está sentada, acompanhando a perna
 const st = copia(st0), J = sentadoDe(st), d = dur(), g = 'braco' + l, N = cadeia(g), s = 0.4, L = LADO[l];
 for (const p of [...partesG(g), 'dedos' + l]) for (const tv of [J.ini - s, J.fim + s]) if (tv > 0.05 && tv < d - 0.05) { const G = grupos(st).get(p + '|'); st.marcas.push({ id: novoId(), parte: p, osso: null, t: +tv.toFixed(4), q: G ? valorMarcas(G, tv).q.toArray() : [0, 0, 0, 1] }); }
 // o lugar na coxa sai de onde a mão já queria ficar; é o mesmo o tempo todo, para ela não escorregar
 const meio = (J.ini + J.fim) / 2; pose(st, meio); const q0 = wp(ossoPor[L + 'UpLeg']), j0 = wp(ossoPor[L + 'Leg']), eixo = j0.clone().sub(q0), k = THREE.MathUtils.clamp(palma(l).p.sub(q0).dot(eixo) / eixo.lengthSq(), 0.5, 0.8);
 // a palma é medida uma vez, com a mão como veio: depois de abrir os dedos a medida mudaria
 const inv = qm(L + 'Hand').invert(), p0 = palma(l), pL = p0.p.clone().sub(wp(ossoPor[L + 'Hand'])).applyQuaternion(inv), { n: nL, ao: aL } = palmaFixa(l);
 const palmaF = () => { const Q = qm(L + 'Hand'); return { p: pL.clone().applyQuaternion(Q).add(wp(ossoPor[L + 'Hand'])), n: nL.clone().applyQuaternion(Q), ao: aL.clone().applyQuaternion(Q) }; };
 const n = Math.max(2, Math.ceil((J.fim - J.ini) / 0.25)), K = []; for (let i = 0; i <= n; i++) K.push(J.ini + (J.fim - J.ini) * i / n);
 for (const tv of K) { let sobe = 0.07; for (let v = 0; v < 5; v++) {
  pose(st, tv); const q = wp(ossoPor[L + 'UpLeg']), j = wp(ossoPor[L + 'Leg']), ao = j.clone().sub(q).normalize(), cima = new V3(0, 1, 0).addScaledVector(ao, -ao.y).normalize(), dentro = new V3().crossVectors(ao, cima).multiplyScalar(l === 'E' ? 1 : -1);
  const P = palmaF(), dedos = ao.clone().addScaledVector(dentro, 0.3).normalize(), nn = cima.clone().negate(); nn.addScaledVector(dedos, -nn.dot(dedos)).normalize();
  const base = (a, b) => new THREE.Matrix4().makeBasis(a, b, new V3().crossVectors(a, b)), R = new QT().setFromRotationMatrix(base(dedos, nn).multiply(base(P.ao, P.n).transpose()));
  const h = wp(ossoPor[L + 'Hand']), braco = P.p.clone().sub(h).applyQuaternion(R), alvo = q.clone().lerp(j, k).addScaledVector(cima, sobe).sub(braco);
  dirLeva(st, g, alvo, tv, { ini: tv, fim: tv, s: 0 }, R.multiply(qm(L + 'Hand'))); pose(st, tv);
  const i2 = ossoPor[L + 'HandIndex2'], i3 = ossoPor[L + 'HandIndex3']; if (i2 && i3) { // abre os dedos pela dobradiça da mão: sem isso só as pontas encostam e a palma fica no ar
   const P2 = palmaF(), eixo = new V3().crossVectors(P2.ao, P2.n).normalize(), u = wp(i3).sub(wp(i2)); let c = Math.atan2(u.dot(P2.n), u.dot(P2.ao)); if (c < -0.6) c += 2 * Math.PI; // quanto o dedo está fechado
   const giro2 = -THREE.MathUtils.clamp((c - 0.4) / 0.7, 0, 3); if (Math.abs(giro2) > 0.05 && v < 4) { dirSoma(st, 'dedos' + l, new QT().setFromAxisAngle(eixo, giro2), null, { ini: tv, fim: tv, s: 0 }); pose(st, tv); } }
  const f = folgaColo(l, ponta); if (f.alt == null || Math.abs(f.alt) < 0.003) break; sobe -= f.alt; } }
 return st;
}

// ---------- conferir: o que está estranho nesta animação ----------
async function dirAnalisa(st, vivo = () => true) {
 const C = cenaDe(), B = corpo(), M = movel(), T = tempos(), piso = pisoCena(), L = [], anda = /walk|run|jump|strafe|turn|push|pacing|dance/.test(atual.clip || atual.id);
 const pes = [], X = {}, self = { E: [], D: [] }; let maoPerto = 1e9, maoT = 0; const pts = atrPontos();
 const passo = Math.max(6, 2 * Math.ceil(pts.length / 2 / 2600) * 1);
 for (let k = 0; k < T.length; k++) {
  if (k % 4 === 0) { aplica(); await pausa(); if (!vivo()) return null; }
  const tv = T[k]; pose(st, tv); pes.push({ t: tv, E: maisBaixo(B.peE) - piso, D: maisBaixo(B.peD) - piso });
  if (M) {
   const P = {}; for (let j = 0; j < pts.length; j += passo) { const p = pv(pts[j]), f = atrDentro(M, p.x, p.y, p.z); if (f > (C.obj === 'cadeira' && /^(quadril|coxa)/.test(pts[j + 1]) ? 0.045 : !SENTA(C.obj) && /^(mao|dedos|antebraco)/.test(pts[j + 1]) ? 0.035 : 0.015)) { const q = P[pts[j + 1]] ||= { n: 0, f: 0 }; q.n++; q.f = Math.max(q.f, f); } }
   for (const p in P) if (P[p].n > 1) { const g = grupoDe(p), x = X[g] ||= { g, partes: new Set(), T: [], f: 0 }; x.partes.add(p); x.n = (x.n || 0) + P[p].n; if (x.T[x.T.length - 1] !== tv) x.T.push(tv); if (P[p].f > x.f) { x.f = P[p].f; x.t = tv; } }
   if (!SENTA(C.obj)) for (const l of ['E', 'D']) { const d = distMovel(M, wp(ossoPor[LADO[l] + 'HandIndex2'] || ossoPor[LADO[l] + 'Hand'])); if (d < maoPerto) { maoPerto = d; maoT = tv; } }
  }
  for (const l of ['E', 'D']) { const f = noCorpo(l); if (f > 0.03) self[l].push({ t: tv, f }); }
 }
 if (C.obj === 'cadeira') { let m = null; for (const tv of T) { pose(st, tv); const h = wp(ossoPor.Hips); if (!m || h.y < m.h.y - 0.002) m = { h, t: tv }; } if (Math.hypot(m.h.x, m.h.z - THREE.MathUtils.clamp(m.h.z, 0, 0.1)) > 0.05) L.push({ tipo: 'assento', g: 'tronco', d: Math.hypot(m.h.x, m.h.z), v: [-m.h.x, 0, -m.h.z], t: m.t, texto: PERS.nome + ' senta ' + fmt(Math.hypot(m.h.x, m.h.z) * 100, 0) + ' cm fora da cadeira' }); }
 // pés e chão
 const baixo = pes.map(p => Math.min(p.E, p.D)), med = mediana(baixo), fundo = Math.min(...baixo), kf = baixo.indexOf(fundo);
 if (med > 0.015) L.push({ tipo: 'chao', g: 'tronco', dy: -med, t: 0, texto: PERS.nome + ' está flutuando ' + fmt(med * 100, 0) + ' cm' });
 else if (med < -0.02) L.push({ tipo: 'chao', g: 'tronco', dy: -med, t: 0, texto: 'Os pés estão enterrados ' + fmt(-med * 100, 0) + ' cm no chão' });
 else if (fundo < -0.03) L.push({ tipo: 'chaoHora', g: pes[kf].E < pes[kf].D ? 'pernaE' : 'pernaD', pes, t: pes[kf].t, texto: 'O pé ' + (pes[kf].E < pes[kf].D ? 'esquerdo' : 'direito') + ' entra ' + fmt(-fundo * 100, 0) + ' cm no chão aos ' + fmt(pes[kf].t, 1) + ' s' });
 else if (!anda && Math.max(...baixo) - med > 0.04) { const k = baixo.indexOf(Math.max(...baixo)); L.push({ tipo: 'chaoHora', g: 'tronco', pes, t: pes[k].t, texto: 'Os dois pés saem do chão aos ' + fmt(pes[k].t, 1) + ' s (' + fmt(baixo[k] * 100, 0) + ' cm)' }); }
 for (const x of Object.values(X).sort((a, b) => b.f - a.f)) if (x.T.length > 1 || x.f > 0.03) L.push({ tipo: 'movel', n: x.n, g: x.g, partes: [...x.partes], T: x.T, t: x.t, f: x.f, texto: NOME_G[x.g] + ' entra ' + fmt(Math.max(1, x.f * 100), 0) + ' cm ' + NO_MOVEL[C.obj] + ', ' + trecho(x.T[0], x.T[x.T.length - 1]) });
 for (const l of ['E', 'D']) if (self[l].length > 1) { const p = self[l].reduce((a, b) => b.f > a.f ? b : a); L.push({ tipo: 'corpo', g: 'braco' + l, T: self[l].map(x => x.t), t: p.t, f: p.f, texto: NOME_G['braco' + l] + ' entra ' + fmt(p.f * 100, 0) + ' cm no próprio corpo, ' + trecho(self[l][0].t, self[l][self[l].length - 1].t) }); }
 if (M && !SENTA(C.obj) && maoPerto > 0.06) L.push({ tipo: 'alcance', g: 'tronco', d: maoPerto, t: maoT, texto: 'As mãos não chegam ' + NO_MOVEL[C.obj] + ' (faltam ' + fmt(maoPerto * 100, 0) + ' cm)' });
 if (C.obj === 'cadeira' && !st.aprovado) { // sentado sem mesa, a mão parada no ar parece erro
  const J = sentadoDe(st), TS = [0.35, 0.6, 0.85].map(k => J.ini + (J.fim - J.ini) * k); for (const l of ['E', 'D']) { const f = mediana(TS.map(tv => { pose(st, tv); return folgaColo(l).dp; })); (DIR.colo ||= {})[l] = f; if (f > 0.065) L.push({ tipo: 'colo', g: 'braco' + l, l, d: f, t: TS[1], texto: 'A mão ' + (l === 'E' ? 'esquerda' : 'direita') + ' fica no ar quando ' + PERS.nome + ' está sentad' + (/^(helena|bianca|patricia|renata|tereza|lucia|camila|lourdes)$/.test(PERS.id) ? 'a' : 'o') }); }
 }
 // objeto na mão
 if (C.mao) {
  await maosLista();
  if (!st.obj || !st.obj.id) L.push({ tipo: 'poeObj', g: 'bracoD', t: 0, texto: 'Está sem ' + O_MAO[C.mao] + ' na mão' });
  else {
   const l = st.obj.lado || 'D', nomeO = MAO.lista.find(o => o.id === st.obj.id).nome.toLowerCase(), M2 = maoDoAlvo(st, C.alvo || 'boca');
   if (C.alvo && M2.l !== l) L.push({ tipo: 'poeObj', g: 'braco' + M2.l, t: M2.t, texto: 'O objeto (' + nomeO + ') está na mão errada' });
   else {
    if (C.alvo) { const P = pertoObj(st, C.alvo, l), f = faltaAlvo(st, C.alvo, P.t); if (f.length() > 0.035) L.push({ tipo: 'alvo', g: 'braco' + l, P, t: P.t, f: f.length(), texto: (C.alvo === 'boca' ? 'Na hora de beber, a borda do copo fica a ' : 'O celular fica a ') + fmt(f.length() * 100, 0) + ' cm ' + (C.alvo === 'boca' ? 'da boca' : 'da orelha') }); }
    if (st.obj.id !== 'celular' && dimMao(st.obj.id)[1] > 0.06 && C.alvo) { const T2 = tempos(9), m = mediana(T2.map(tv => { pose(st, tv); return topoObj(st.obj, st.obj.id).u.angleTo(palma(l).e) / GRAU; })); if (m > 35) L.push({ tipo: 'poeObj', g: 'braco' + l, t: 0, torto: true, texto: 'O objeto (' + nomeO + ') está torto na mão' }); }
   }
  }
 }
 aplica(); return L;
}
function distMovel(M, p) { // distância até o móvel (amostra das faces)
 if (!M.am) { const s = Math.max(1, Math.ceil(M.T.length / 3500)); M.am = M.T.filter((_, i) => i % s === 0).map(t => [(t[0] + t[3] + t[6]) / 3, (t[1] + t[4] + t[7]) / 3, (t[2] + t[5] + t[8]) / 3]); M.cx = M.T.reduce((b, t) => { for (let k = 0; k < 9; k++) { const a = k % 3; b[a] = Math.min(b[a], t[k]); b[a + 3] = Math.max(b[a + 3], t[k]); } return b; }, [1e9, 1e9, 1e9, -1e9, -1e9, -1e9]); }
 const c = M.cx, cx = Math.hypot(Math.max(c[0] - p.x, 0, p.x - c[3]), Math.max(c[1] - p.y, 0, p.y - c[4]), Math.max(c[2] - p.z, 0, p.z - c[5])); if (cx > 0.25) return cx;
 let m = 1e9; for (const a of M.am) m = Math.min(m, (a[0] - p.x) ** 2 + (a[1] - p.y) ** 2 + (a[2] - p.z) ** 2); return Math.max(cx, Math.sqrt(m) - 0.03);
}

// ---------- arrumar ----------
function custo(st, g, T, ref) { // quanto maior, pior: dentro do móvel, dentro do corpo, longe do lugar original, pé fora do chão
 const M = movel(), B = corpo(), piso = pisoCena(), l = g.slice(-1), V = g === 'tronco' ? [...B.tronco, ...B.perna.E, ...B.perna.D] : g.startsWith('braco') ? B.braco[l] : B.perna[l]; let c = 0, dentro = 0;
 T.forEach((tv, i) => {
  pose(st, tv); let s = 0; if (M) for (const k of V) { const p = pv(k), f = atrDentro(M, p.x, p.y, p.z); if (f > 0.004) { s += (f * 100) ** 2; dentro = Math.max(dentro, f); } }
  c += s / V.length * 40;
  if (g.startsWith('braco')) { const f = noCorpo(l); if (f > 0.015) c += (f * 100) ** 2; dentro = Math.max(dentro, f - 0.015); }
  if (g.startsWith('perna')) { const y = maisBaixo(B['pe' + l]) - piso; c += (Math.max(0, Math.abs(y - ref[i].y) - 0.012) * 100) ** 2 * 0.5; }
  if (g !== 'tronco') c += (wp(ossoPor[cadeia(g)[2]]).distanceTo(ref[i].p) * 100) ** 2 * (g.startsWith('braco') ? 0.05 : 0.012);
 });
 return { c: c / T.length + (Math.max(0, dentro - 0.01) * 100) ** 2, dentro };
}
async function dirTira(st, a) { // tira o membro de dentro do móvel ou do corpo, mexendo o mínimo
 const g = a.g, l = g.slice(-1), d = dur(), n = a.T.length, todo = n > tempos().length * 0.5 || a.T[n - 1] - a.T[0] > d * 0.6;
 const jan = todo ? null : { ini: a.T[0] - 0.05, fim: a.T[n - 1] + 0.05, s: 0.4 }, base = todo ? tempos(9) : a.T, T = [...new Set([...base.filter((_, i) => i % Math.ceil(base.length / 7) === 0), a.t])];
 const B = corpo(), piso = pisoCena(), ref = T.map(tv => { pose(st, tv); return { p: g === 'tronco' ? null : wp(ossoPor[cadeia(g)[2]]), y: g.startsWith('perna') ? Math.max(0, maisBaixo(B['pe' + l]) - piso) : 0 }; });
 const eixos = g === 'tronco' ? [['corpo', 0], ['corpo', 2], ['tronco', 0]] : partesG(g).slice(0, 2).flatMap(p => [[p, 0], [p, 1], [p, 2]]);
 const zero = eixos.map(() => 0), faz = v => { const s = copia(st), por = {}; eixos.forEach(([p, e], i) => { (por[p] ||= [0, 0, 0])[e] = v[i]; }); for (const p in por) if (por[p].some(Boolean)) p === 'corpo' ? dirSoma(s, p, null, por[p].map(z => z / 400), jan) : dirSoma(s, p, new QT().setFromEuler(new THREE.Euler(...por[p].map(z => z * GRAU))), null, jan); return s; };
 const nota = v => { const r = custo(faz(v), g, T, ref); r.c += v.reduce((s, z) => s + z * z, 0) * 0.0015; return r; };
 const ini = nota(zero), inicio = [zero]; if (g.startsWith('perna')) inicio.push([0, 0, 0, -20, 0, 0], [0, 0, 0, 20, 0, 0], [8, 0, 0, -12, 0, 0], [-8, 0, 0, 12, 0, 0]); if (g === 'tronco') inicio.push([0, 40, 0], [0, -40, 0]);
 let x = zero, m = ini; for (const v of inicio) { const r = nota(v); if (r.c < m.c) { m = r; x = v.slice(); } } x = x.slice();
 for (const p of [16, 8, 4, 2]) for (let volta = 0; volta < 4; volta++) { let mudou = false;
  for (let i = 0; i < x.length; i++) for (const s of [p, -p]) { if (Math.abs(x[i] + s) > 45) continue; const v = x.slice(); v[i] += s; const r = nota(v); if (r.c < m.c - 0.01) { m = r; x = v; mudou = true; break; } }
  aplica(); await pausa(); if (!mudou) break; }
 if (m.c > ini.c * 0.85 || m.dentro > ini.dentro - 0.003) return null;
 return faz(x);
}
async function dirEncaixa(st) { // afasta ou aproxima o corpo do móvel: só o tanto que tira do móvel e ainda deixa a mão alcançar
 const M = movel(), B = corpo(), F = tempos(12), V = [...B.tronco.filter((_, i) => i % 3 === 0), ...B.perna.E.filter((_, i) => i % 5 === 0), ...B.perna.D.filter((_, i) => i % 5 === 0)], H = [...B.braco.E.filter((_, i) => i % 2 === 0), ...B.braco.D.filter((_, i) => i % 2 === 0)], P = [], Q = [], pontas = [];
 for (const tv of F) { pose(st, tv); P.push(V.map(k => pv(k).toArray())); Q.push(H.map(k => pv(k).toArray())); for (const l of ['E', 'D']) pontas.push(wp(ossoPor[LADO[l] + 'HandIndex2'] || ossoPor[LADO[l] + 'Hand'])); }
 aplica(); let m = null;
 for (let dz = -0.4; dz <= 0.401; dz += 0.02) { for (const dx of [0, -0.06, 0.06]) {
  let c = Math.abs(dz) * 8 + Math.abs(dx) * 14; for (const L of P) for (const p of L) { const f = atrDentro(M, p[0] + dx, p[1], p[2] + dz); if (f > 0.005) c += (f * 100) ** 2 / 14; }
  for (const L of Q) for (const p of L) { const f = atrDentro(M, p[0] + dx, p[1], p[2] + dz) - 0.02; if (f > 0) c += (f * 100) ** 2 / 14; }
  let alc = 1e9; for (const h of pontas) alc = Math.min(alc, distMovel(M, new V3(h.x + dx, h.y, h.z + dz))); c += (Math.max(0, alc - 0.02) * 100) ** 2 * 1.5; if (!m || c < m.c) m = { c, dx, dz };
 } await pausa(); }
 return m && (Math.abs(m.dz) > 0.01 || m.dx) ? m : null;
}
async function dirArrumaUm(st0, a, primeira) { // devolve { st, fiz } ou null se não achou jeito
 let st = copia(st0); const C = cenaDe();
 if (a.tipo === 'chao' && SENTA(C.obj) && !a.jeito) { // na mesa há dois jeitos: descer o corpo todo ou só levar os pés ao chão. Fica o que deixa menos coisa errada
  let m = null; for (const jeito of C.obj === 'mesa' ? ['corpo', 'pernas'] : ['corpo', 'meio', 'alto']) { const r = await dirArrumaUm(st0, { ...a, jeito }), p = pesoM(await dirAnalisa(r.st)); if (!m || p < m.p - 0.3) m = { ...r, p }; } return { st: m.st, fiz: m.fiz };
 }
 if (a.jeito === 'pernas') { const tv = dur() / 2; for (const g of ['pernaE', 'pernaD']) { pose(st, tv); dirLeva(st, g, wp(ossoPor[cadeia(g)[2]]).add(new V3(0, a.dy, 0)), tv, null); } return { st, fiz: 'pus os pés no chão' }; }
 if (a.tipo === 'chao' && SENTA(C.obj)) { // sentado, descer tudo afundaria no assento: desce um pouco o corpo e estica as pernas
  const T = tempos(30), hy = T.map(tv => { pose(st, tv); return wp(ossoPor.Hips).y; }), lo = Math.min(...hy), k = T.map((_, i) => i).filter(i => hy[i] < lo + 0.13), todo = k.length > T.length * 0.9, jan = todo ? null : { ini: T[k[0]], fim: T[k[k.length - 1]], s: 0.35 }, meio = (T[k[0]] + T[k[k.length - 1]]) / 2, no = a.jeito === 'corpo' ? 1 : a.jeito === 'alto' ? 0 : 0.5;
  dirSoma(st, 'corpo', null, [0, a.dy, 0], null); if (no < 1) { dirSoma(st, 'corpo', null, [0, -a.dy * (1 - no), 0], jan); for (const g of ['pernaE', 'pernaD']) { pose(st, meio); dirLeva(st, g, wp(ossoPor[cadeia(g)[2]]).add(new V3(0, a.dy * (1 - no), 0.03)), meio, jan); } }
  return { st, fiz: 'pus os pés no chão' };
 }
 if (a.tipo === 'chao') { dirSoma(st, 'corpo', null, [0, a.dy, 0], null); return { st, fiz: 'pus os pés no chão' }; }
 if (a.tipo === 'assento') { dirSoma(st, 'corpo', null, a.v, null); return { st, fiz: 'acertei o lugar na cadeira' }; }
 if (a.tipo === 'chaoHora') { // sobe ou desce só nas horas em que precisa
  const d = dur(); let k = 0;
  for (let i = 0; i < a.pes.length; i++) { const p = a.pes[i], y = Math.min(p.E, p.D); if (Math.abs(y) < 0.012) continue; let j = i; while (j + 1 < a.pes.length && Math.abs(Math.min(a.pes[j + 1].E, a.pes[j + 1].D)) >= 0.012 && a.pes[j + 1].t - p.t < 0.45) j++;
   const seg = a.pes.slice(i, j + 1).map(q => Math.min(q.E, q.D)), v = seg.reduce((x, y2) => Math.abs(y2) > Math.abs(x) ? y2 : x); dirSoma(st, 'corpo', null, [0, -v, 0], { ini: p.t, fim: a.pes[j].t, s: 0.12 }); i = j; if (++k > 40) break; }
  return { st, fiz: 'acertei os pés no chão em cada momento' };
 }
 if (primeira && (a.tipo === 'movel' || a.tipo === 'alcance') && !SENTA(C.obj)) { const e = await dirEncaixa(st); if (e) { dirSoma(st, 'corpo', null, [e.dx, 0, e.dz], null); return { st, fiz: (e.dz < 0 ? 'afastei' : 'cheguei') + ' o corpo ' + fmt(Math.hypot(e.dx, e.dz) * 100, 0) + ' cm ' + (e.dz < 0 ? 'do móvel' : 'para perto do móvel') }; } }
 if (a.tipo === 'movel' || a.tipo === 'corpo') { const r = await dirTira(st, a); return r && { st: r, fiz: 'tirei ' + NOME_G[a.g].toLowerCase() + (a.tipo === 'movel' ? ' de dentro ' + NO_MOVEL[C.obj].replace(/^na /, 'da ').replace(/^no /, 'do ').replace(' na ', ' da ') : ' de dentro do corpo') }; }
 if (a.tipo === 'alcance') { dirSoma(st, 'corpo', null, [0, 0, Math.min(0.35, a.d - 0.02)], null); return { st, fiz: 'cheguei o corpo ' + fmt((a.d - 0.02) * 100, 0) + ' cm para perto do móvel' }; }
 if (a.tipo === 'poeObj') { const m = C.obj ? maoNoMovel(st) : maoDoAlvo(st, C.alvo || 'boca'); poeNaMao(st, st.obj?.id || C.mao, m.l, C.alvo); if (C.obj && st.obj.ini == null) st.obj.ini = +m.t.toFixed(2); return { st, fiz: a.torto ? 'endireitei o objeto na mão' : 'pus ' + O_MAO[C.mao] + ' na mão' }; }
 if (a.tipo === 'colo') return { st: dirColo(st, a.l), fiz: 'apoiei a mão ' + (a.l === 'E' ? 'esquerda' : 'direita') + ' na perna' };
 if (a.tipo === 'alvo') {
  const l = st.obj.lado, longo = a.P.fim - a.P.ini > dur() * 0.5, tv = a.P.t;
  if (faltaAlvo(st, C.alvo, tv).length() > 0.14) return null; // longe demais: mexer tanto estragaria o movimento
  for (let i = 0; i < 3; i++) { const f = faltaAlvo(st, C.alvo, tv); if (f.length() < 0.01) break; dirLeva(st, 'braco' + l, wp(ossoPor[LADO[l] + 'Hand']).add(f), tv, longo && a.P.fim - a.P.ini > dur() - 0.3 ? null : { ini: a.P.ini, fim: a.P.fim, s: 0.5 }); }
  return { st, fiz: C.alvo === 'boca' ? 'levei o copo até a boca' : 'encostei o celular na orelha' };
 }
 return null;
}
async function dirAssento(st0, peso) { // sentado à mesa: procura a altura e a distância do corpo, com os pés no chão e as mãos onde estavam
 const tv = dur() / 2, piso = pisoCena(), B = corpo(); pose(st0, tv); const alvo = {}; for (const g of ['bracoE', 'bracoD', 'pernaE', 'pernaD']) alvo[g] = wp(ossoPor[cadeia(g)[2]]).clone();
 for (const l of ['E', 'D']) { const f = maisBaixo(B['pe' + l]) - piso; if (Math.abs(f) < 0.08) alvo['perna' + l].y -= f; }
 const tenta = async (dy, dz) => { const st = copia(st0); dirSoma(st, 'corpo', null, [0, dy, dz], null); for (let v = 0; v < 2; v++) for (const g in alvo) { pose(st, tv); const d = alvo[g].clone(); if (g.startsWith('braco')) d.y += 0.005; dirLeva(st, g, d, tv, null); } const L = await dirAnalisa(st); return { st, L, dy, dz, p: pesoL(L) + (Math.abs(dy) + Math.abs(dz)) * 6 }; };
 let m = null; for (const dy of [0, 0.03, 0.06, -0.03]) for (const dz of [0, -0.04, 0.04]) { const r = await tenta(dy, dz); if (!m || r.p < m.p) m = r; }
 for (const [y, z] of [[0.015, 0], [-0.015, 0], [0, 0.02], [0, -0.02]]) { const r = await tenta(m.dy + y, m.dz + z); if (r.p < m.p) m = r; }
 return pesoL(m.L) < peso - 0.5 ? m : null;
}
async function dirAssentoCad(st0, peso) { // sentar e levantar: acerta a altura só enquanto a pessoa está sentada, com os pés onde estavam
 const T = tempos(40), hy = T.map(tv => { pose(st0, tv); return wp(ossoPor.Hips).y; }), lo = Math.min(...hy), k = T.map((_, i) => i).filter(i => hy[i] < lo + 0.13), a = T[k[0]], b = T[k[k.length - 1]], jan = { ini: a, fim: b, s: 0.35 }, meio = a <= 0.05 ? a + (b - a) * 0.3 : b >= dur() - 0.05 ? b - (b - a) * 0.3 : (a + b) / 2, piso = pisoCena(), B = corpo(), alvo = {};
 pose(st0, meio); for (const l of ['E', 'D']) { const p = wp(ossoPor[cadeia('perna' + l)[2]]).clone(), f = maisBaixo(B['pe' + l]) - piso; if (Math.abs(f) < 0.08) p.y -= f; alvo['perna' + l] = p; }
 const tenta = async (dy, dz, pe = 0) => { const st = copia(st0); if (pe) dirSoma(st, 'corpo', null, [0, 0, pe], null); dirSoma(st, 'corpo', null, [0, dy, dz - pe], jan); for (let v = 0; v < 2; v++) for (const g in alvo) { pose(st, meio); dirLeva(st, g, alvo[g].clone().add(new V3(0, 0, pe)), meio, jan); } const L = await dirAnalisa(st); const n = L.reduce((x, y) => x + (y.n || 0), 0); n0 ??= n || 1; return { st, L, dy, dz, pe, p: pesoM(L) + 12 * n / n0 + (Math.abs(dy) + Math.abs(dz) + pe * 0.5) * 30 }; };
 let n0, p0, m = null; for (const dy of [0, 0.03, 0.06, 0.09]) for (const [dz, pe] of [[0, 0], [0.04, 0], [0.04, 0.06], [0.08, 0.04], [0.08, 0.12]]) { const r = await tenta(dy, dz, pe); p0 ??= r.p; if (!m || r.p < m.p) m = r; }
 for (const [y, z, k] of [[0.015, 0, 0], [-0.015, 0, 0], [0, 0.02, 0], [0, -0.02, 0], [0, 0, 0.04], [0, 0, -0.03]]) { const r = await tenta(m.dy + y, m.dz + z, Math.max(0, m.pe + k)); if (r.p < m.p) m = r; }
 return m.p < p0 - 1 && pesoM(m.L) < peso + 1 ? m : null;
}
const pesoL = L => L.reduce((s, a) => s + ({ chao: Math.abs(a.dy || 0) * 200, chaoHora: 3, movel: (a.f || 0) * 100, corpo: (a.f || 0) * 100, alcance: (a.d || 0) * 100, assento: 20 + (a.d || 0) * 100, poeObj: 12, alvo: (a.f || 0) * 100, colo: 3 + (a.d || 0) * 60 })[a.tipo], 0);
const pesoM = L => pesoL(L.filter(x => x.tipo !== 'colo')); // sem as mãos no colo, que são acertadas por último
async function dirArruma(lista) {
 if (DIR.trab) return; DIR.trab = true; tocando = false; botaoTocar(); dirDesenha();
 const id = atual.id, antes = copia(ec()), fiz = [], naoDeu = new Set(); let st = copia(antes), encaixou = false; const juntos = async (r, N) => { for (let k = 0; k < 4; k++) { const b = N.find(x => /^(chaoHora|movel)$/.test(x.tipo)); if (!b) break; const r2 = await dirArrumaUm(r.st, b); if (!r2) break; const N2 = await dirAnalisa(r2.st); if (pesoM(N2) >= pesoM(N) - 0.2) break; r = { st: r2.st, fiz: r.fiz }; N = N2; } return [r, N]; };
 try {
  let L = lista || DIR.achados; const so = lista ? new Set(lista.map(a => a.tipo + a.g)) : null, ordem = ['assento', 'chao', 'chaoHora', 'alcance', 'poeObj', 'movel', 'alvo', 'corpo'];
  for (let v = 0; v < 14; v++) {
   const a = [...L].filter(x => x.tipo !== 'colo' && !naoDeu.has(x.tipo + x.g) && (!so || so.has(x.tipo + x.g))).sort((p, q) => ordem.indexOf(p.tipo) - ordem.indexOf(q.tipo))[0]; if (!a) break;
   dirDiz('Arrumando: ' + a.texto); const enc = !encaixou && /^(movel|alcance)$/.test(a.tipo) && !SENTA(cenaDe().obj); if (enc) encaixou = true; const r = await dirArrumaUm(st, a, enc); if (!r) { naoDeu.add(a.tipo + a.g); continue; }
   let N = await dirAnalisa(r.st), rr = r; if (a.tipo === 'chao' && SENTA(cenaDe().obj) && pesoM(N) >= pesoM(L) - 0.3) [rr, N] = await juntos(r, N); if (DIR.log) DIR.log.push([a.tipo + a.g, pesoL(L), pesoL(N), N.map(x => x.texto)]); if (pesoM(N) >= pesoM(L) - 0.3 && !(a.tipo === 'poeObj')) { if (enc) continue; naoDeu.add(a.tipo + a.g); continue; }
   if (!enc && N.some(x => x.tipo === a.tipo && x.g === a.g)) naoDeu.add(a.tipo + a.g);
   st = rr.st; L = N; if (!fiz.includes(r.fiz)) fiz.push(r.fiz);
  }
  if (!lista && SENTA(cenaDe().obj) && L.some(x => x.tipo === 'movel') && atual.id === id) {
   dirDiz('Acertando a altura na cadeira'); const r = await (cenaDe().obj === 'mesa' ? dirAssento : dirAssentoCad)(st, pesoM(L));
   if (r) { st = r.st; L = r.L; if (DIR.log) DIR.log.push(['assento', r.dy, r.dz, r.pe]); fiz.push('acertei a altura e a distância na cadeira'); for (const a of L.filter(x => x.tipo === 'movel' || x.tipo === 'corpo')) { const r2 = await dirArrumaUm(st, a); if (!r2) continue; const N = await dirAnalisa(r2.st); if (pesoM(N) < pesoM(L) - 0.3) { st = r2.st; L = N; if (!fiz.includes(r2.fiz)) fiz.push(r2.fiz); } } }
  }
  if (L.some(x => x.tipo === 'colo' && (!so || so.has(x.tipo + x.g)))) { // por último, porque a altura do corpo já está certa. As duas mãos juntas: uma aberta e a outra fechada fica estranho
   dirDiz('Apoiando as mãos na perna'); const os = [[['E', 'D'], false], [['E', 'D'], true], [['E'], false], [['D'], false]]; let m = null;
   for (const [k, ponta] of os) { let s2 = st; for (const l of k) s2 = dirColo(s2, l, ponta); const N = await dirAnalisa(s2), p = pesoL(N) - k.length; if (DIR.log) DIR.log.push(['colo' + k.join(''), pesoL(L), pesoL(N), N.map(x => x.texto)]); if (pesoL(N) < pesoL(L) - 0.3 && (!m || p < m.p - 2)) m = { st: s2, N, k, p }; if (k.length === 2 && m && !N.some(x => /^(colo|corpo)$/.test(x.tipo))) break; }
   if (m) { st = m.st; L = m.N; fiz.push(m.k.length === 2 ? 'apoiei as mãos na perna' : 'apoiei a mão ' + (m.k[0] === 'E' ? 'esquerda' : 'direita') + ' na perna'); }
  }
  if (atual.id !== id) return;
  if (!fiz.length) { aviso('Não achei um jeito seguro de arrumar sozinho. Clique na parte do corpo e me diga para onde ela vai.', 6000); return; }
  dirCompara(antes, st, fiz, L);
 } finally { DIR.trab = false; dirDiz(''); dirDesenha(); aplica(); }
}

// ---------- antes e depois ----------
function dirCompara(antes, depois, fiz, sobrou) { DIR.comp = { id: atual.id, antes, depois, fiz, sobrou: sobrou || [] }; DIR.parte = null; DIR.mira = null; tocando = true; botaoTocar(); document.body.classList.add('comparando'); tamanho(); dirVista(); dirDesenha(); }
function dirFimComp(fica) {
 const c = DIR.comp; DIR.comp = null; document.body.classList.remove('comparando'); tamanho(); dirVista();
 if (fica) { muda(() => { estado.clips[c.id] = c.depois; }, ''); dirSalva(); } else { aplica(); dirDesenha(); }
}
let dirS = null, dirSalvando = null;
function dirGuarda() { clearTimeout(dirS); if (db && dirOn() && snap() !== salvoJson) dirS = setTimeout(() => { dirSalvando = salvar(); }, 1500); }
async function dirSalva() { if (db) { await salvar(); } else aviso('Ficou na tela. Para guardar, abra pelo claude.ai.', 3000); }
function dirQuadro() { // antes à esquerda, depois à direita, no mesmo ritmo
 const c = DIR.comp; if (!c || !dirOn()) return false;
 ctlLivre.update(); const w = palco.clientWidth, h = palco.clientHeight, m = Math.floor(w / 2), g = estado.clips[c.id]; giroAjudante.visible = false; marcas.visible = false;
 ren.setScissorTest(true); camLivre.aspect = m / h; camLivre.updateProjectionMatrix();
 [[c.antes, 0], [c.depois, m]].forEach(([st, x]) => { estado.clips[c.id] = st; poseCorrigida(c.id, Math.min(tVisto(), dur()), true); posicionaMao(); ren.setViewport(x, 0, m, h); ren.setScissor(x, 0, m, h); ren.render(cena, camLivre); });
 estado.clips[c.id] = g; ren.setScissorTest(false); ren.setViewport(0, 0, w, h); camLivre.aspect = w / h; camLivre.updateProjectionMatrix(); return true;
}

// ---------- apontar: clicar no corpo e dizer para onde ----------
function dirClicou(k, ev) {
 if (DIR.comp || DIR.trab) return;
 if (DIR.mira) { dirMirou(ev); return; }
 if (!k) { DIR.parte = null; parteSel = null; dirDesenha(); return; }
 const P = PARTES[k]; DIR.parte = P.membro ? grupoDe(k) : k === 'quadril' ? 'corpo' : k; tocando = false; botaoTocar(); dirDesenha();
}
function dirAnel() { // só um anel na parte escolhida
 const a = $('#d-anel'), p = DIR.parte; if (!dirOn() || !p || DIR.comp) { a.hidden = true; return; }
 const v = /^(braco|perna)/.test(p) ? wp(ossoPor[cadeia(p)[2]]).lerp(wp(ossoPor[cadeia(p)[1]]), 0.25) : p === 'cabeca' ? naCab('cabeca') : p === 'tronco' ? wp(ossoPor.Spine2) : wp(ossoPor.Hips);
 v.project(camLivre); a.hidden = false; a.style.left = (v.x + 1) / 2 * palco.clientWidth + 'px'; a.style.top = (1 - v.y) / 2 * palco.clientHeight + 'px';
}
const DIRECAO = { cima: [0, 1, 0], baixo: [0, -1, 0], frente: [0, 0, 1], tras: [0, 0, -1], esq: [1, 0, 0], dir: [-1, 0, 0] };
function dirAplicaMov(st, p, mov, gir, tv, jan) { // mov em cm [esquerda, cima, frente]; gir em graus [baixar, virar p/ esquerda, inclinar p/ esquerda]
 if (/^(braco|perna)/.test(p)) {
  if (mov && mov.some(Boolean)) { pose(st, tv); dirLeva(st, p, wp(ossoPor[cadeia(p)[2]]).add(new V3(...mov).multiplyScalar(0.01)), tv, jan); }
  if (gir && gir.some(Boolean)) dirSoma(st, partesG(p)[2], new QT().setFromEuler(new THREE.Euler(gir[0] * GRAU, gir[1] * GRAU, -gir[2] * GRAU)), null, jan);
 } else if (p === 'corpo') { if (mov) dirSoma(st, 'corpo', null, mov.map(x => x / 100), jan); if (gir && gir.some(Boolean)) dirSoma(st, 'quadril', new QT().setFromEuler(new THREE.Euler(gir[0] * GRAU, gir[1] * GRAU, -gir[2] * GRAU)), null, jan); }
 else if (gir && gir.some(Boolean)) dirSoma(st, p, new QT().setFromEuler(new THREE.Euler(gir[0] * GRAU, gir[1] * GRAU, -gir[2] * GRAU)), null, jan);
}
const janEsc = () => DIR.escopo === 'hora' ? janela(Math.min(tVisto(), dur())) : null;
function dirMexe(mov, gir) { const tv = Math.min(tVisto(), dur()); muda(() => dirAplicaMov(ec(), DIR.parte, mov, gir, tv, janEsc()), ''); }
function dirCotovelo(s) { // abre ou fecha o cotovelo (ou o joelho) sem tirar a mão do lugar
 const tv = Math.min(tVisto(), dur()), g = DIR.parte, N = cadeia(g), P = partesG(g); muda(() => {
  const st = ec(); pose(st, tv); const A = wp(ossoPor[N[0]]), C = wp(ossoPor[N[2]]), ax = C.clone().sub(A).normalize(), lado = g.endsWith('E') ? 1 : -1, B = wp(ossoPor[N[1]]);
  const gira = a => A.clone().add(B.clone().sub(A).applyAxisAngle(ax, a)), sinal = (gira(0.1).x - B.x) * lado > 0 ? 1 : -1, q = new QT().setFromAxisAngle(ax, s * sinal * 9 * GRAU), W0 = qm(N[2]);
  dirSoma(st, P[0], q, null, janEsc()); dirLeva(st, g, C, tv, janEsc(), W0); }, '');
}
const mirRay = new THREE.Raycaster();
function dirMirou(ev) { // a pessoa clicou no lugar para onde a mão vai ou para onde a cabeça olha
 const r = ren.domElement.getBoundingClientRect(); mirRay.setFromCamera(new THREE.Vector2((ev.clientX - r.left) / r.width * 2 - 1, -(ev.clientY - r.top) / r.height * 2 + 1), camLivre);
 raiz.updateMatrixWorld(true); malha.skeleton.update(); malha.computeBoundingSphere();
 const hit = mirRay.intersectObjects([malha, ...objG.children, chao], true).filter(h => { if (h.object !== malha || !/^braco/.test(DIR.parte)) return true; let mb = 0, mx = -1; const g = malha.geometry; for (let k = 0; k < 4; k++) { const w = g.attributes.skinWeight.getComponent(h.face.a, k); if (w > mx) { mx = w; mb = g.attributes.skinIndex.getComponent(h.face.a, k); } } return !malha.skeleton.bones[mb].name.includes(LADO[DIR.parte.slice(-1)] + (DIR.mira === 'mao' ? '' : 'x')) || !/Arm|Hand/.test(malha.skeleton.bones[mb].name); })[0];
 const modoM = DIR.mira; DIR.mira = null; const tv = Math.min(tVisto(), dur());
 if (!hit) { aviso('Ali não tem nada para mirar. Clique num móvel, no corpo ou no chão.', 3000); dirDesenha(); return; }
 const alvo = hit.point.clone(); let f = 0;
 muda(() => {
  const st = ec(); pose(st, tv);
  if (modoM === 'olhar') { const c = naCab('cabeca'), fr = naCab('boca').sub(c); const olho = fr.clone().setY(0).applyQuaternion(new QT()), d = alvo.sub(c); let q = new QT().setFromUnitVectors(fr.clone().addScaledVector(new V3(0, 1, 0).applyQuaternion(qm('Head')), -fr.dot(new V3(0, 1, 0).applyQuaternion(qm('Head')))).normalize(), d.normalize()); const ang = q.angleTo(new QT()); if (ang > 70 * GRAU) q = new QT().slerp(q, 70 * GRAU / ang); dirSoma(st, 'cabeca', q, null, janEsc()); }
  else { const g = DIR.parte, h = wp(ossoPor[cadeia(g)[2]]); const pt = g.startsWith('braco') ? wp(ossoPor[LADO[g.slice(-1)] + 'HandIndex2'] || ossoPor[cadeia(g)[2]]) : h; f = dirLeva(st, g, h.clone().add(alvo.sub(pt)), tv, janEsc()); }
 }, '');
 if (f > 0.01) aviso('O braço não alcança tudo: faltaram ' + fmt(f * 100, 0) + ' cm. Dá para chegar o corpo mais perto.', 4500);
}

// ---------- pedir com as próprias palavras ----------
const PEDIDO_REGRAS = `Você ajuda a dirigir a animação de um personagem 3D sentado ou em pé num escritório. Traduza o pedido do diretor (português do Brasil) em ações pequenas e naturais.
Responda só com JSON: {"acoes":[...],"resumo":"o que você fez, em uma frase curta e simples","nao_da":"se algo do pedido não for possível, diga em uma frase; senão, vazio"}
Cada ação: {"quem":"bracoD|bracoE|pernaD|pernaE|cabeca|tronco|corpo","mover":[esquerda,cima,frente] em cm,"girar":[abaixar,virar_para_a_esquerda,inclinar_para_a_esquerda] em graus,"ini":segundos,"fim":segundos}
- "Esquerda" e "direita" são do personagem. Valores negativos vão para o lado contrário (direita, baixo, trás, levantar).
- Nos braços e pernas, "mover" leva a mão ou o pé (o resto do membro acompanha) e "girar" gira a mão ou o pé. No "corpo", "mover" desloca a pessoa inteira. Cabeça e tronco só usam "girar"; curvar a coluna para a frente é "abaixar" positivo no tronco.
- "ini" e "fim" dizem quando vale; use 0 e a duração para a animação toda.
- Também pode: {"objeto":"copo|xicara|caneca|cafe|lata|celular|folha|pasta|livro|lapis|tablet|prancheta|nenhum","mao":"D|E","ini":s,"fim":s} para pôr, trocar ou tirar o que está na mão, e {"conferir":true} para arrumar sozinho pés, móveis e objeto.
- Tamanhos comuns: "um pouco" 3 cm ou 6 graus; normal 7 cm ou 12 graus; "bastante" 14 cm ou 22 graus. No máximo 6 ações. Não dá para inventar um movimento novo do zero (dançar, pular): diga isso em "nao_da" e deixe "acoes" vazio.`;
function dirContexto() { const d = dur(), st = ec(), C = cenaDe(), cm = v => v.toArray().map(x => Math.round(x * 100)); const m = [0, 0.25, 0.5, 0.75, 1].map(k => { pose(st, k * d); return { s: +(k * d).toFixed(1), maoD: cm(wp(ossoPor.RightHand)), maoE: cm(wp(ossoPor.LeftHand)), cabeca: cm(wp(ossoPor.Head)), peD: cm(wp(ossoPor.RightFoot)), peE: cm(wp(ossoPor.LeftFoot)) }; }); aplica(); return { animacao: atual.nome, duracao_s: +d.toFixed(1), momento_na_tela_s: +Math.min(tVisto(), d).toFixed(1), parte_apontada: DIR.parte, movel: C.obj || null, objeto_na_mao: st.obj?.id || null, posicoes_cm_esquerda_cima_frente: m }; }
async function dirPede(txt) {
 if (!txt.trim() || DIR.trab) return; if (!DIR.sample) { aviso('Pedir por escrito funciona quando a página é aberta no claude.ai.', 4000); return; }
 DIR.trab = true; dirDesenha(); dirDiz('Entendendo o seu pedido'); const antes = copia(ec()), id = atual.id;
 try {
  const r = await DIR.sample.json(PEDIDO_REGRAS + '\n\nSituação: ' + JSON.stringify(dirContexto()) + '\n\nPedido do diretor: ' + txt.slice(0, 600), { modelTier: 'default' });
  if (atual.id !== id) return; await dirExecuta(r, antes);
 } catch (e) { aviso(e && e.code === 'not_granted' ? 'Para pedir por escrito, autorize o uso do Claude nesta página.' : e && e.code === 'rate_limited' ? 'Muitos pedidos seguidos. Espere um minuto e tente de novo.' : 'Não consegui entender esse pedido agora. Tente dizer de outro jeito.', 5000); }
 finally { DIR.trab = false; dirDiz(''); dirDesenha(); aplica(); }
}
async function dirExecuta(r, antes) {
 const st = copia(antes), d = dur(), num = (x, l) => THREE.MathUtils.clamp(+x || 0, -l, l), tri = (a, l) => [0, 1, 2].map(i => num(Array.isArray(a) ? a[i] : 0, l)); let n = 0, confere = false;
 await maosLista();
 for (const a of (Array.isArray(r?.acoes) ? r.acoes : []).slice(0, 8)) {
  if (!a || typeof a !== 'object') continue; if (a.conferir) { confere = true; continue; }
  const ini = THREE.MathUtils.clamp(+a.ini || 0, 0, d), fim = THREE.MathUtils.clamp(a.fim == null ? d : +a.fim || 0, ini, d), toda = ini < 0.05 && fim > d - 0.05;
  if (a.objeto) { if (a.objeto === 'nenhum') delete st.obj; else if (MAO.lista.some(o => o.id === a.objeto)) { poeNaMao(st, a.objeto, a.mao === 'E' ? 'E' : 'D', cenaDe().alvo); if (toda) { delete st.obj.ini; delete st.obj.fim; } else { st.obj.ini = ini; st.obj.fim = fim; } } else continue; n++; continue; }
  if (!/^(braco[ED]|perna[ED]|cabeca|tronco|corpo)$/.test(a.quem)) continue;
  dirAplicaMov(st, a.quem, tri(a.mover, 40), tri(a.girar, 60), (ini + fim) / 2, toda ? null : { ini, fim, s: 0.4 }); n++;
 }
 if (r?.nao_da) aviso(String(r.nao_da).slice(0, 240), 7000);
 if (!n) { if (confere) { DIR.trab = false; await dirArruma(); } else if (!r?.nao_da) aviso('Não entendi o que mudar. Tente dizer a parte do corpo e para onde ela vai.', 5000); return; }
 const L = await dirAnalisa(st); dirCompara(antes, st, [String(r.resumo || 'fiz o que você pediu').slice(0, 200)], L);
}

// ---------- telas ----------
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const bot = (txt, fn, cls = '') => { const b = el('button', 'd-bt ' + cls, txt); b.onclick = fn; return b; };
function dirDiz(txt) { const e = $('#d-diz'); e.hidden = !txt; e.textContent = txt ? txt + '…' : ''; }
const PRINCIPAIS = ['typing', 'helena~typing', 'stand_to_sit', 'sit_to_stand', 'sitting_idle', 'sitting', 'sitting_female', 'sitting_talking', 'drinking', 'talking_on_a_cell_phone', 'talking_on_a_cell_phone_1', 'talking_phone_pacing', 'pacing_and_talking_on_a_phone', 'talking_on_phone', 'using_a_filing_cabinet', 'searching_files_high', 'looking_through_files_low', 'maquina', 'pegar', 'sending_fax', 'using_a_fax_machine', 'walking'];
const NOMES_D = { typing: 'Teclar na mesa', stand_to_sit: 'Sentar', sit_to_stand: 'Levantar', sitting_talking: 'Conversar sentado', drinking: 'Beber', talking_on_a_cell_phone: 'Atender o celular', talking_on_phone: 'Atender o celular', talking_on_a_cell_phone_1: 'Atender o celular', talking_phone_pacing: 'Falar no celular andando', pacing_and_talking_on_a_phone: 'Falar no celular andando', using_a_filing_cabinet: 'Abrir o arquivo', searching_files_high: 'Procurar no arquivo', looking_through_files_low: 'Procurar na gaveta de baixo', maquina: 'Apertar os botões da máquina', pegar: 'Pegar a lata na máquina', sending_fax: 'Usar a xerox', using_a_fax_machine: 'Usar a xerox', walking: 'Andar' };
function dirMenus() {
 const p = $('#d-pers'), a = $('#d-ani'); p.innerHTML = ''; for (const x of PERS_TODOS) p.add(new Option(x.nome, x.id, false, x.id === PERS.id));
 a.innerHTML = ''; const g1 = el('optgroup'), g2 = el('optgroup'); g1.label = 'Principais'; g2.label = 'Outras'; const pos = new Set(); for (const id of PRINCIPAIS) for (const x of ANIS) if (!pos.has(x.id) && (x.id === id || x.id.split('~')[1] === id)) { pos.add(x.id); g1.append(new Option((NOMES_D[id] || x.nome) + (x.id !== id && ANIS.some(q => q.id === id) ? ' (de ' + (PERS_TODOS.find(p => p.id === x.id.split('~')[0])?.nome || 'outro') + ')' : ''), x.id)); } for (const x of ANIS) if (!pos.has(x.id)) g2.append(new Option(x.nome, x.id)); a.append(g1, g2); if (atual) a.value = atual.id;
}
function dirDesenha() {
 if (!atual) return; const box = $('#d-card'), c = DIR.comp; box.innerHTML = ''; box.hidden = false; if (![...$('#d-ani').options].some(o => o.value === atual.id) || $('#d-ani').options.length !== ANIS.length) dirMenus(); $('#d-ani').value = atual.id;
 $('#d-topo-dir').hidden = !!c; $('#d-desf').disabled = !hist.length; $('#d-comp').hidden = !c; $('#d-pedir').hidden = !!c; for (const e of $$('#d-topo select')) e.disabled = !!c || DIR.trab; $('#d-txt').disabled = $('#d-ok').disabled = DIR.trab;
 $('#d-txt').placeholder = DIR.parte ? 'Diga o que mudar em ' + nomeParte(DIR.parte).toLowerCase() : 'Diga o que você quer mudar. Ex.: deixa ele mais curvado';
 if (c) { box.hidden = true; $('#d-fiz').textContent = 'O que mudou: ' + dirResumo(c.fiz) + '.'; $('#d-sobrou').textContent = c.sobrou.length ? 'Ainda falta: ' + c.sobrou[0].texto + (c.sobrou.length > 1 ? ' (e mais ' + (c.sobrou.length - 1) + ')' : '') + '.' : 'Conferi de novo: não sobrou nada estranho.'; return; }
 if (DIR.trab) { box.append(el('h2', '', 'Um momento'), el('p', '', 'Estou testando jeitos de arrumar sem mudar o estilo do movimento.')); return; }
 if (DIR.mira) { box.append(el('h2', '', DIR.mira === 'olhar' ? 'Olhar para onde?' : 'Levar para onde?'), el('p', '', 'Clique no lugar, direto na cena: um móvel, o corpo ou o chão.'), bot('Cancelar', () => { DIR.mira = null; dirDesenha(); })); return; }
 if (DIR.parte) return dirCartaoParte(box);
 if (DIR.rodando && !DIR.fila) { box.append(el('h2', '', 'Conferindo'), el('p', '', 'Vendo pés, móveis, braços e o que está na mão.')); return; }
 const L = DIR.achados;
 if (DIR.fila != null && L.length) { const i = Math.min(DIR.fila, L.length - 1), a = L[i]; box.append(el('p', 'd-min', (i + 1) + ' de ' + L.length), el('h2', '', a.texto)); const d = el('div', 'd-lin'); d.append(bot('Arrumar esta', () => dirArruma([a]), 'd-sim'), bot(i + 1 < L.length ? 'Próxima' : 'Voltar', () => dirFila(i + 1 < L.length ? i + 1 : null))); box.append(d); return; }
 if (!L.length) { box.append(el('h2', '', 'Nada estranho por aqui'), el('p', '', 'Pés, móveis, braços e mãos conferidos. Para mudar algo, clique numa parte do corpo ou escreva embaixo.')); return; }
 box.append(el('h2', '', L.length === 1 ? 'Achei 1 coisa estranha' : 'Achei ' + L.length + ' coisas estranhas')); const u = el('ul'); L.slice(0, 6).forEach((a, i) => { const li = el('li'); li.append(bot(a.texto, () => dirFila(i), 'd-link')); u.append(li); }); box.append(u);
 const d = el('div', 'd-lin'); d.append(bot(L.length > 1 ? 'Arrumar tudo' : 'Arrumar', () => dirArruma(), 'd-sim')); if (L.length > 1) d.append(bot('Ver uma por uma', () => dirFila(0))); box.append(d);
}
function dirFila(i) { DIR.fila = i; if (i != null) { t = DIR.achados[i].t || 0; tocando = false; botaoTocar(); aplica(); } dirDesenha(); }
function dirResumo(F) { const G = {}, R = []; for (const f of F) { const m = f.match(/^tirei (.+?) (de dentro .+)$/); if (!m) { R.push(f); continue; } if (!G[m[2]]) { G[m[2]] = []; R.push(m[2]); } G[m[2]].push(m[1]); } return R.map(r => G[r] ? 'tirei ' + G[r].join(', ').replace(/, ([^,]*)$/, ' e $1') + ' ' + r : r).join(', '); }
const nomeParte = p => ({ bracoE: 'Braço esquerdo', bracoD: 'Braço direito', pernaE: 'Perna esquerda', pernaD: 'Perna direita', cabeca: 'Cabeça', tronco: 'Costas', corpo: 'Corpo inteiro' })[p];
function dirCartaoParte(box) {
 const p = DIR.parte, membro = /^(braco|perna)/.test(p), h = el('div', 'd-cab'); h.append(el('h2', '', nomeParte(p)), bot('Fechar', () => { DIR.parte = null; dirDesenha(); }, 'd-link')); box.append(h);
 const meu = DIR.achados.filter(a => a.g === p || (p === 'corpo' && a.g === 'tronco')); if (meu.length) box.append(el('p', '', meu[0].texto), bot('Arrumar isso', () => dirArruma(meu), 'd-sim d-todo'));
 const g = el('div', 'd-grade'), bt = (n, m, r) => g.append(bot(n, () => dirMexe(m, r)));
 if (membro) { box.append(el('p', 'd-min', p.startsWith('braco') ? 'Mover a mão' : 'Mover o pé')); for (const [n, k] of [['Mais para cima', 'cima'], ['Mais para baixo', 'baixo'], ['Mais para a frente', 'frente'], ['Mais para trás', 'tras'], ['Para a esquerda dele', 'esq'], ['Para a direita dele', 'dir']]) bt(n, DIRECAO[k].map(x => x * 3)); g.append(bot(p.startsWith('braco') ? 'Abrir o cotovelo' : 'Abrir o joelho', () => dirCotovelo(1)), bot(p.startsWith('braco') ? 'Fechar o cotovelo' : 'Fechar o joelho', () => dirCotovelo(-1))); }
 else if (p === 'corpo') for (const [n, k] of [['Subir', 'cima'], ['Descer', 'baixo'], ['Para a frente', 'frente'], ['Para trás', 'tras'], ['Para a esquerda dele', 'esq'], ['Para a direita dele', 'dir']]) bt(n, DIRECAO[k].map(x => x * 2));
 else { bt(p === 'cabeca' ? 'Abaixar' : 'Curvar para a frente', null, [6, 0, 0]); bt(p === 'cabeca' ? 'Levantar' : 'Endireitar', null, [-6, 0, 0]); bt('Virar para a esquerda dele', null, [0, 6, 0]); bt('Virar para a direita dele', null, [0, -6, 0]); bt('Inclinar para a esquerda', null, [0, 0, 6]); bt('Inclinar para a direita', null, [0, 0, -6]); }
 box.append(g);
 if (membro || p === 'cabeca') box.append(bot(p === 'cabeca' ? 'Olhar para um lugar' : p.startsWith('braco') ? 'Levar a mão até um lugar' : 'Levar o pé até um lugar', () => { DIR.mira = p === 'cabeca' ? 'olhar' : 'mao'; dirDesenha(); }, 'd-todo'));
 if (p.startsWith('braco')) dirCartaoObjeto(box, p.slice(-1));
 const s = el('div', 'd-esc'); for (const [k, n] of [['hora', 'Só nesta hora'], ['toda', 'No movimento todo']]) { const b = bot(n, () => { DIR.escopo = k; dirDesenha(); }, DIR.escopo === k ? 'at' : ''); b.setAttribute('aria-pressed', DIR.escopo === k); s.append(b); } box.append(s);
}
function dirCartaoObjeto(box, l) {
 if (!MAO.lista) return; const st = ec(), o = st.obj && (st.obj.lado || 'D') === l ? st.obj : null, d = el('div', 'd-obj'), s = el('select'); s.id = 'd-objeto'; s.setAttribute('aria-label', 'Objeto nesta mão'); s.add(new Option('Nada nesta mão', '')); for (const x of MAO.lista) s.add(new Option(x.nome + ' na mão', x.id, false, o?.id === x.id));
 s.onchange = () => muda(() => { const q = ec(); if (!s.value) { delete q.obj; return; } const v = q.obj; poeNaMao(q, s.value, l, s.value === 'celular' ? cenaDe().alvo : null); if (v?.ini != null) q.obj.ini = v.ini; }, ''); d.append(s);
 if (o) d.append(bot(o.ini != null ? 'Mostrar desde o começo' : 'Aparece a partir daqui', () => muda(() => { const q = ec().obj; if (q.ini != null) delete q.ini; else q.ini = +Math.min(tVisto(), dur()).toFixed(2); }, '')), bot(o.fim != null ? 'Mostrar até o fim' : 'Some a partir daqui', () => muda(() => { const q = ec().obj; if (q.fim != null) delete q.fim; else q.fim = +Math.min(tVisto(), dur()).toFixed(2); }, '')));
 box.append(d);
}
// ---------- ligação com o resto do editor ----------
let dirT = null;
function dirAgenda() { if (!dirOn() || !atual || DIR.comp) return; dirGuarda(); clearTimeout(dirT); dirT = setTimeout(dirConfere, 450); if (!DIR.trab) dirDesenha(); }
async function dirConfere() {
 if (!dirOn() || !ED.pronto || DIR.comp || DIR.trab) return; const ch = atual.id + JSON.stringify(ec()) + (objAtual || ''); if (ch === DIR.chave) return;
 const v = ++DIR.ver; DIR.rodando = true; dirDesenha(); let L = null;
 try { await maosLista(); L = await dirAnalisa(copia(ec()), () => v === DIR.ver && !DIR.trab && !DIR.comp); } catch (e) { console.error(e); }
 if (v !== DIR.ver) return; DIR.rodando = false; if (L) { DIR.achados = L; DIR.chave = ch; } dirDesenha();
}
async function dirAbriu() { // ao trocar de animação, mostra o móvel dela
 if (!dirOn()) return; DIR.ver++; DIR.parte = DIR.mira = null; DIR.fila = null; DIR.achados = []; DIR.rodando = true; DIR.chave = ''; if (DIR.comp) dirFimComp(false);
 try { await listaObj(); await mostraObj(cenaDe().obj || null); } catch (e) { console.warn(e); } dirVista(); dirAgenda();
}
function dirVista() { dirVista0(); if (DIR.comp) camLivre.position.sub(ctlLivre.target).multiplyScalar(1.2).add(ctlLivre.target); }
function dirVista0() { const c = centroCaio(), mv = cenaDe().obj, k = mv ? 1 : 1.12, p = !mv ? [2.1, 1.7, 3.3] : SENTA(mv) ? [3.2, 1.5, 2] : [2.7, 1.9, -2.3]; ctlLivre.target.set(c.x - (DIR.comp ? 0 : 0.25), 0.9, c.z + (mv ? 0.15 : 0.1)); camLivre.position.set(c.x + p[0] * k, p[1], c.z + p[2] * k); }
function dirModo(liga) { document.body.classList.toggle('diretor', liga); if (liga) { if (modoSeq) saiSeq(); modo('anim'); palco2.hidden = true; duas = false; verFant = false; parteSel = null; DIR.chave = ''; dirAbriu(); } else { if (DIR.comp) dirFimComp(false); DIR.parte = null; $('#d-anel').hidden = true; } $('#vistas').classList.toggle('uma', !duas); tamanho(); }
$('#d-pers').onchange = async e => { const v = e.target.value; clearTimeout(dirS); try { if (db && snap() !== salvoJson) await salvar(); else await dirSalvando; } catch { } location.hash = v; location.reload(); };
$('#d-ani').onchange = e => escolhe(e.target.value).catch(falha);
$('#d-play').onclick = () => { tocando = !tocando; botaoTocar(); if (tocando) DIR.fila = null; };
$('#d-barra').oninput = e => { tocando = false; botaoTocar(); t = +e.target.value / 1000 * dur(); aplica(); };
$('#d-desf').onclick = desfazer; $('#d-fino').onclick = () => dirModo(false); $('#bt-diretor').onclick = () => dirModo(true);
const VAGA_JOGO = { typing: 'typing', drinking: 'drink_pe', talking_on_a_cell_phone: 'celular_pe', talking_on_a_cell_phone_1: 'celular_pe', talking_on_phone: 'celular_pe', sending_fax: 'xerox', using_a_fax_machine: 'xerox', using_a_filing_cabinet: 'procurar', searching_files_high: 'procurar', looking_through_files_low: 'procurar', walking: 'walk', maquina: 'botao', stand_to_sit: 'sit', sit_to_stand: 'rise' };
$('#d-gostei').onclick = async () => { // aprova e já marca em "Mandar para o jogo", quando o jogo tem lugar para esse movimento
 const vaga = VAGA_JOGO[atual.clip || atual.id], tem = vaga && (!PERS.slots || PERS.slots.includes(vaga));
 muda(() => { const q = new Date().toISOString(); ec().aprovado = q; if (tem) { const J = (estado.jogo ||= {}); for (const [k, v] of Object.entries(J)) if (v.clip === atual.id) delete J[k]; J[vaga] = { clip: atual.id, quando: q }; } }, '');
 await dirSalva(); aviso('Anotado: "' + (NOMES_D[atual.id] || atual.nome) + '" aprovada. Ela entra no jogo numa próxima versão.', 5000);
};
$('#d-ok').onclick = () => { const x = $('#d-txt'); dirPede(x.value).then(() => { if (DIR.comp) x.value = ''; }); };
$('#d-txt').onkeydown = e => { e.stopPropagation(); if (e.key === 'Enter') $('#d-ok').click(); };
$('#d-volta').onclick = () => dirFimComp(false); $('#d-bom').onclick = () => dirFimComp(true); $('#d-quase').onclick = () => { dirFimComp(true); tocando = false; botaoTocar(); aviso('Ficou como no depois. Clique na parte que falta ou escreva o que mudar.', 4500); };
(async () => { try { DIR.sample = window.claude && window.claude.use ? await window.claude.use('sample') : null; } catch { DIR.sample = null; } })();
Object.assign(window.EDT ||= {}, { DIR, corpo, naCab, faltaAlvo, topoObj, pertoObj, palma, dirAnalisa, dirArruma, dirExecuta, dirFimComp, dirMexe, dirCotovelo, dirMirou, ec, copia, dirSoma, dirLeva, pose, dirConfere });
