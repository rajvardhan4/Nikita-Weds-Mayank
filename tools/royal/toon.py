import cv2,numpy as np,sys,os
src='wm/fort_full.jpg' if os.path.getsize('wm/fort_full.jpg')>1e6 else 'fort_big.jpg'
a=cv2.imread(src); H,W=a.shape[:2]; print(src,W,H)
# the fort, its rock and a belt of the blue city
x0,x1,y0,y1=.33,.80,.10,.565
c=a[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]; TW=2000; c=cv2.resize(c,(TW,int(TW*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA if c.shape[1]>TW else cv2.INTER_LANCZOS4)
b=c.copy()
for _ in range(3): b=cv2.bilateralFilter(b,9,38,7)
b=cv2.pyrMeanShiftFiltering(b,9,22)
hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV).astype(np.float32); h,s,v=cv2.split(hsv)
s=np.clip(s*1.45+8,0,255); v=np.clip((v/255)**.82*255*1.05,0,255); lev=9; v=np.round(v/255*lev)/lev*255
q=cv2.cvtColor(cv2.merge([h,s,v]).astype(np.uint8),cv2.COLOR_HSV2BGR); q=cv2.medianBlur(q,5)
g=cv2.cvtColor(cv2.bilateralFilter(c,9,30,5),cv2.COLOR_BGR2GRAY).astype(np.float32)
d=cv2.GaussianBlur(g,(0,0),1.5)-.975*cv2.GaussianBlur(g,(0,0),3.4); ink=np.clip(1+np.tanh((d-1.0)*.38),0,1)
ink=cv2.GaussianBlur(ink,(0,0),.7)[...,None]
out=q*(ink)+np.array([28,22,70])*(1-ink)*.75+q*(1-ink)*.25
cv2.imwrite('toon.png',out.clip(0,255).astype(np.uint8)); print(out.shape)
# ---- cut the sky away, warm the colours, keep only the fort, its rock and the blue city
o=cv2.imread('toon.png'); H,W=o.shape[:2]
hs=cv2.cvtColor(cv2.GaussianBlur(c,(0,0),2),cv2.COLOR_BGR2HSV).astype(int)
sky=((hs[...,0]>92)&(hs[...,0]<125)&(hs[...,1]>70)&(np.arange(H)[:,None]<H*.45)).astype(np.uint8)
sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(sky); top=set(np.unique(lab[2]))-{0}; sky=np.isin(lab,list(top)).astype(np.uint8)
sky=cv2.dilate(sky,np.ones((5,5),np.uint8))
al=1-cv2.GaussianBlur(sky.astype(np.float32),(0,0),1.3)
x=np.linspace(0,1,W)[None]; y=np.linspace(0,1,H)[:,None]
al=al*np.clip((1-y)/.12,0,1)
f=o.astype(np.float32); f=f*np.array([.93,1.0,1.06])+np.array([6,8,10])
out=np.dstack([f.clip(0,255),al*255]).astype(np.uint8)
from PIL import Image
im=Image.fromarray(cv2.cvtColor(out,cv2.COLOR_BGRA2RGBA)); t=int(np.argmax((al>.5).mean(1)>.02)); im=im.crop((0,max(0,t-10),W,H)); 
im.resize((1700,int(1700*im.height/im.width)),Image.LANCZOS).save('/home/user/Nikita-Weds-Mayank/art/fort.webp',quality=82,method=6); print(im.size,os.path.getsize('/home/user/Nikita-Weds-Mayank/art/fort.webp')//1024,'KB')
