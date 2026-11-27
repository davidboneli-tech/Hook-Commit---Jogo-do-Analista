import re,sys,base64,os
S,src,dst=sys.argv[1:4]; npcs=sys.argv[4:]
mods=open(S+'/mods/game__npc-models.mjs',encoding='utf-8').read()
h=open(src,encoding='utf-8').read(); n0=len(h)
for npc in npcs:
    od=f'{S}/out_{npc}'
    keys=dict(re.findall(r'"/game/npcs/'+npc+r'/([^"]+)":\("data:[^;]+;base64,"\+hcDado\("([0-9a-f]+)"\)\)',mods))
    for f in sorted(os.listdir(od)):
        if f=='relatorio.json':continue
        k=keys[f]; tag=f'id="hcd-{k}">'; i=h.index(tag)+len(tag); j=h.index('</script>',i)
        new=base64.b64encode(open(f'{od}/{f}','rb').read()).decode()
        h=h[:i]+new+h[j:]; print(npc,f,k,(j-i)//1024,'->',len(new)//1024,'KB')
open(dst,'w',encoding='utf-8',newline='').write(h); print('size',n0,'->',len(h))
