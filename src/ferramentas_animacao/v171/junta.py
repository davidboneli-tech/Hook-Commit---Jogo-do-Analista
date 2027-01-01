import sys
from PIL import Image
L=[Image.open(f) for f in sys.argv[2:]];w=sum(i.width for i in L);h=max(i.height for i in L);F=Image.new('RGB',(w,h))
x=0
for i in L:F.paste(i,(x,0));x+=i.width
F.thumbnail((1900,1500));F.save(sys.argv[1],quality=88)
