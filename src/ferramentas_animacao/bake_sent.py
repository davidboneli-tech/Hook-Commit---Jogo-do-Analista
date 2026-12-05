"""Gesto SENTADO: o corpo fica parado na pose de digitar (da cintura para baixo e a base), e da cintura para cima faz o gesto
(Gestures Pack), entrando e saindo devagar da pose de digitar. 05/12/2026, pedido do David: "quem está sentado também gesticula".
uso: blender -b -P bake_sent.py -- typing.fbx gesto.fbx saida.bin [fps] [segundo_da_pose] [rampa_s]
Grava os vértices de cada quadro em (x, z, -y), mesmo formato do bake.py / bake_rt.py."""
import bpy, sys, json
import numpy as np
argv = sys.argv[sys.argv.index('--') + 1:]
skin, anim, out = argv[0], argv[1], argv[2]
fps = float(argv[3]) if len(argv) > 3 else 30
seg = float(argv[4]) if len(argv) > 4 else 6.0
rampa = float(argv[5]) if len(argv) > 5 else 0.35
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=skin)
sc = bpy.context.scene
arm = [o for o in sc.objects if o.type == 'ARMATURE'][0]
meshes = [o for o in sc.objects if o.type == 'MESH']
srcfps = sc.render.fps / sc.render.fps_base
# 1. congela a pose de digitar no segundo escolhido
act0 = arm.animation_data.action
a0, a1 = act0.frame_range
sc.frame_set(int(min(a1, a0 + seg * srcfps)))
pose = {pb.name: pb.matrix_basis.copy() for pb in arm.pose.bones}
arm.animation_data.action = None
for pb in arm.pose.bones: pb.matrix_basis = pose[pb.name]
# 2. o gesto
antes = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=anim)
arm2 = [o for o in bpy.data.objects if o not in antes and o.type == 'ARMATURE'][0]
act = arm2.animation_data.action
f0, f1 = act.frame_range
def base(n): return n.split(':', 1)[-1]
CIMA = ('Spine', 'Neck', 'Head', 'Shoulder', 'Arm', 'Hand')   # Spine, Spine1, Spine2, pescoço, cabeça, ombros, braços, mãos e dedos
outros = {base(b.name): b.name for b in arm2.data.bones}
r = rampa * srcfps
for pb in arm.pose.bones:
    b = base(pb.name)
    if not any(k in b for k in CIMA) or b not in outros: continue
    c = pb.constraints.new('COPY_ROTATION'); c.target = arm2; c.subtarget = outros[b]
    c.target_space = 'LOCAL'; c.owner_space = 'LOCAL'   # o mesmo giro em relação ao osso pai: o tronco sentado continua sentado
    for f, v in ((f0, 0.0), (f0 + r, 1.0), (f1 - r, 1.0), (f1, 0.0)):
        c.influence = v; c.keyframe_insert('influence', frame=f)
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
json.dump({'meshes': [(m.name, len(m.data.vertices)) for m in meshes], 'frames': [f0, f1], 'srcfps': srcfps, 'count': n, 'dur': dur, 'seg': seg}, open(out + '.json', 'w'))
print('BAKE_SENT', n, dur)
