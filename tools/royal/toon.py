"""The whole of Mehrangarh as a light cartoon: flat clean colours, fine ink lines. argv: photo out"""
import cv2,numpy as np,sys,os
from PIL import Image
p=cv2.imread(sys.argv[1]); H0,W0=p.shape[:2]
c=p[int(.10*H0):int(.50*H0),int(.366*W0):int(.768*W0)]; W=2000
print('fort crop',c.shape); c=cv2.resize(c,(W,round(W*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA if c.shape[1]>W else cv2.INTER_LANCZOS4); H=c.shape[0]
hs=cv2.cvtColor(cv2.GaussianBlur(c,(0,0),1.5),cv2.COLOR_BGR2HSV).astype(int)
sky=((hs[...,0]>90)&(hs[...,0]<127)&(hs[...,1]>60)&(np.arange(H)[:,None]<H*.60)).astype(np.uint8)
sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,lab,_,_=cv2.connectedComponentsWithStats(sky)
sky=np.isin(lab,list(set(np.unique(lab[2]))-{0})).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(1-sky); solid=(lab==1+np.argmax(st[1:,4])).astype(np.uint8); solid=cv2.erode(solid,np.ones((3,3),np.uint8))
b=c.copy()
for _ in range(5): b=cv2.bilateralFilter(b,9,34,6)
b=cv2.pyrMeanShiftFiltering(b,6,16)
f=b.astype(np.float32)/255; f=f**.60; g=f.mean(2,keepdims=True); f=np.clip(g+(f-g)*1.38,0,1)
lum=f.max(2,keepdims=True); st_=np.round(lum*11)/11; f=f*(.45+.55*st_/np.maximum(lum,1e-3))      # soft steps of tone
f=f*np.array([.88,.975,1.05])*.95+np.array([.04,.05,.055])
L=cv2.cvtColor(cv2.bilateralFilter(c,7,28,4),cv2.COLOR_BGR2GRAY).astype(np.float32)
d=cv2.GaussianBlur(L,(0,0),1.1)-.98*cv2.GaussianBlur(L,(0,0),2.8); ink=np.clip(1+np.tanh((d+.8)*.32),0,1); ink=cv2.GaussianBlur(ink,(0,0),.6)[...,None]
f=f*(1-(1-ink)*.6)+np.array([.20,.20,.40])*(1-ink)*.6
rim=(cv2.GaussianBlur(1-solid.astype(np.float32),(0,0),2)*1.6).clip(0,1)[...,None]; f=f*(1-rim*np.array([.4,.22,.08]))
al=cv2.GaussianBlur(solid.astype(np.float32),(0,0),.9)*np.clip((H-1-np.arange(H)[:,None])/110,0,1)
o=np.dstack([(f*255).clip(0,255),al*255]).astype(np.uint8); im=Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)); t=max(0,int(np.argmax((al>.5).mean(1)>.01))-8); im=im.crop((0,t,W,H))
im.save(sys.argv[2],quality=84,method=6); print(im.size,os.path.getsize(sys.argv[2])//1024,'KB')
bg=Image.new('RGB',im.size,(252,217,168)); bg.paste(im,(0,0),im); bg.save('G.png')
