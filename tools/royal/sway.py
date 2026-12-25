# The painting itself is bent very gently, so that the women sway and nothing is cut out.
import cv2,numpy as np,subprocess,os
im=cv2.imread('dance2.png')[:1318]; H,W=im.shape[:2]
A='/home/user/Nikita-Weds-Mayank/art/'
# polygon, sway in px, phase, blur of its edge
D=[([(478,720),(560,740),(620,712),(690,715),(690,850),(720,1100),(715,1318),(435,1318),(470,1130),(455,1090),(500,940),(480,840)],13,0,20),
   ([(585,150),(640,190),(720,190),(880,265),(880,310),(735,320),(785,660),(600,665),(570,620),(640,400),(580,280)],12,2.4,20),
   ([(205,740),(420,760),(440,870),(445,1318),(190,1318),(210,1100),(250,900)],5,1.2,26),
   ([(0,790),(215,790),(240,900),(200,1318),(0,1318)],5,3.4,26),
   ([(440,20),(590,30),(590,690),(240,770),(240,520),(330,260)],5,4.4,26),
   ([(0,60),(420,40),(330,250),(230,640),(0,720)],4,.6,26)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); F=[]
for P,a,ph,b in D:
    m=np.zeros((H,W),np.float32); P=np.array(P); cv2.fillPoly(m,[P],1); m=cv2.GaussianBlur(m,(0,0),b)
    t=np.clip((yy-P[:,1].min())/(P[:,1].max()-P[:,1].min()),0,1); F.append((m,t,a,ph))
N=96; w=880; h=int(H*w/W)//2*2
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 24 -i - -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -movflags +faststart {A}dance.mp4',shell=True,stdin=subprocess.PIPE)
for n in range(N):
    q=2*np.pi*n/N; dx=np.zeros((H,W),np.float32); dy=dx.copy()
    for m,t,a,ph in F:
        # shoulders go one way, the hem follows a little later; the feet stay on the floor
        dx+=m*a*np.sin(q+ph-1.5*t)*np.sin(np.pi*np.clip(.18+.82*(1-t),0,1))**.8
        dy+=m*a*.22*np.sin(2*q+ph)*(1-t)
    f=cv2.remap(im,xx+dx,yy+dy,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)
    if n==0: cv2.imwrite(A+'dance.webp',f,[cv2.IMWRITE_WEBP_QUALITY,88])
    if n in(0,24,48): cv2.imwrite(f'dn{n}.png',f)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(w,h,os.path.getsize(A+'dance.mp4'),os.path.getsize(A+'dance.webp'))
