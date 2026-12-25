import sys
from PIL import Image,ImageEnhance
import numpy as np
W='/home/user/Nikita-Weds-Mayank/art/'
i=Image.open(sys.argv[1]).convert('RGB'); w,h=i.size
a=np.asarray(i).astype(float); y=np.linspace(0,.84,h)[:,None]
# a warm evening sky in place of the hard blue one, only where it is sky
sky=np.clip((a[...,2]-a[...,0]-25)/50,0,1)*np.clip((.33-y)/.06,0,1)
from scipy.ndimage import gaussian_filter
sky=gaussian_filter(sky,1.2)[...,None]
t=np.clip(y/.3,0,1)[...,None]; tint=np.array([247,214,190])*(1-t)+np.array([252,226,186])*t
l=a.mean(2,keepdims=True); l=l/ (l[:int(h*.14)].mean()+1e-6)
a=a*(1-sky)+tint*np.clip(.9+.1*l,.85,1.03)*sky
a=a*np.array([1.05,1.0,.93]); i=Image.fromarray(a.clip(0,255).astype(np.uint8))
p=i.crop((0,int(h*.036),w,h)); p=p.resize((1290,int(1290*p.height/p.width)),Image.LANCZOS); p.save(W+'fort.webp',quality=82,method=6)
q=i.crop((int(w*.043),int(h*.071),int(w*.957),int(h*.548))); q=q.resize((1290,int(1290*q.height/q.width)),Image.LANCZOS); q.save(W+'fort-wide.webp',quality=80,method=6)
import os; print(p.size,q.size,os.path.getsize(W+'fort.webp'),os.path.getsize(W+'fort-wide.webp'))
V=Image.new('RGB',(1900,1000)); V.paste(p.resize((900,900*p.height//p.width)),(0,0)); V.paste(q.resize((980,980*q.height//q.width)),(910,0)); V.save('v.png')
