import math
G='#e0a93a';GD='#9c6a17'
DEF='''<defs>
<filter id="vol" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="7" result="b"/><feOffset in="b" dx="-8" dy="-7" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="d"/><feFlood flood-color="#3a0a20" flood-opacity=".5"/><feComposite in2="d" operator="in" result="dk"/><feOffset in="b" dx="7" dy="8" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="l"/><feFlood flood-color="#fff3d0" flood-opacity=".42"/><feComposite in2="l" operator="in" result="lt"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dk"/><feMergeNode in="lt"/></feMerge></filter>
<filter id="sv" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/><feOffset in="b" dx="-3" dy="-3" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="d"/><feFlood flood-color="#5a1c10" flood-opacity=".45"/><feComposite in2="d" operator="in" result="dk"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dk"/></feMerge></filter>
<linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".45" stop-color="#dda035"/><stop offset=".75" stop-color="#f8dc8c"/><stop offset="1" stop-color="#a8701a"/></linearGradient>
</defs>'''
def mix(a,b,t):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]
    return '#'+''.join(f'{round(x+(y-x)*t):02x}' for x,y in zip(p(a),p(b)))
def P(pts): return ' '.join(f'{x:.1f} {y:.1f}' for x,y in pts)
def dots(pts,r,c,s=''): return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {s}/>' for x,y in pts)
def qd(a,b,c,n): return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/(n-1) for i in range(n)]]
SK='#d69a6c';SD='#a8683f'
def skirt(cx,wy,ww,hy,R,ry,c,c2,c3,lean=0,n=34):
    """A ghagra: pleats that fan out from the waist to a waving round hem."""
    def pt(u,t):          # u -1..1 across, t 0..1 down
        a=u*math.pi/2; hx=cx+lean+R*math.sin(a); hyy=hy+ry*math.cos(a)+7*math.sin(u*31)
        x0=cx+ww*u; y0=wy+5*math.cos(a)
        k=t**1.0; bx=x0+(hx-x0)*(.62*k+.38*k*k*1.0); by=y0+(hyy-y0)*(1.12*k-.12*k*k)
        return bx,by
    o='';top=''
    for i in range(n):
        u0,u1=-1+2*i/n,-1+2*(i+1)/n; um=(u0+u1)/2
        lit=.5+.5*math.cos((um+.35)*1.7); base=mix(mix(c,'#1c0614',.42),mix(c,'#ffd9a0',.10),lit)
        for (ua,ub,sh) in((u0,um,.13),(um,u1,-.0)):
            col=mix(base,'#1c0614',.2) if sh else base
            L=[pt(ua,t/10) for t in range(11)]; Rr=[pt(ub,t/10) for t in range(10,-1,-1)]
            o+=f'<path d="M{P(L)} {P(Rr)}Z" fill="{col}" stroke="{col}" stroke-width=".8"/>'
            for t0,t1,cc in((.40,.415,G),(.62,.632,G),(.76,.90,c2),(.755,.77,'#f7d884'),(.895,.915,'#f7d884'),(.935,.96,c3),(.965,1,G)):
                q=mix(cc,'#1c0614',.26 if sh else 0); q=mix(q,'#1c0614',.35*(1-lit))
                a,b,d,e=pt(ua,t0),pt(ub,t0),pt(ub,t1),pt(ua,t1); o+=f'<path d="M{P([a,b,d,e])}Z" fill="{q}" stroke="{q}" stroke-width=".7"/>'
        if i%2==0:
            for t,r in((.52,5),(.69,5.5)):
                x,y=pt(u1,t); s=math.cos(u1*1.45); top+=''.join(f'<ellipse cx="{x+math.cos(k*1.047)*r*s:.1f}" cy="{y+math.sin(k*1.047)*r:.1f}" rx="{2.6*s+.4:.1f}" ry="2.6" fill="#ffe6a0"/>' for k in range(6))+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{c3}"/>'
        x,y=pt(um,.83); s=max(.25,math.cos(um*1.45)); top+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{5.4*s:.1f}" ry="7" fill="#fff6da" stroke="{G}" stroke-width="2"/>'
    return o+top
def arm(pts,c,side,up=.42):
    (sx,sy),(ex,ey),(hx,hy)=pts
    d=f'M{sx} {sy}Q{ex} {ey} {hx} {hy}'; Q=qd(pts[0],pts[1],pts[2],41)
    o=f'<path d="{d}" fill="none" stroke="{SD}" stroke-width="21" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{SK}" stroke-width="17" stroke-linecap="round" filter="url(#sv)"/>'
    k=int(41*up); s=Q[:k]; o+=f'<path d="M{P(s)}" fill="none" stroke="{mix(c,"#1c0614",.35)}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/><path d="M{P(s)}" fill="none" stroke="{c}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" filter="url(#sv)"/>'
    def band(i,col,w,l=22):
        x,y=Q[i]; x2,y2=Q[min(40,i+1)]; x1,y1=Q[max(0,i-1)]; a=math.degrees(math.atan2(y2-y1,x2-x1)); return f'<rect x="{-w/2}" y="{-l/2}" width="{w}" height="{l}" rx="2" transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})" fill="{col}"/>'
    o+=band(k-1,'url(#gd)',6,29)
    for i in range(30,38): o+=band(i,['#fff7e8','#c9203c','#fff7e8',G][i%4],3.2,21)
    x,y=Q[40]; a=math.degrees(math.atan2(y-Q[36][1],x-Q[36][0]))
    o+=f'<g transform="translate({x} {y}) rotate({a:.0f}) scale(1 {side})" filter="url(#sv)"><path d="M-4-8C8-11 16-9 22-7L42-15C46-15 46-10 42-9L27-2L46-2C50-1 50 4 46 4L27 4L41 11C44 14 41 17 37 16L20 11C10 12 2 10-4 8Z" fill="{SK}"/><path d="M8-9C10-18 16-24 20-23C23-21 18-14 18-7Z" fill="{SK}"/><circle cx="8" cy="1" r="4" fill="#a8321f"/></g>'
    return o
def face(x,y,s=1,tilt=0,od='#d33',turn=0):
    H='#1d0c0c'
    return f'''<g transform="translate({x} {y}) rotate({tilt}) scale({s})">
<path d="M-13 30h26l3 34q-16 12-32 0z" fill="{SD}"/><path d="M-37-10C-40-46-18-60 0-60S40-46 37-10C36 6 34 14 30 20H-30C-34 14-36 6-37-10Z" fill="{H}"/>
<path d="M0-46C22-46 33-30 32-6C31 18 16 42 0 44C-16 42-31 18-32-6C-33-30-22-46 0-46Z" fill="{SK}" filter="url(#sv)"/>
<path d="M-33 0C-36-36-20-52 0-53S36-36 33 0C31-20 20-34 0-41C-20-34-31-20-33 0Z" fill="{H}"/>
<path d="M0-56V-30" stroke="{G}" stroke-width="3"/><path d="M0-42C-14-37-26-26-32-8M0-42C14-37 26-26 32-8" stroke="{G}" stroke-width="2.6" fill="none"/><circle cx="0" cy="-30" r="7.5" fill="url(#gd)" stroke="{GD}"/><circle cx="0" cy="-30" r="3.2" fill="#c01838"/>{dots([(-7,-19),(0,-18),(7,-19)],1.8,'#fff4d8')}
<circle cx="{turn}" cy="-10" r="3" fill="#c01838"/>
<g transform="translate({turn} 0)"><path d="M-25-9Q-15-17-5-10M25-9Q15-17 5-10" stroke="{H}" stroke-width="2.8" fill="none" stroke-linecap="round"/>
<path d="M-26 2Q-15-8-4 3Q-15 9-26 2ZM26 2Q15-8 4 3Q15 9 26 2Z" fill="#fffaf2"/><circle cx="-14" cy="1" r="4.6" fill="#38180e"/><circle cx="16" cy="1" r="4.6" fill="#38180e"/><circle cx="-12.500" cy="-.8" r="1.400" fill="#fff"/><circle cx="17.500" cy="-.8" r="1.400" fill="#fff"/>
<path d="M-29 2Q-15-10-4 3M29 2Q15-10 4 3" stroke="{H}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M-26 3Q-15 10-4 4M26 3Q15 10 4 4" stroke="{H}" stroke-width="1.3" fill="none"/>
<path d="M-2 4C-3 10-6 14-4 17Q0 20 5 17" stroke="{SD}" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="-7" cy="18" r="6.500" fill="none" stroke="{G}" stroke-width="1.8"/><circle cx="-7" cy="24.500" r="1.900" fill="#c01838"/><path d="M-13 17Q-24 12-31 8" stroke="{G}" stroke-width="1" fill="none"/>
<path d="M-10 27Q-4 23 0 26Q4 23 11 27Q1 38-10 27Z" fill="#b8223c"/><path d="M-10 27Q1 30 11 27" stroke="#7c1024" stroke-width="1.200" fill="none"/></g>
<ellipse cx="-20" cy="14" rx="7" ry="5" fill="#d8604a" opacity=".28"/><ellipse cx="21" cy="14" rx="7" ry="5" fill="#d8604a" opacity=".28"/>
{''.join(f'<g transform="translate({k*34} 14)"><circle r="6" fill="url(#gd)" stroke="{GD}"/><path d="M-7 8h14l-3 11h-8z" fill="url(#gd)" stroke="{GD}"/>{dots([(-5,23),(0,25),(5,23)],2,"#fff4d8")}</g>' for k in(-1,1))}</g>'''
def lady(c,c2,c3,bl,od,odb,arms,lean=0,tilt=0,swirl=1,pot=False,R=255,turn=0):
    """600 x 800"""
    leaf=lambda k:''  # odhni flying out
    x=300
    fly=f'M252 150C200 190 {150-lean*.3} 250 {110-lean*.5} 372C{92-lean*.5} 430 {60-lean*.5} 470 {38-lean*.6} 500C{110-lean*.4} 512 200 470 236 380L262 300Z'
    fly2=f'M348 150C400 190 {438-lean*.2} 240 {462-lean*.4} 330C{478-lean*.4} 390 {520-lean*.4} 420 {548-lean*.5} 440C{480-lean*.3} 470 400 440 366 370L340 300Z'
    def cloth(d,idn,pts):
        return f'<clipPath id="{idn}"><path d="{d}"/></clipPath><path d="{d}" fill="{od}" filter="url(#vol)"/><g clip-path="url(#{idn})">'+''.join(f'<path d="M{a} 560Q{a+(300-a)*.45:.0f} 330 {300+(a-300)*.12:.0f} 130" stroke="{mix(od,"#1c0614",.3)}" stroke-opacity=".5" stroke-width="5" fill="none"/>' for a in pts)+''.join(f'<circle cx="{20+(i*37+(j%2)*18)}" cy="{170+j*26}" r="3.2" fill="#fff2cc"/><circle cx="{20+(i*37+(j%2)*18)}" cy="{170+j*26}" r="1.2" fill="{odb}"/>' for i in range(16) for j in range(14))+f'<path d="{d}" fill="none" stroke="{odb}" stroke-width="26"/><path d="{d}" fill="none" stroke="{G}" stroke-width="13"/><path d="{d}" fill="none" stroke="#fff0c0" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/></g>'
    uid=f'{abs(hash((c,od,lean,pot)))%99999}'
    back=cloth(fly,'a'+uid,(30,80,130,180))+cloth(fly2,'b'+uid,(420,470,520,570))
    feet=''.join(f'<g transform="translate({300+lean*.5+k*40} 742)"><path d="M-20-22h28l2 24q14 6 12 16h-46q-4-20 4-40z" fill="{SK}" filter="url(#sv)"/><path d="M-22-12h32M-22-5h34" stroke="{G}" stroke-width="5"/>{dots([(-18+i*7,1) for i in range(5)],2.6,G)}</g>' for k in(-1,1))
    torso=f'''<path d="M246 214C262 204 280 202 300 202S338 204 354 214C364 250 352 292 344 336Q300 350 256 336C248 292 236 250 246 214Z" fill="{SK}" filter="url(#sv)"/>
<path d="M244 216C258 204 276 200 284 200Q300 226 316 200C324 200 342 204 356 216C366 246 358 272 352 292Q300 308 248 292C242 272 234 246 244 216Z" fill="{bl}" filter="url(#vol)"/><path d="M250 283Q300 300 350 283L352 293Q300 310 248 293Z" fill="url(#gd)"/>{dots(qd((254,300),(300,316),(346,300),13),2.800,'#fff4d8')}
{''.join(f'<circle cx="{a}" cy="{b}" r="3.6" fill="#fff6da" stroke="{G}" stroke-width="1.500"/>' for a,b in[(268,240),(288,252),(312,252),(332,240),(262,262),(300,272),(338,262),(280,274),(320,274)])}
<path d="M274 200Q300 246 326 200" stroke="{GD}" stroke-width="13" fill="none"/><path d="M274 200Q300 246 326 200" stroke="url(#gd)" stroke-width="10" fill="none"/>{dots(qd((274,202),(300,248),(326,202),11),2.600,'#c01838')}<path d="M264 206Q300 306 336 206" stroke="#fff4d8" stroke-width="4" stroke-dasharray=".1 6" stroke-linecap="round" fill="none"/><path d="M300 252l9 12-9 13-9-13z" fill="url(#gd)" stroke="{GD}"/><circle cx="300" cy="264" r="3.400" fill="#c01838"/>'''
    belt=f'<path d="M250 326Q300 344 350 326V346Q300 364 250 346Z" fill="url(#gd)" stroke="{GD}"/>{dots(qd((258,338),(300,354),(342,338),9),3.600,"#c01838")}'+''.join(f'<path d="M{262+i*11} {350+5*math.sin(i/7*3.14):.0f}v12" stroke="{G}" stroke-width="2"/><circle cx="{262+i*11}" cy="{365+5*math.sin(i/7*3.14):.0f}" r="3.200" fill="url(#gd)"/>' for i in range(8))
    veil=f'<path d="M300 62C346 62 362 92 362 132C362 170 372 196 392 226L350 222C340 190 344 150 338 118C332 92 318 80 300 80S268 92 262 118C256 150 260 190 250 222L208 226C228 196 238 170 238 132C238 92 254 62 300 62Z" fill="{od}" filter="url(#vol)"/><path d="M250 222C260 190 256 150 262 118C268 92 282 80 300 80S332 92 338 118C344 150 340 190 350 222" stroke="{odb}" stroke-width="9" fill="none"/><path d="M250 222C260 190 256 150 262 118C268 92 282 80 300 80S332 92 338 118C344 150 340 190 350 222" stroke="{G}" stroke-width="5" fill="none"/><path d="M250 222C260 190 256 150 262 118C268 92 282 80 300 80S332 92 338 118C344 150 340 190 350 222" stroke="#fff4cc" stroke-width="2.600" stroke-dasharray=".1 7" stroke-linecap="round" fill="none"/>'
    sash=f'<path d="M352 216C330 262 292 312 252 340L262 356C306 330 348 280 368 226Z" fill="{od}" filter="url(#vol)"/><path d="M352 216C330 262 292 312 252 340" stroke="{G}" stroke-width="4" fill="none"/>'
    return f'''<g>{back}{feet}{skirt(300,340,46,672,R,50,c,c2,c3,lean)}{torso}{belt}{sash}<g transform="rotate({tilt} 300 210) translate(300 222) scale(1.2) translate(-300 -212)">{'<g transform="translate(300 74)">'+POT+'</g>' if pot else ''}{face(300,136,1,0,od,turn)}{veil}</g>{arm(arms[0],bl,1)}{arm(arms[1],bl,-1)}</g>'''
POT=f'''<g><ellipse cx="0" cy="-8" rx="34" ry="11" fill="#c01838" stroke="{G}" stroke-width="4"/><path d="M-50-52C-50-84-24-94 0-94S50-84 50-52C50-26 28-14 0-14S-50-26-50-52Z" fill="url(#gd)" filter="url(#vol)" stroke="{GD}"/><path d="M-50-58Q0-38 50-58M-48-42Q0-22 48-42" stroke="#9c1f30" stroke-width="5" fill="none"/>{dots(qd((-46,-50),(0,-30),(46,-50),11),3.400,'#fff6da')}<path d="M-26-90C-24-104-30-106-36-112H36C30-106 24-104 26-90Z" fill="url(#gd)" stroke="{GD}"/>{''.join(f'<path d="M0-108Q{a*.6:.0f}-134 {a}-{b}Q{a*.15:.0f}-138 0-108z" fill="#3f8f4a" stroke="#256332" stroke-width="1.500"/><path d="M0-108Q{a*.5:.0f}-132 {a}-{b}" stroke="#bfe08a" fill="none"/>' for a,b in[(-54,134),(54,134),(-38,164),(38,164)])}<path d="M-22-122C-24-150-10-168 0-178C10-168 24-150 22-122C14-108-14-108-22-122Z" fill="#a0683a" filter="url(#vol)"/><path d="M-6-116q-6-24 6-52M6-116q6-20 0-46" stroke="#d29a64" stroke-width="2.500" fill="none"/></g>'''
L,Rr=(250,226),(350,226)
POSE={'a':[(L,(150,190),(196,64)),(Rr,(440,270),(524,196))],'b':[(L,(170,300),(76,214)),(Rr,(456,180),(398,56))],'c':[(L,(180,150),(238,34)),(Rr,(424,150),(366,34))],'d':[(L,(160,300),(60,268)),(Rr,(440,300),(540,268))],'e':[(L,(160,300),(246,322)),(Rr,(450,190),(420,60))],'k':[(L,(150,190),(222,20)),(Rr,(440,320),(356,330))]}
SET={ # skirt, band, line, blouse, odhni, edge, pose, lean, tilt
'g1':('#d01f3c','#f2a51c','#1f7a4d','#1f7a4d','#f6b21f','#c01838','a',18,-5,2),
'g2':('#e8741c','#a81c46','#f6d23c','#a81c46','#e2356f','#8c1238','b',-18,5,-2),
'g3':('#178a63','#d32a52','#f6b21f','#d32a52','#f39a1f','#a81c46','c',0,0,0),
'g4':('#c4256e','#1d5fa8','#f6c12c','#1d5fa8','#38b0a0','#c4256e','d',14,-4,2),
'g5':('#1f58a6','#e8941c','#d3264a','#e0622a','#e23a52','#f6c12c','e',-14,6,-2),
'h1':('#f2b01c','#c8263c','#2f8f4c','#c8263c','#f07f1c','#a81c46','a',16,-5,2),
'h2':('#f6c838','#e0641c','#c8263c','#e0641c','#d3264a','#f6c12c','b',-16,5,-2),
'h3':('#ee8f1c','#1f7a4d','#f6d23c','#1f7a4d','#f8d24a','#c8263c','c',0,0,0),
'k1':('#c01f3a','#1f7a4d','#f6c12c','#1f7a4d','#e0342f','#8c1238','k',0,0,0)}
def svg(k):
    c,c2,c3,bl,od,odb,p,lean,tilt,turn=SET[k]; vb='0 -40 600 830' if p!='k' else '0 -175 600 965'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{DEF}{lady(c,c2,c3,bl,od,odb,POSE[p],lean,tilt,pot=p=="k",turn=turn,R=255 if p!="k" else 205)}</svg>'
if __name__=='__main__':
    for k in SET: open(f'art2/{k}.svg','w').write(svg(k))
