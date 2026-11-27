import bpy,sys,struct
argv=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=argv[0])
m=[o for o in bpy.context.scene.objects if o.type=='MESH'][0]; me=m.data; uv=me.uv_layers.active.data
with open(argv[1],'wb') as f:
  for l in me.loops: f.write(struct.pack('<i2f',l.vertex_index,uv[l.index].uv.x,uv[l.index].uv.y))
print('UV',len(me.loops))
