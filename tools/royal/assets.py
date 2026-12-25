from PIL import Image,ImageFilter
import numpy as np
from scipy import ndimage as nd
R='/home/user/Nikita-Weds-Mayank/media/36d40897/'
o=lambda n:Image.open(R+n+'-1080.webp').convert('RGB')
def rgba(rgb,a): return Image.fromarray(np.dstack([np.asarray(rgb),np.clip(a*255,0,255).astype(np.uint8)]).astype(np.uint8),'RGBA')
# arch
w=o('welcome'); a=np.asarray(w).astype(float)
mx=a.max(2);mn=a.min(2);sat=(mx-mn)
light=(mn>150)&(sat<75)
solid=~light
lab,n=nd.label(solid[:1000]); keep=nd.sum(solid[:1000],lab,range(1,n+1)); m=lab==(1+np.argmax(keep))
m=nd.binary_closing(m,iterations=2)
bg,k=nd.label(~m); m=bg!=bg[600,540]
m[:, :8]=True; m[:, -8:]=True
lab,n=nd.label(m); m=lab==lab[2,2]
m=nd.binary_erosion(m,iterations=1,border_value=1)
al=nd.gaussian_filter(m.astype(float),.8)
al=al*(nd.label(al>.01)[0]==nd.label(al>.01)[0][2,2])
rgba(w.crop((0,0,1080,1000)),al).save('arch_full.png')
# toran
h=np.asarray(o('haldi')).astype(float)[:500].copy()
for y in range(268,500):
    l=h[y,140:175].mean(0); r=h[y,820:850].mean(0)
    t=np.linspace(0,1,840-150)[:,None]; h[y,150:840]=l*(1-t)+r*t
Image.fromarray(h.astype(np.uint8)).save('toran.png')

W='/home/user/Nikita-Weds-Mayank/art/'
import os; os.makedirs(W,exist_ok=True)
def save(i,n,q=88): i.save(W+n+'.webp',quality=q,method=6); print(n,i.size,os.path.getsize(W+n+'.webp')//1000,'KB')
A=Image.open('arch_full.png'); q=np.asarray(A).astype(float).copy(); g=q[...,:3].mean(2,keepdims=True); q[...,:3]=255-(255-(g+(q[...,:3]-g)*1.15))*.7; A=Image.fromarray(q.clip(0,255).astype(np.uint8),'RGBA'); save(A.crop((0,0,1080,700)),'arch')
save(A.crop((0,780,30,810)),'side')
save(Image.open('toran.png'),'toran')
b=Image.open('o_baraat.png').convert('RGBA'); a=np.asarray(b).copy()
al=a[...,3].astype(float); al=np.clip((al-90)/130,0,1)*255; 
al[:,:0]=0
B2=np.asarray(Image.open('baraat2x.png')).copy()
def part(x0,x1,n,y0=0,y1=380):
    l=al[y0:y1,x0:x1]; lab,k=nd.label(l>40); sz=nd.sum(l>40,lab,range(1,k+1)); l=np.where(lab==1+np.argmax(sz),l,0).astype(np.uint8)
    l=Image.fromarray(l).resize(((x1-x0)*2,(y1-y0)*2),Image.BICUBIC); l=np.asarray(l).astype(float); l=np.clip((l-70)/130,0,1)*255
    im=Image.fromarray(np.dstack([B2[y0*2:y1*2,x0*2:x1*2],l.astype(np.uint8)]),'RGBA'); save(im.crop(im.getchannel('A').getbbox()),n,86)
from PIL import ImageDraw
mn=a[...,:3].min(2)
z=np.zeros(al.shape,bool); z[0:168,100:176]=True; al[z&(mn>78)]=0; al[0:139,100:172]=0
im=Image.new('L',(870,380),255); d=ImageDraw.Draw(im)
d.polygon([(212,306),(233,306),(243,322),(247,336),(252,345),(252,362),(212,362)],fill=0); d.polygon([(100,300),(150,300),(153,317),(165,317),(200,380),(100,380)],fill=0)
al*=np.asarray(im)/255.
S=4; leg=Image.new('RGBA',(100*S,90*S),(0,0,0,0)); d=ImageDraw.Draw(leg); P=lambda q:[((x-120)*S,(y-290)*S) for x,y in q]
d.polygon(P([(153,314),(165,314),(166,326),(171,340),(180,350),(166,354),(158,336),(154,326)]),fill=(56,28,12,255)); d.polygon(P([(155,328),(166,328),(171,340),(179,350),(167,354),(159,340)]),fill=(196,62,34,255)); d.polygon(P([(166,352),(179,348),(187,362),(185,365),(163,365)]),fill=(18,12,8,255))
L2=leg.resize((200,180),Image.LANCZOS); z2=Image.fromarray(B2).convert('RGBA'); z2.alpha_composite(L2,(240,580)); B2=np.asarray(z2.convert('RGB')).copy()
leg=leg.resize((100,90),Image.LANCZOS)
full=a.copy(); full[...,3]=al.astype(np.uint8); full=Image.fromarray(full,'RGBA'); full.alpha_composite(leg,(120,290)); a=np.asarray(full).copy(); al=a[...,3].astype(float)
part(112,730,'baraat')
al[:122,:470]=0
part(432,730,'music'); part(705,870,'kalash',0,340)
m=o('mayra'); save(m.crop((0,1205,1080,1920)),'mayra')
save(o('haldi').crop((0,1200,1080,1920)),'haldi')
save(o('names').crop((8,1370,1072,1905)),'elephant')
p=np.asarray(o('welcome')).astype(float).copy()
for y in range(0,855):
    yy=max(y,480); l=p[yy,75:100].mean(0); r=p[yy,930:975].mean(0); a0,b0=(0,1080) if y<720 else (70,930)
    t=np.linspace(0,1,b0-a0)[:,None]; p[y,a0:b0]=l*(1-t)+r*t
from scipy.ndimage import gaussian_filter1d as gf
p[:850,40:1040]=gf(p[:850,40:1040],7,axis=0)
src=np.asarray(o('welcome')).astype(float)
l=p[854,75:100].mean(0); r=p[854,930:975].mean(0)
for y in range(830,905):
    k=min(1,max(0,(y-832)/70)); t=np.linspace(0,1,860)[:,None]; p[y,70:930]=np.where(((np.arange(70,930)>235)&(np.arange(70,930)<885))[:,None]|(y<875),(l*(1-t)+r*t)*(1-k)+src[y,70:930]*k,p[y,70:930])
w0=p.copy(); Y=840
p[Y+584:Y+602,440:640]=w0[Y+584:Y+602,740:940]; p[Y+440:Y+602,490:592]=w0[Y+440:Y+602,225:327]
for x in range(358,724):
    k=1/(1+np.exp((x-540)/14)); p[Y+600:Y+840,x]=k*w0[Y+600:Y+840,718-x if x<540 else 178+(x-540)]+(1-k)*w0[Y+600:Y+840,min(880,1446-x)]
lo=w0[Y+615:Y+710,55:190]; mk=nd.gaussian_filter(nd.binary_opening((lo[...,0]-lo[...,2]>-25)&(lo.max(2)-lo.min(2)>45)).astype(float),.8)[...,None]
for X,YY,f in ((330,880,1),(600,1010,-1),(690,760,1)):
    q=lo[:,::f]; mm=mk[:,::f]; d=p[YY+Y-60:YY+Y+35,X:X+135]; d[...]=q*mm+d*(1-mm)
save(Image.fromarray(p.clip(0,255).astype(np.uint8)).crop((34,0,1046,1920)),'palace',88)
def pastel(im,k,sat=1.1):
    q=np.asarray(im.convert('RGB')).astype(float); g=q.mean(2,keepdims=True); q=g+(q-g)*sat; return Image.fromarray((255-(255-q)*k).clip(0,255).astype(np.uint8))
E=pastel(o('names').crop((8,1370,1072,1905)).crop((0,0,1064,528)),.7); save(E,'elephant'); print('names bg',E.getpixel((292,10)))
save(pastel(o('haldi').crop((0,1200,1080,1920)),.85,1),'haldi')
print(o('names').getpixel((300,1380)),o('mayra').getpixel((540,1250)),o('haldi').getpixel((540,1210)))
