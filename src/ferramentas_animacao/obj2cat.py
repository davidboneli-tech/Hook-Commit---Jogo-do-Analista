"""Converte um modelo (GLB/FBX) para o formato do catálogo do editor.
uso: blender -b -P obj2cat.py -- entrada saida_dir medida valor
medida: largura | altura | maior  (valor em metros; escala uniforme)
Saída: mesh.bin (float32 x,y,z,r,g,b por vértice, sem índice), uv_<k>.bin (float32 u,v,sombra), tex_<k>.png, meta.json"""
import bpy, sys, os, json, struct, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
src, out, medida, valor = a[0], a[1], a[2], float(a[3])
os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
if src.lower().endswith(('.glb', '.gltf')): bpy.ops.import_scene.gltf(filepath=src)
else: bpy.ops.import_scene.fbx(filepath=src)
dg = bpy.context.evaluated_depsgraph_get()
L = Vector((0.35, 1.0, 0.55)).normalized()   # luz (coordenadas do jogo, y para cima)
def material_info(mat):
    cor, img = (0.8, 0.8, 0.8), None
    if mat and mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == 'BSDF_PRINCIPLED':
                c = n.inputs['Base Color'].default_value; cor = (c[0], c[1], c[2])
                for l in n.inputs['Base Color'].links:
                    if l.from_node.type == 'TEX_IMAGE' and l.from_node.image: img = l.from_node.image
            if n.type == 'TEX_IMAGE' and n.image and img is None: img = n.image
    elif mat: cor = tuple(mat.diffuse_color[:3])
    return cor, img
tris = []   # (img_name|None, [(x,y,z)]*3, [(u,v)]*3, cor)
for o in [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.name not in os.environ.get('HC_EXCLUIR', '').split(',')]:
    e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); mw = o.matrix_world
    uvl = me.uv_layers.active.data if me.uv_layers.active else None
    for t in me.loop_triangles:
        mat = o.material_slots[t.material_index].material if o.material_slots else None
        cor, img = material_info(mat)
        ps = [mw @ me.vertices[me.loops[li].vertex_index].co for li in t.loops]
        ps = [(p.x, p.z, -p.y) for p in ps]
        uvs = [(uvl[li].uv.x, uvl[li].uv.y) for li in t.loops] if uvl else [(0, 0)] * 3
        tris.append((img.name if img else None, ps, uvs, cor))
    e.to_mesh_clear()
xs = [p[0] for t in tris for p in t[1]]; ys = [p[1] for t in tris for p in t[1]]; zs = [p[2] for t in tris for p in t[1]]
w, h, d = max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)
s = valor / {'largura': max(w, d), 'altura': h, 'maior': max(w, h, d)}[medida]
cx, cz, y0 = (max(xs) + min(xs)) / 2, (max(zs) + min(zs)) / 2, min(ys)
def tr(p): return ((p[0] - cx) * s, (p[1] - y0) * s, (p[2] - cz) * s)
grupos = {}
for t in tris: grupos.setdefault(t[0], []).append(t)
ordem = [None] + sorted(k for k in grupos if k)
mesh = open(os.path.join(out, 'mesh.bin'), 'wb'); ranges = []; nv = 0; k = 0
for g in ordem:
    if g not in grupos: continue
    if g: uvf = open(os.path.join(out, 'uv_%d.bin' % k), 'wb'); first = nv
    for _, ps, uvs, cor in grupos[g]:
        P = [Vector(tr(p)) for p in ps]; n = (P[1] - P[0]).cross(P[2] - P[0])
        n = n.normalized() if n.length > 1e-12 else Vector((0, 1, 0))
        sh = 0.62 + 0.38 * max(0.0, n.dot(L))
        for p, uv in zip(P, uvs):
            c = (1, 1, 1) if g else cor
            mesh.write(struct.pack('<6f', p.x, p.y, p.z, *(min(1, x * (1 if g else sh)) for x in c)))
            if g: uvf.write(struct.pack('<3f', uv[0], uv[1], sh))
            nv += 1
    if g:
        uvf.close(); img = bpy.data.images[g]
        img.filepath_raw = os.path.join(out, 'tex_%d.png' % k); img.file_format = 'PNG'; img.save()
        ranges.append({'first': first, 'count': nv - first, 'tex': 'tex_%d.png' % k, 'uv': 'uv_%d.bin' % k, 'px': list(img.size)}); k += 1
mesh.close()
json.dump({'size': [round(w * s, 4), round(h * s, 4), round(d * s, 4)], 'vertices': nv, 'ranges': ranges, 'escala': s}, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
print('OBJ', json.dumps({'size': [w * s, h * s, d * s], 'vertices': nv, 'ranges': len(ranges)}))
