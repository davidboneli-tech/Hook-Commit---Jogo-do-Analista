import json,numpy as np
from conv import Pessoa
P=json.load(open('postos.json',encoding='utf-8'));Q={'Helena':'helena','Marcos':'marcos','Patrícia':'patricia','Renata':'renata','Sérgio':'sergio','Arnaldo':'arnaldo','Eduardo':'eduardo','Roberto':'roberto','Diego':'diego','Tereza':'tereza','Secretária':'lucia','Apoio 1':'caio','Apoio 2':'bianca','Recepcionista':'camila'}
A={'Marcos':[.06,.10],'Patrícia':[.06,.03],'Sérgio':[.02,.10],'Recepcionista':[.06,0],'Arnaldo':[.06,.06],'Eduardo':[.06,0],'Roberto':[.04,0],'Tereza':[.06,.03],'Secretária':[.06,0],'Apoio 1':[.11,.13],'Apoio 2':[0,.03]}
for n,i in Q.items():
    s=Pessoa(i);x=s.bk('typing')
    if not x:print(n,'sem typing');continue
    b,j=x;H=np.array(j['H']).mean(0);h=np.array(j['H'][0]);ix=np.argsort(((b[0]-h[:3])**2).sum(1))[:60];hipO=s.jogo('typing').mean(0)[ix].mean(0);hipN=b.mean(0)[ix].mean(0)
    f,p,L=P[n];mo=[q for q in L if 'mouse_' in q[0]];ca=[q for q in L if 'cadeira' in q[0]]
    mz=(mo[0][5]+mo[0][8])/2 if mo else None;cz=(ca[0][5]+ca[0][8])/2 if ca else None
    wy=(H[7]+H[10])/2;wz=(H[8]+H[11])/2;sobe=wy-.014-p.get('y',0)-(wy-hipN[1]+hipO[1])
    print(f"{n:14} punho y {wy:.3f} (D {H[7]:.3f} E {H[10]:.3f}) dist quadril-punho {wz-hipN[2]:.3f} | mouse z {mz} cadeira z {cz} | sobe {sobe:.3f} era {A.get(n,[0,0])} | quadril velho z {hipO[2]:.3f} mundo {hipO[2]-A.get(n,[0,0])[1]:.3f} | se punho=mouse-.10: quadril z {None if mz is None else round(mz-.10-(wz-hipN[2]),3)} | quadril mundo y {hipO[1]+sobe+p.get('y',0):.3f}")
