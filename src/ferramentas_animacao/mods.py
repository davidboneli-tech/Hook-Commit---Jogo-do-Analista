import re,sys,os,base64,json
s=open(sys.argv[1],encoding='utf-8').read()
out=sys.argv[2]; os.makedirs(out,exist_ok=True)
for name,uri in re.findall(r'"([^"]+\.m?js)":"data:text/javascript;base64,([A-Za-z0-9+/=]+)"',s):
    code=base64.b64decode(uri).decode('utf-8')
    fn=os.path.join(out,name.replace('/','__'))
    open(fn,'w',encoding='utf-8').write(code)
    print(len(code),name)
