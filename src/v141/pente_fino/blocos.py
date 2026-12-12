import re,sys,os
t=open('hc/fora.txt',encoding='utf-8').read()
rx=re.compile(r'<(script|style)([^>]*)>(.*?)</\1>',re.S)
os.makedirs('hc/fora',exist_ok=True)
tot=0
for i,m in enumerate(rx.finditer(t)):
    body=m.group(3); n=len(body.encode()); tot+=n
    fn='hc/fora/b%03d_%s.txt'%(i,m.group(1)); open(fn,'w',encoding='utf-8').write(body)
    print('%3d %-6s %8d KB at %9d attrs=%s | %s'%(i,m.group(1),n//1024,m.start(),m.group(2)[:70].strip(),body[:90].replace('\n',' ')))
print('total em blocos',tot//1024,'KB de',len(t.encode())//1024)
