"""Assa um movimento SEM CORPO (ex.: Gestures Pack) aplicado ao corpo de outro FBX do mesmo personagem.
uso: blender -b -P bake_rt.py -- skin.fbx anim.fbx saida.bin [fps]
Grava os vértices avaliados de cada quadro em (x, z, -y) — mesmo formato do bake.py."""
import bpy, sys, struct, json
import numpy as np
argv = sys.argv[sys.argv.index('--') + 1:]
skin, anim, out = argv[0], argv[1], argv[2]; fps = float(argv[3]) if len(argv) > 3 else 30
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=skin)
sc = bpy.context.scene
arm = [o for o in sc.objects if o.type == 'ARMATURE'][0]
meshes = [o for o in sc.objects if o.type == 'MESH']
antes = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=anim)
novos = [o for o in bpy.data.objects if o not in antes]
arm2 = [o for o in novos if o.type == 'ARMATURE'][0]
act = arm2.animation_data.action
# retarget: cada osso do corpo copia a ROTAÇÃO GLOBAL do osso de mesmo nome do movimento; o quadril copia também a posição
def base(n): return n.split(':', 1)[-1]
outros = {base(b.name): b.name for b in arm2.data.bones}
for pb in arm.pose.bones:
    alvo = outros.get(base(pb.name))
    if not alvo: continue
    c = pb.constraints.new('COPY_ROTATION'); c.target = arm2; c.subtarget = alvo; c.target_space = 'WORLD'; c.owner_space = 'WORLD'
    if base(pb.name) == 'Hips':
        c2 = pb.constraints.new('COPY_LOCATION'); c2.target = arm2; c2.subtarget = alvo; c2.target_space = 'WORLD'; c2.owner_space = 'WORLD'
f0, f1 = act.frame_range; srcfps = sc.render.fps / sc.render.fps_base
sc.frame_start = int(f0); dur = (f1 - f0) / srcfps; n = int(round(dur * fps)) + 1
with open(out, 'wb') as fh:
    for i in range(n):
        fr = f0 + i / fps * srcfps; sc.frame_set(int(fr), subframe=fr - int(fr)); dg = bpy.context.evaluated_depsgraph_get()
        for m in meshes:
            e = m.evaluated_get(dg); me = e.to_mesh(); M = np.array(m.matrix_world)
            co = np.empty(len(me.vertices) * 3, dtype=np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
            p = co @ M[:3, :3].T + M[:3, 3]
            fh.write(np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1).astype('<f4').tobytes())
            e.to_mesh_clear()
json.dump({'meshes': [(m.name, len(m.data.vertices)) for m in meshes], 'frames': [f0, f1], 'srcfps': srcfps, 'count': n, 'dur': dur}, open(out + '.json', 'w'))
print('BAKE_RT', n, dur)
