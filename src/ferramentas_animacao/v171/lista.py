import json
db={}
for l in open('banco.jsonl',encoding='utf-8'):
    if l.startswith('{'):
        x=json.loads(l)
        if 'id' in x:db[x['id']]=x['data']
L={}
for i,d in db.items():
    j={k:v['clip'] for k,v in d['jogo'].items()};c=d['clips']
    if i.startswith('jogador'):
        s=[(k,j.get(k)) for k in ('typing','drink_pe','xerox','sit','rise')]
        s[0]=('typing','typing');s+=[('procurar','looking_through_files_low'),('maquina1','maquina'),('pegar','pegar'),('fica','sitting_idle')]
        if j.get('walk'):s.append(('walk',j['walk']))
        assert all(b for a,b in s),(i,s)
        for n in ('','_pleno','_senior'):L[i+n]=s
    else:
        s=list(j.items());s=[x for x in s if x[0] not in('sit','rise')]
        for a,b in (('cad_senta','stand_to_sit'),('cad_levanta','sit_to_stand')):
            if b in c and i!='lourdes':s.append((a,b))
        s+=[('maquina1','maquina' if i=='caio' else 'caio~maquina'),('pegar',next(k for k in c if k.endswith('~pegar')))]
        if i=='arnaldo':s.append(('fala','sitting_talking'))
        L[i]=s
