import re,sys,json,base64,gzip,array
mods=open(sys.argv[1],encoding='utf-8').read(); html=open(sys.argv[2],encoding='utf-8').read()
npc=sys.argv[3]; out=sys.argv[4]
m=dict(re.findall(r'"/game/npcs/'+npc+r'/([^"]+)":\("data:[^;]+;base64,"\+hcDado\("([0-9a-f]+)"\)\)',mods))
m.update(re.findall(r'"/game/npcs/'+npc+r'/([^"]+)":\["[^"]+","([0-9a-f]+)"\]',mods))   # formato novo (hcFilesSrc)
print(sorted(m))
import os; os.makedirs(out,exist_ok=True)
for f,k in m.items():
    b=re.search(r'id="hcd-'+k+r'">([^<]*)<',html).group(1); raw=base64.b64decode(b)
    open(os.path.join(out,f),'wb').write(raw)
