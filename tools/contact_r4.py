import sys,glob,os
from PIL import Image,ImageDraw
out=sys.argv[1]; files=sys.argv[2:]
W=380; ims=[]
for f in files:
    im=Image.open(f).convert("RGB"); im.thumbnail((W,W*2)); ims.append((os.path.basename(f),im))
H=max(i.height for _,i in ims)+24; cols=min(5,len(ims)); rows=(len(ims)+cols-1)//cols
S=Image.new("RGB",(cols*W,rows*H),"white"); d=ImageDraw.Draw(S)
for k,(n,i) in enumerate(ims):
    x=(k%cols)*W; y=(k//cols)*H; S.paste(i,(x,y+24)); d.text((x+4,y+4),n,fill="black")
S.save(out,quality=85); print(out)
