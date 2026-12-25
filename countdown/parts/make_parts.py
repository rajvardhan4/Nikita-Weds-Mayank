import numpy as np
from PIL import Image, ImageFilter
S="C:/Users/digit/AppData/Local/Temp/claude/s/171086047277/scratchpad/cd/"; O="parts/"
src=Image.open(S+"user.png").convert("RGB"); A=np.asarray(src).astype(float); H,W,_=A.shape; k=W/1400
rng=np.random.default_rng(7)
# ---- sky: real brush texture from the clean part, over a smooth gradient; the small moon goes away
x0,x1=int(262*k),int(1144*k); up=770
tex=A[int(48*k):int(222*k),int(392*k):int(845*k)]
low=np.stack([np.asarray(Image.fromarray(tex[...,c].astype(np.uint8)).filter(ImageFilter.GaussianBlur(38))).astype(float) for c in range(3)],2)
hi=np.clip(tex-low,-26,26); hi=np.concatenate([hi,hi[::-1]],0); hi=np.concatenate([hi,hi[:,::-1]],1)
w=x1-x0; hh=up+int(275*k); hi=np.tile(hi,(hh//hi.shape[0]+1,w//hi.shape[1]+1,1))[:hh,:w]
near=np.median(A[int(228*k):int(246*k),int(400*k):int(540*k)].reshape(-1,3),0); top=np.array([21,28,62.])
t=np.linspace(0,1,hh)[:,None,None]**1.25; sky=top*(1-t)+near*t+hi*0.9
for _ in range(70):
    yy,xx=rng.integers(8,hh-260),rng.integers(8,w-8); r=rng.choice([1,1,1,2]); sky[yy-r:yy+r,xx-r:xx+r]=np.array([250,232,190])*rng.uniform(.6,1)
scene=np.zeros((up+H,w,3)); scene[up:]=A[:,x0:x1]; sc=scene.copy(); sc[:hh]=sky
Y=np.arange(up+H)[:,None]; a=np.clip((up+262*k-Y)/(40*k),0,1)*np.ones((1,w))
cool=(scene[...,2]-scene[...,0])            # palace and domes are warm, sky is blue
warm=np.asarray(Image.fromarray(((cool<4)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.3)))/255.
dome=np.zeros_like(a); dome[up+int(229*k):up+int(300*k),int((636-262)*k):int((768-262)*k)]=1
a=a*(1-warm*dome); out=scene*(1-a[...,None])+sc*a[...,None]; out[:up]=sc[:up]
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(O+"scene.jpg",quality=94); print("scene",out.shape)
# ---- moon: the painted one, enlarged, with paper grain
cx,cy,r=954*k,112*k,39*k; m=src.crop((int(cx-r),int(cy-r),int(cx+r),int(cy+r))).resize((900,900),Image.BICUBIC).filter(ImageFilter.GaussianBlur(7)); M=np.asarray(m).astype(float)
g=np.tile(np.concatenate([tex-low,(tex-low)[::-1]],0),(3,3,1))[:900,:900].mean(2,keepdims=True); L=M.mean(2,keepdims=True); L=(L-L.mean())*0.75
M=np.array([252,231,184.])+L*np.array([.8,.9,1.1])+g*.8; d=np.hypot(*(np.mgrid[:900,:900]-450))[...,None]/450; M=M-np.clip(d-.55,0,1)**1.6*np.array([26,52,92.])*1.5
Image.fromarray(np.clip(M,0,255).astype(np.uint8)).save(O+"moon.jpg",quality=93)
# ---- bougainvillea branch, cut from the blue sky
f=A[:int(400*k),:int(288*k)]; blue=f[...,2]-np.maximum(f[...,0],f[...,1]*.97); al=np.clip((10-blue)/12,0,1); al[f.max(2)<34]=0; al[int(262*k):,int(112*k):]=0; sat=f.max(2)-f.min(2); z=np.arange(f.shape[0])[:,None]>int(290*k); al=np.where(z,al*np.clip((sat-34)/16,0,1),al); al[:int(30*k),int(255*k):]=0; al[int(345*k):,:int(52*k)]=0
al=np.asarray(Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(.8)))
F=np.dstack([f,al]).astype(np.uint8); Image.fromarray(F,"RGBA").save(O+"flowers.png"); print("flowers",F.shape)
# ---- N·M logo as a mask
c=Image.open(S+"crest.png").convert("RGB").crop((150,190,520,535)); c=c.resize((c.width*2,c.height*2),Image.LANCZOS); C=np.asarray(c).astype(float); al=np.clip((238-C.min(2))/120,0,1); yy,xx=np.mgrid[:al.shape[0],:al.shape[1]]; al[(yy<70)&(xx<60)]=0; al[(yy>600)&((xx<130)|(xx>600))]=0; L=np.zeros((*al.shape,4),np.uint8); L[...,:3]=255; L[...,3]=np.asarray(Image.fromarray((np.clip(al*1.5,0,1)**.6*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6))); Image.fromarray(L,"RGBA").save(O+"logo.png")
p=Image.new("RGB",(1500,900),(60,12,28)); s=Image.open(O+"scene.jpg"); s.thumbnail((620,900)); p.paste(s,(0,0)); p.paste(Image.open(O+"moon.jpg").resize((340,340)),(640,0)); fl=Image.open(O+"flowers.png"); p.paste(fl,(1000,0),fl); lo=Image.open(O+"logo.png").resize((370,345)); p.paste((230,190,110),(640,400),lo.getchannel("A")); p.save(S+"parts_view.jpg",quality=88)
