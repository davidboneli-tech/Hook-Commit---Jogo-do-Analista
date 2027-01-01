"""O osso LeftHandIndex1 do Caio veio do Mixamo rodado 108 graus em relação ao dos outros 20. Movimento de outra pessoa nele (e o dele nos outros)
deixava os dedos da mão esquerda virados de lado. Põe no editor a conversão, feita ao abrir cada clipe. Uso: python dedos_do_caio.py index.html saida.html"""
import sys
E, S = sys.argv[1:3]; h = open(E, encoding='utf-8', newline='').read()
def troca(a, b):
    global h
    assert h.count(a) == 1, a; h = h.replace(a, b)
troca("if (a.de) retarget(c, a.de); clipes[a.id] = c;", "if (a.de) retarget(c, a.de); dedosDoCaio(c); clipes[a.id] = c;")
troca("function addEmprestadas(L) {", """// o osso dos dedos da mão esquerda do Caio nasceu rodado: converte o que vem dos outros para ele e o que vai dele para os outros
const ROLO_CAIO = new THREE.Quaternion(0.12585, 0.78202, -0.16768, 0.58693);
function dedosDoCaio(c) {
 const T = n => c.tracks.find(t => t.name.endsWith('LeftHandIndex' + n + '.quaternion')), a = T(1); if (!a) return;
 const q = new THREE.Quaternion(), C = ROLO_CAIO.clone().normalize(), I = C.clone().invert(); let r = 0, s = 0;
 for (let i = 0; i < a.values.length; i += 4) { q.fromArray(a.values, i); r += Math.abs(q.dot(C)); s += Math.abs(q.w); }
 const quer = PERS.id === 'caio'; if ((r > s) === quer) return;
 const [A, B] = quer ? [I, C] : [C, I];
 for (const n of [1, 2, 3]) { const t = T(n); if (t) for (let i = 0; i < t.values.length; i += 4) { q.fromArray(t.values, i).multiply(B); if (n > 1) q.premultiply(A); q.normalize().toArray(t.values, i); } }
}
function addEmprestadas(L) {""")
open(S, 'w', encoding='utf-8', newline='').write(h)
