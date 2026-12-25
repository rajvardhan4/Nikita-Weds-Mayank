"""Mehrangarh, close, light: half photo, half drawing. ft.png = the fort cut from the photo, up/ft_* = its 4x upscale."""
import cv2,numpy as np,glob,re
s=cv2.imread('ft.png'); h0,w0=s.shape[:2]; big=np.zeros((h0*4,w0*4,3),np.uint8)
for f in glob.glob('up/ft_*.png'):
    x,y=map(int,re.findall(r'ft_(\d+)_(\d+)',f)[0]); t=cv2.imread(f); big[y*4:y*4+t.shape[0],x*4:x*4+t.shape[1]]=t
W=2000; c=cv2.resize(big,(W,round(W*h0/w0)),interpolation=cv2.INTER_AREA); H=c.shape[0]
b=c.copy()
for _ in range(4): b=cv2.bilateralFilter(b,9,30,7)
f=(b*.68+c*.32).astype(np.float32)                       # smooth paint, with some of the real stone left in
hsv=cv2.cvtColor(f.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); h,sa,v=cv2.split(hsv)
v=255*(.15+.85*(v/255)**.68); sa=np.clip(sa*1.02,0,190)     # lighter, never harsh
q=cv2.cvtColor(cv2.merge([h,sa,v.clip(0,255)]).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32)
d=cv2.GaussianBlur(g,(0,0),1.6)-.98*cv2.GaussianBlur(g,(0,0),4); ink=np.clip(1+np.tanh((d+1.5)*.22),0,1); ink=cv2.GaussianBlur(ink,(0,0),.8)[...,None]
q=q*(1-(1-ink)*.42)+np.array([58,72,120])*(1-ink)*.42      # thin soft brown lines
yy=np.linspace(0,1,H)[:,None,None]; haze=np.array([176,214,250]); q=q*.93+haze*.07
hs=cv2.cvtColor(cv2.GaussianBlur(c,(0,0),2),cv2.COLOR_BGR2HSV).astype(int)
sky=((hs[...,0]>90)&(hs[...,0]<127)&(hs[...,1]>60)&(np.arange(H)[:,None]<H*.62)).astype(np.uint8)
sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(sky)
sky=np.isin(lab,list(set(np.unique(lab[2]))-{0})).astype(np.uint8); sky=cv2.dilate(sky,np.ones((5,5),np.uint8))
al=(1-cv2.GaussianBlur(sky.astype(np.float32),(0,0),1.3))*np.clip((1-yy[...,0])/.14,0,1)
from PIL import Image
o=np.dstack([q.clip(0,255),al*255]).astype(np.uint8); im=Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)); t=int(np.argmax((al>.5).mean(1)>.02)); im=im.crop((0,max(0,t-10),W,H))
im.save('fort_new.png'); im.save('/home/user/Nikita-Weds-Mayank/art/fort.webp',quality=82,method=6)
import os; print(im.size,os.path.getsize('/home/user/Nikita-Weds-Mayank/art/fort.webp')//1024,'KB')
bg=Image.new('RGB',im.size,(250,190,140)); bg.paste(im,(0,0),im); bg.save('G.png')
