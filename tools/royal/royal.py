import re,math
from lady import *
from lady import P as PP
src=open('draw2.py').read().replace("W='/home/user/Nikita-Weds-Mayank/art/'","W='/tmp/claude-0/s/373090035784/scratchpad/art2/old_'")
D={}; exec(src,D)
def rich(x):
    """turn the flat drawings into shaded ones: every larger shape gets volume and a fine dark edge"""
    x=re.sub(r'class="[^"]*"','',x); x=re.sub(r' style="animation[^"]*"','',x)
    def f(m):
        t=m.group(0)
        if 'fill="none"' in t: 
            w=re.search(r'stroke-width="([\d.]+)"',t); return t if not w or float(w.group(1))<9 or 'dasharray' in t else t.replace('<path','<path filter="url(#sv)"',1)
        d=re.search(r' d="([^"]*)"',t).group(1); n=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)]
        big=len(n)>9 and max(n)-min(n)>40
        return t.replace('<path','<path filter="url(#vol)"' if big else '<path',1)
    x=re.sub(r'<path[^>]*>',f,x); return x.replace('fill="#d9a441"','fill="url(#gd)"')
V={'#d9808a':'#c9284a','#ee9d8a':'#e8453c','#f0a9a0':'#e0503f','#c9626e':'#a3183a','#a9d3c0':'#1f8f6a','#5e9d88':'#126248','#f3c36b':'#f3a81c','#e08e5a':'#d8641c','#b9a6d6':'#6a4bb0','#8f78b8':'#472c86','#8fc0ae':'#1f8f6a','#fbe0c8':'#f6c452','#f6d59a':'#f6c038','#d98e62':'#c8501c'}
def viv(x):
    for a,b in V.items(): x=x.replace(a,b)
    return x
# ------------------------------------------------ elephant with raja and rani
E1='#8b90a3';E2='#666b80'
def eleg(x,y,w,h,c,dx=0):
    return f'<g mask="url(#lg)"><path d="M{x} {y}C{x-4} {y+h*.4} {x+6+dx} {y+h*.6} {x+4+dx} {y+h}Q{x+w/2+dx} {y+h+12} {x+w+dx} {y+h}C{x+w+dx} {y+h*.6} {x+w+10} {y+h*.4} {x+w+14} {y}Z" fill="{c}" filter="url(#vol)"/><path d="M{x+3+dx} {y+h*.8}h{w-4}v14h{-w+4}z" fill="url(#gd)" stroke="{GD}"/>{dots([(x+10+dx+i*(w-16)/4,y+h*.8+18) for i in range(5)],4,G)}'+''.join(f'<path d="M{x+8+dx+i*(w-10)/4:.0f} {y+h+4}q{(w-14)/8:.0f}-14 {(w-14)/4:.0f} 0z" fill="#efe2cc"/>' for i in range(4))+'</g>'
flower=lambda x,y,r,a,b:''.join(f'<ellipse cx="{x+math.cos(k*.785)*r:.1f}" cy="{y+math.sin(k*.785)*r:.1f}" rx="{r*.55:.1f}" ry="{r*.3:.1f}" transform="rotate({k*45} {x+math.cos(k*.785)*r:.1f} {y+math.sin(k*.785)*r:.1f})" fill="{a}"/>' for k in range(8))+f'<circle cx="{x}" cy="{y}" r="{r*.42:.1f}" fill="{b}"/>'
cloth='M236 250C330 226 470 226 566 250L590 470Q412 530 214 470Z'
raja=lambda:f'''<g transform="translate(456 116) scale(.8)"><path d="M-44 130C-50 90-40 62-10 56H18C46 62 54 90 50 130Z" fill="#f6ead0" filter="url(#vol)" stroke="{G}" stroke-width="2"/><path d="M4 56V130" stroke="{G}" stroke-width="6"/>{dots([(-24,80),(-26,104),(26,80),(30,104),(-8,92),(16,92)],3,G)}{dots(qd((-14,58),(4,104),(22,58),12),4,'#1f8f6a')}{dots(qd((-8,58),(4,86),(16,58),9),3.2,'#fff')}{rich(viv(D['head'](4,16,'#c9284a','#a3183a',1.0)))}</g>'''
rani=lambda:f'''<g transform="translate(348 112) scale(.86)"><path d="M-46 128C-52 90-40 58 0 52C40 58 50 90 46 128Z" fill="#c81f56" filter="url(#vol)"/>{dots(qd((-22,64),(0,108),(22,64),11),3.4,G)}<g transform="translate(0 20) scale(.92)">{face(0,0,1,0,'#c81f56',3)}<path d="M0-66C44-66 54-34 52 2C50 40 60 74 66 104L36 108C38 70 40 30 34-12C28-36 14-46 0-46S-28-36-34-12C-40 30-38 70-36 108L-66 104C-60 74-50 40-52 2C-54-34-44-66 0-66Z" fill="#f0a91c" filter="url(#vol)"/><path d="M-36 108C-38 70-40 30-34-12C-28-36-14-46 0-46S28-36 34-12C40 30 38 70 36 108" stroke="{G}" stroke-width="5" fill="none"/><path d="M-36 108C-38 70-40 30-34-12C-28-36-14-46 0-46S28-36 34-12C40 30 38 70 36 108" stroke="#fff4cc" stroke-width="2.6" stroke-dasharray=".1 7" stroke-linecap="round" fill="none"/></g></g>'''
arches=lambda x0,x1,y,n:''.join(f'<path d="M{x0+(x1-x0)*i/n:.0f} {y}q{(x1-x0)/n/2:.1f} 26 {(x1-x0)/n:.1f} 0" fill="none" stroke="#f39a1c" stroke-width="8" stroke-dasharray=".1 8" stroke-linecap="round"/>' for i in range(n))
ele=f'''<defs><linearGradient id="lgg" gradientUnits="userSpaceOnUse" x1="0" y1="470" x2="0" y2="560"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="lg" maskUnits="userSpaceOnUse" x="0" y="400" width="900" height="400"><rect y="400" width="900" height="400" fill="url(#lgg)"/></mask></defs><path d="M150 330C116 350 118 420 108 470" stroke="{E2}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M108 462l-14 40q14 10 28 0z" fill="#3a3240"/>
{eleg(232,470,72,196,E2,-16)}{eleg(520,470,72,196,E2,26)}
<path d="M146 372C140 278 218 228 330 222C440 214 560 210 640 258C690 300 690 440 640 494C560 566 260 570 190 516C160 486 148 430 146 372Z" fill="{E1}" filter="url(#vol)"/>
{eleg(168,452,80,214,E1,14)}{eleg(570,452,80,214,E1,-14)}
<path d="{cloth}" fill="#b51a3c" filter="url(#vol)" stroke="{G}" stroke-width="12"/><path d="M254 270C340 250 460 250 548 270L566 448Q412 492 240 448Z" fill="none" stroke="#f8dc8c" stroke-width="3" stroke-dasharray="2 7"/><path d="M270 286C350 268 450 268 532 286L546 430Q412 464 258 430Z" fill="#126248" stroke="{G}" stroke-width="5" filter="url(#vol)"/>
{''.join(flower(x,y,20,a,'#ffe9b0') for x,y,a in[(312,330,'#f39a1c'),(400,322,'#e2356f'),(488,330,'#f39a1c'),(308,398,'#e2356f'),(402,404,'#f39a1c'),(496,398,'#e2356f')])}
{''.join(f'<path d="M{222+i*21} {478+30*math.sin(i/17*3.14):.0f}v18" stroke="{G}" stroke-width="4"/><path d="M{215+i*21} {494+30*math.sin(i/17*3.14):.0f}h14l3 16h-20z" fill="{["#f39a1c","#1f8f6a","#e2356f"][i%3]}"/>' for i in range(18))}
<path d="M292 226H512L528 256H276Z" fill="url(#gd)" stroke="{GD}" stroke-width="2"/><path d="M286 226V60M518 226V60" stroke="{GD}" stroke-width="13"/><path d="M286 226V60M518 226V60" stroke="url(#gd)" stroke-width="9"/>
{rani()}{raja()}
<path d="M276 176H528V232H276Z" fill="#a3183a" stroke="{G}" stroke-width="6" filter="url(#vol)"/>{''.join(flower(302+i*40,204,12,'#f6c038','#fff6da') for i in range(6))}
<path d="M262 62C270-10 330-34 402-46C474-34 534-10 542 62Z" fill="#c9284a" stroke="{G}" stroke-width="5" filter="url(#vol)"/><path d="M330 62C334 6 364-26 402-46C440-26 470 6 474 62" fill="#f0a91c" stroke="{G}" stroke-width="4"/><path d="M402-46V62" stroke="{G}" stroke-width="4"/><path d="M256 58H548V76H256Z" fill="url(#gd)" stroke="{GD}"/>{arches(262,542,80,8)}<path d="M402-44l-9-16 9-26 9 26z" fill="url(#gd)" stroke="{GD}"/>
<path d="M650 250C690 214 760 214 800 252C832 286 834 330 826 372C820 430 836 476 846 520C852 560 838 590 806 592C784 592 772 576 778 562C790 566 804 562 802 540C798 500 772 470 762 424C740 440 700 436 672 414C640 380 630 300 650 250Z" fill="{E1}" filter="url(#vol)"/>
{''.join(f'<path d="M{776+i*4} {446+i*20}q24 6 46-4" stroke="{E2}" stroke-width="3" fill="none"/>' for i in range(5))}
<path d="M772 416C800 440 846 448 880 424C868 458 812 470 768 440Z" fill="#fff6e4" filter="url(#sv)"/><path d="M786 428l-6 20M798 434l-4 20" stroke="{G}" stroke-width="7"/>
<path d="M694 244C770 226 800 262 806 316C784 340 748 330 726 306C706 284 694 266 694 244Z" fill="#b51a3c" stroke="{G}" stroke-width="6" filter="url(#vol)"/>{flower(752,280,18,'#f6c038','#fff6da')}{dots(qd((706,258),(716,316),(796,322),10),4,'#fff6da')}<path d="M806 316l-4 24" stroke="{G}" stroke-width="4"/><circle cx="801" cy="346" r="8" fill="url(#gd)"/>
<path d="M770 350q14-12 28 0q-14 10-28 0z" fill="#fffaf0"/><circle cx="785" cy="349" r="5.500" fill="#1d0c0c"/><path d="M766 350q18-16 36 0" stroke="#3a3240" stroke-width="4" fill="none"/>
<g><path d="M700 280C640 250 596 290 600 356C604 420 640 462 676 452C704 440 712 380 716 340C716 316 712 294 700 280Z" fill="#9a9fb2" filter="url(#vol)" stroke="{E2}" stroke-width="2"/><path d="M690 300C650 284 622 312 626 360C630 404 652 428 672 422" fill="none" stroke="#e8a0a8" stroke-width="8" stroke-opacity=".6"/>{flower(660,360,17,'#e2356f','#ffe9b0')}{dots(qd((612,330),(600,440),(676,444),12),4.500,G)}</g>
<path d="M636 442C660 500 700 506 736 452" stroke="{GD}" stroke-width="11" fill="none"/><path d="M636 442C660 500 700 506 736 452" stroke="url(#gd)" stroke-width="7" fill="none"/><circle cx="688" cy="500" r="16" fill="url(#gd)" stroke="{GD}" stroke-width="2"/><path d="M688 516v10" stroke="{GD}" stroke-width="5"/>'''
def wrap(vb,x): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{vb}">{DEF}{x}</svg>'
O={}
O['elephant']=wrap('84 -100 810 800',ele)
b=lambda n:rich(viv(D[n]))
hc=lambda x:x.replace('#d6a881','#f7efe4').replace('#bd8c67','#cdbfb2').replace('#8f6446','#c8a06c').replace('#b98a66','#a47c46')
O['groom']=wrap('10 -80 520 520',hc(b('horse'))+b('groom'))
O['umbrella']=wrap('0 -230 320 620',b('umb'))
for k in('dhol','sheh','manj'): O[k]=wrap('-6 -4 312 434',b(k))
O['bearer']=wrap('-6 -4 312 434',b('att0')+b('att1'))
for k,v in O.items(): open(f'art2/{k}.svg','w').write(v)
# ---- camel, pots of marigold and haldi, chhatris, haveli
s2=open('draw.py').read().split('# ---------------- doli')[0].replace("W='/home/user/Nikita-Weds-Mayank/art/'","W='/tmp/claude-0/s/373090035784/scratchpad/art2/old_'"); C={}; exec(s2,C)
cam=re.sub(r'<style>.*?</style>','',C['camel'],flags=re.S); cam=re.sub(r'^<svg[^>]*>|</svg>$','',cam)
open('art2/camel.svg','w').write(wrap('30 -4 325 340',rich(viv(cam).replace('#ee9c7e','#e8453c').replace('#f6bd86','#f39a1c').replace('#d4848c','#c9284a'))))
import random; random.seed(4)
def mari(x,y,r,c): 
    d=mix(c,'#7a2a00',.35); return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{d}"/>'+''.join(f'<circle cx="{x+math.cos(k*.7)*r*.62:.1f}" cy="{y+math.sin(k*.7)*r*.62:.1f}" r="{r*.36:.1f}" fill="{c}"/>' for k in range(9))+''.join(f'<circle cx="{x+math.cos(k*1.05)*r*.3:.1f}" cy="{y+math.sin(k*1.05)*r*.3:.1f}" r="{r*.27:.1f}" fill="{mix(c,"#fff2a0",.45)}"/>' for k in range(6))
def urli(powder):
    top=f'<path d="M40 130C90 40 160 10 200 10S310 40 360 130Z" fill="#f3b01c" filter="url(#vol)"/>' if powder else ''.join(mari(200+(i-(7-j)/2+.5)*38+random.uniform(-4,4),126-j*24,23,random.choice(['#f8a81c','#f6c020','#ee7a18'])) for j in range(5) for i in range(7-j) )
    return wrap('0 -10 400 270',f'{top}<path d="M20 126H380C376 200 320 244 200 244S24 200 20 126Z" fill="url(#gd)" stroke="{GD}" stroke-width="2" filter="url(#vol)"/><path d="M8 112H392V134H8Z" fill="url(#gd)" stroke="{GD}" stroke-width="2"/><path d="M44 170Q200 236 356 170" stroke="#a3183a" stroke-width="9" fill="none"/>{dots(qd((52,176),(200,234),(348,176),15),4.5,"#fff2cc")}')
open('art2/urli.svg','w').write(urli(0)); open('art2/haldi.svg','w').write(urli(1))
def arcade(w,h,c,c2,n,inner):
    a=w/n; o=f'<rect width="{w}" height="{h}" fill="{c}"/>'
    for i in range(n):
        x=i*a; m=x+a/2; q=a*.36; y=h*.42
        d=f'M{m-q:.0f} {h}V{y+q*.5:.0f}'+''.join(f'q{dx*q:.0f} {dy*q:.0f} {ex*q:.0f} {ey*q:.0f}' for dx,dy,ex,ey in[(-.02,-.38,.3,-.42),(.02,-.34,.36,-.36),(.06,-.2,.34,-.3),(.28,.1,.34,.3),(.34,.02,.36,.36),(.32,.04,.3,.42)])+f'V{h}Z'
        o+=f'<path d="{d}" fill="{inner}" stroke="{c2}" stroke-width="12"/><path d="{d}" fill="none" stroke="{G}" stroke-width="3.5"/>'
        o+=f'<path d="M{x-11:.0f} {h}V{y+20:.0f}h22V{h}z" fill="{mix(c,"#ffffff",.25)}" stroke="{c2}" stroke-width="2"/><path d="M{x-20:.0f} {y+22:.0f}h40l-9-24h-22z" fill="{c2}"/><path d="M{x-20:.0f} {h}h40v-26h-40z" fill="{c2}"/>'
        o+=flower(m-a*.36,h*.2,15,'#c9284a','#f6c038')+flower(m+a*.36,h*.2,15,'#c9284a','#f6c038')
    o+=f'<rect width="{w}" height="{h*.08:.0f}" fill="{c2}"/><path d="M0 {h*.085:.0f}H{w}" stroke="{G}" stroke-width="6"/>'+''.join(f'<path d="M{i*w/(n*8):.1f} {h*.09:.0f}l{w/(n*16):.1f} 16 {w/(n*16):.1f}-16z" fill="{G}"/>' for i in range(n*8))
    return o
open('art2/haveli.svg','w').write(wrap('0 0 1000 620',arcade(1000,620,'#e9a07a','#a8452e',3,'#5a1a34')))
def chh(x,y,s,c):
    d=mix(c,'#7a4a3a',.3); return f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0C-92-70-40-104 0-120C40-104 92-70 90 0Z" fill="{c}" filter="url(#vol)"/>{"".join(f"<path d=\'M{k*24} 0Q{k*20}-70 0-118\' stroke=\'{d}\' stroke-width=\'2\' fill=\'none\'/>" for k in(-3,-2,-1,0,1,2,3))}<path d="M0-118l-8-14 8-26 8 26z" fill="url(#gd)"/><path d="M-110 0H110L98 18H-98Z" fill="{d}"/><path d="M-88 18V190M-34 18V190M34 18V190M88 18V190" stroke="{c}" stroke-width="13"/><path d="M-82 60Q-61 22-40 60M-28 60Q0 18 28 60M40 60Q61 22 82 60" stroke="{d}" stroke-width="7" fill="none"/><path d="M-120 190H120V214H-120Z" fill="{d}"/></g>'
open('art2/garden.svg','w').write(wrap('0 0 1000 560',chh(170,250,1.05,'#f1d9bd')+chh(830,250,1.05,'#f1d9bd')+chh(500,226,1.4,'#f7e4c8')+f'<path d="M0 440H1000V560H0Z" fill="#d9a878"/><path d="M0 426H1000V446H0Z" fill="#b9774f"/>'+''.join(f'<path d="M{i*50+8} 446h34v34q-17 22-34 0z" fill="#c98a60"/>' for i in range(20))))
