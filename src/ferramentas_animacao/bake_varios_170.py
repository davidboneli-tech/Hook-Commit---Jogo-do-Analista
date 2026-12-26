"""Assa VÁRIOS movimentos no mesmo corpo, num Blender só (bake_rt.py feito em lote). 26/12/2026.
uso: blender -b -P bake_varios_170.py -- skin.fbx uv.bin saida.bin=anim.fbx [saida2.bin=anim2.fbx ...]
Grava também o UV por canto (mesmo formato do uvdump.py). Vértices em (x, z, -y), 30 fps."""
import bpy, sys, json, struct
import numpy as np
argv = sys.argv[sys.argv.index('--') + 1:]
skin, uvout, pares = argv[0], argv[1], [a.split('=', 1) for a in argv[2:]]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=skin)
sc = bpy.context.scene; fps = 30
arm = [o for o in sc.objects if o.type == 'ARMATURE'][0]
meshes = [o for o in sc.objects if o.type == 'MESH']
me = meshes[0].data; uv = me.uv_layers.active.data
with open(uvout, 'wb') as f:
    for l in me.loops: f.write(struct.pack('<i2f', l.vertex_index, uv[l.index].uv.x, uv[l.index].uv.y))
import re
base = lambda n: re.sub(r'^mixamorig\d*:?', '', n.split(':', 1)[-1])   # alguns arquivos vêm como mixamorigHips, sem os dois-pontos
for out, anim in pares:
    antes = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=anim)
    novos = [o for o in bpy.data.objects if o not in antes]
    arm2 = [o for o in novos if o.type == 'ARMATURE'][0]
    act = arm2.animation_data.action
    outros = {base(b.name): b.name for b in arm2.data.bones}; cs = []
    for pb in arm.pose.bones:
        alvo = outros.get(base(pb.name))
        if not alvo: continue
        for tipo in ['COPY_ROTATION'] + (['COPY_LOCATION'] if base(pb.name) == 'Hips' else []):
            c = pb.constraints.new(tipo); c.target = arm2; c.subtarget = alvo; c.target_space = c.owner_space = 'WORLD'; cs.append((pb, c))
    assert len(cs) > 20, ('ossos não casaram', anim, len(cs))
    f0, f1 = act.frame_range; srcfps = sc.render.fps / sc.render.fps_base; dur = (f1 - f0) / srcfps; n = int(round(dur * fps)) + 1
    with open(out, 'wb') as fh:
        for i in range(n):
            fr = f0 + i / fps * srcfps; sc.frame_set(int(fr), subframe=fr - int(fr)); dg = bpy.context.evaluated_depsgraph_get()
            for m in meshes:
                e = m.evaluated_get(dg); mm = e.to_mesh(); M = np.array(m.matrix_world)
                co = np.empty(len(mm.vertices) * 3, dtype=np.float32); mm.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
                p = co @ M[:3, :3].T + M[:3, 3]
                fh.write(np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1).astype('<f4').tobytes()); e.to_mesh_clear()
    json.dump({'meshes': [(m.name, len(m.data.vertices)) for m in meshes], 'frames': [f0, f1], 'srcfps': srcfps, 'count': n, 'dur': dur}, open(out + '.json', 'w'))
    for pb, c in cs: pb.constraints.remove(c)
    for o in novos: bpy.data.objects.remove(o, do_unlink=True)
    print('BAKE', out, n, round(dur, 2), flush=True)
