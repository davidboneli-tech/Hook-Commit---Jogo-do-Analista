import re,sys,os,base64,collections
p=sys.argv[1]; out=sys.argv[2]
os.makedirs(out,exist_ok=True)
d=open(p,'r',encoding='utf-8').read()
tags=list(re.finditer(r'<script([^>]*)>(.*?)</script>',d,re.S))
print('scripts',len(tags),'total',len(d))
types=collections.Counter()
big=[]
for i,m in enumerate(tags):
    a=m.group(1); body=m.group(2)
    t=re.search(r'type="([^"]*)"',a); t=t.group(1) if t else 'js'
    idm=re.search(r'id="([^"]*)"',a); idv=idm.group(1) if idm else ''
    types[t]+=1
    if t!='application/octet-stream':
        fn=os.path.join(out,f'script_{i:03d}_{t.replace("/","_")}_{idv}.txt')
        open(fn,'w',encoding='utf-8').write(body)
        print('CODE',i,t,idv,len(body))
    big.append((len(body),idv))
print(types)
big.sort(reverse=True)
for b in big[:15]: print(b)
# non-script remainder
rest=re.sub(r'<script[^>]*>.*?</script>','<SCRIPT/>',d,flags=re.S)
open(os.path.join(out,'rest.html'),'w',encoding='utf-8').write(rest)
print('rest',len(rest))
