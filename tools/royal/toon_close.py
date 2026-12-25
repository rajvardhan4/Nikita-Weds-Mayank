"""Mehrangarh's palace, close: the real photo, cleaned, warmed and lightly painted. argv: photo out"""
import cv2,numpy as np,sys,os
from PIL import Image
p=cv2.imread(sys.argv[1]); c=p[0:1250,400:1920]; H,W=c.shape[:2]
den=cv2.fastNlMeansDenoisingColored(c,None,3,8,5,15)
# --- sky: bright and nearly grey-blue, joined to the top edge
hs=cv2.cvtColor(cv2.GaussianBlur(den,(0,0),1),cv2.COLOR_BGR2HSV).astype(int); B,G,R=[cv2.GaussianBlur(den,(0,0),1)[...,k].astype(int) for k in(0,1,2)]
sky=((B>R-6)&(hs[...,2]>150)&(np.arange(H)[:,None]<520)).astype(np.uint8)
cv2.fillPoly(sky,[np.array([[150,60],[400,60],[425,175],[402,212],[362,212],[362,214],[150,214]])],1)   # the water tank on the roof
sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); n,lab,_,_=cv2.connectedComponentsWithStats(sky)
sky=np.isin(lab,list(set(np.unique(lab[1]))-{0})).astype(np.uint8)
solid=1-sky; n,lab,st,_=cv2.connectedComponentsWithStats(solid); solid=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)   # no birds left hanging
al=cv2.GaussianBlur(solid.astype(np.float32),(0,0),.8)
# --- take the haze out, then lighter and warmer
f=den.astype(np.float32); m=solid>0
# the veil of haze is thicker higher up: measure it row by row, as the darkest stone of a band
lo=np.array([[np.percentile(f[max(0,y-60):y+60][m[max(0,y-60):y+60]][:,k],1.5) if m[max(0,y-60):y+60].sum()>500 else np.nan for k in range(3)] for y in range(0,H,10)])
for k in range(3):
    v=lo[:,k]; ok=~np.isnan(v); lo[:,k]=np.interp(np.arange(len(v)),np.where(ok)[0],v[ok])
lo=cv2.GaussianBlur(cv2.resize(lo.astype(np.float32),(3,H),interpolation=cv2.INTER_LINEAR),(1,0+301),70)[:,None,:].reshape(H,1,3)
f=np.clip(f-lo*.8,0,None); hi=np.percentile(f[m].max(1),99.3); f=np.clip(f/hi,0,1)
gm=f[m].mean(0); f=f*(np.array([.60,.79,1.0])*gm[2]/gm)      # the mean colour of Jodhpur sandstone
f=np.clip(f,0,1); b=(f*255).astype(np.uint8)
for _ in range(2): b=cv2.bilateralFilter(b,5,18,3)
f=(.55*b+.45*f*255)/255
f=f**.66; g=f.mean(2,keepdims=True); f=np.clip(g+(f-g)*1.22,0,1)*.95+np.array([.03,.035,.045])
L=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32); d=cv2.GaussianBlur(L,(0,0),.9)-.985*cv2.GaussianBlur(L,(0,0),2.6)
ink=np.clip(1+np.tanh((d+1.5)*.2),0,1)[...,None]; f=f*(1-(1-ink)*.26)+np.array([.18,.24,.42])*(1-ink)*.26
q=(f*255).clip(0,255).astype(np.uint8); s=cv2.addWeighted(q,1.5,cv2.GaussianBlur(q,(0,0),1.4),-.5,0)
rim=(cv2.GaussianBlur(sky.astype(np.float32),(0,0),2.2)*1.6).clip(0,1)[...,None]; s=(s*(1-rim*np.array([.45,.28,.1]))).astype(np.uint8)   # no blue rim from the old sky
y=np.arange(H)[:,None]; al=al*np.clip((H-1-y)/70,0,1)
im=Image.fromarray(cv2.cvtColor(np.dstack([s,(al*255).astype(np.uint8)]),cv2.COLOR_BGRA2RGBA)); im.save(sys.argv[2],quality=86,method=6); print(im.size,os.path.getsize(sys.argv[2])//1024,'KB')
bg=Image.new('RGB',im.size,(252,217,168)); bg.paste(im,(0,0),im); bg.save('G.png')
