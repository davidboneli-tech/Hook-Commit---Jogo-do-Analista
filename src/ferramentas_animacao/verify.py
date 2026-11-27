import re,sys,base64,gzip,json
S,html=sys.argv[1:3]
mods=open(S+'/mods/game__npc-models.mjs',encoding='utf-8').read(); h=open(html,encoding='utf-8').read()
def blk(k): return base64.b64decode(re.search(r'id="hcd-'+k+r'">([^<]*)<',h).group(1))
for npc in sys.argv[3:]:
    keys=dict(re.findall(r'"/game/npcs/'+npc+r'/([^"]+)":\("data:[^;]+;base64,"\+hcDado\("([0-9a-f]+)"\)\)',mods))
    meta=json.loads(blk(keys['model.json'])); st=meta['vertices']*3; ok=0
    for cid,c in meta['clips'].items():
        raw=gzip.decompress(blk(keys[c['file']])); n=len(raw)//2
        assert n==c['count']*st,(npc,cid); assert len(c['heads'])==c['count']*3 and len(c['hands'])==c['count']*3,(npc,cid)
        if 'maoE' in c: assert len(c['maoE'])==c['count']*3
        assert c['duration']*c['fps']<=c['count']-1+1e-6,(npc,cid,c['duration'],c['count']); ok+=1
    print(npc,'OK',ok,'clipes')
