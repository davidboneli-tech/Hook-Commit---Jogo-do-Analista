import bpy,sys,struct,json
import numpy as np
argv=sys.argv[sys.argv.index('--')+1:]; fbx,out=argv[0],argv[1]; fps=float(argv[2]) if len(argv)>2 else 10
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
sc=bpy.context.scene
meshes=[o for o in sc.objects if o.type=='MESH']
arm=[o for o in sc.objects if o.type=='ARMATURE']
act=arm[0].animation_data.action if arm and arm[0].animation_data else None
f0,f1=(act.frame_range if act else (1,1)); srcfps=sc.render.fps/sc.render.fps_base
info={'meshes':[(m.name,len(m.data.vertices)) for m in meshes],'frames':[f0,f1],'srcfps':srcfps}
dur=(f1-f0)/srcfps; n=int(round(dur*fps))+1; info['count']=n; info['dur']=dur
dg=bpy.context.evaluated_depsgraph_get()
with open(out,'wb') as fh:
  for i in range(n):
    fr=f0+i/fps*srcfps; sc.frame_set(int(fr),subframe=fr-int(fr)); dg=bpy.context.evaluated_depsgraph_get()
    for m in meshes:
      e=m.evaluated_get(dg); me=e.to_mesh(); M=np.array(m.matrix_world)
      co=np.empty(len(me.vertices)*3,dtype=np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
      p=co@M[:3,:3].T+M[:3,3]; fh.write(np.stack([p[:,0],p[:,2],-p[:,1]],1).astype('<f4').tobytes())   # Blender Z-up -> Y-up
      e.to_mesh_clear()
json.dump(info,open(out+'.json','w'))
print('BAKE',json.dumps(info))
