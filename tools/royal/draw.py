import random, math
W='/home/user/Nikita-Weds-Mayank/art/'
G='#e2b04a'; D='#5a1420'
def dots(pts,r,c): return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>' for x,y in pts)
def quad(p0,p1,p2,n): return [((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in [i/(n-1) for i in range(n)]]
# ---------------- camel (one hump), walking right
def leg(x,y,dx,c,cls):
    return f'<g class="{cls}"><path d="M{x-13} {y}C{x-12} {y+38} {x-7+dx/2} {y+52} {x-6+dx/2} {y+66}C{x-7+dx} {y+92} {x-6+dx} {y+108} {x-8+dx} {y+126}L{x+13+dx} {y+126}C{x+13+dx} {y+118} {x+5+dx} {y+116} {x+4+dx} {y+108}C{x+4+dx} {y+92} {x+7+dx/2} {y+78} {x+7+dx/2} {y+64}C{x+9+dx/2} {y+48} {x+15} {y+30} {x+15} {y}Z" fill="{c}"/><path d="M{x-6+dx} {y+104}h10M{x-6+dx} {y+109}h10" stroke="{G}" stroke-width="3"/></g>'
C='#dcb383';C2='#c59a6a'
camel=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 330"><style>
.a,.b{{animation:s 1.5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 0}}.b{{animation-direction:alternate-reverse}}@keyframes s{{from{{transform:rotate(9deg)}}to{{transform:rotate(-9deg)}}}}
.n{{animation:n 1.5s ease-in-out infinite alternate;transform-origin:240px 190px}}@keyframes n{{to{{transform:rotate(2.5deg)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
{leg(98,196,-6,C2,'b')}{leg(222,196,8,C2,'a')}
<path d="M62 176C48 190 50 214 46 232" stroke="{C2}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M46 228l-7 20h13z" fill="#d4848c"/>
<path d="M58 182C58 150 84 136 108 132C122 96 140 82 154 82C172 82 186 104 200 130C222 134 240 142 246 160C250 190 238 214 214 214C180 222 130 220 96 214C70 210 58 200 58 182Z" fill="{C}"/>
{leg(84,194,8,C,'a')}{leg(208,196,-6,C,'b')}
<g class="n"><path d="M214 146C246 172 262 160 268 128C272 104 276 84 288 74C296 64 312 64 322 72C334 78 346 84 345 92C344 100 330 100 318 98C306 98 302 108 299 126C294 170 270 206 226 208Z" fill="{C}"/>
<path d="M286 76l-3-15 13 9z" fill="{C2}"/><circle cx="309" cy="79" r="3" fill="#2a1208"/><path d="M344 92c-6 3-14 2-20 1" stroke="#6b3d18" stroke-width="1.8" fill="none"/>
<path d="M322 71l4 28M296 69c0 12 10 26 28 25M296 69l28 9" stroke="#d9808a" stroke-width="4" fill="none"/>{dots([(322,72),(325,96),(296,70),(310,90)],3.2,G)}
<path d="M290 72c4-12 8-16 12-24 4 8 6 14 6 20z" fill="#d9808a" stroke="{G}" stroke-width="2"/>
<path d="M271 112q16 10 30 4M266 134q18 12 32 4M254 160q22 14 36 2" stroke="#d9808a" stroke-width="6" fill="none"/><path d="M271 112q16 10 30 4M266 134q18 12 32 4M254 160q22 14 36 2" stroke="{G}" stroke-width="2.4" stroke-dasharray="1 5" stroke-linecap="round" fill="none"/>
<circle cx="277" cy="180" r="7" fill="{G}"/><path d="M277 187v5" stroke="#6b3d18" stroke-width="2"/></g>
<path d="M104 134C120 98 138 80 154 80C172 80 188 104 204 132L212 196Q158 214 98 196Z" fill="#d9808a" stroke="{G}" stroke-width="4"/>
<path d="M112 146Q156 158 202 144L207 184Q158 200 104 184Z" fill="#8fc0ae" stroke="{G}" stroke-width="2.5"/>
{''.join(f'<path d="M{x} {y-11}l8 11-8 11-8-11z" fill="{G}"/><circle cx="{x}" cy="{y}" r="3.4" fill="#d9808a"/>' for x,y in [(122,168),(145,172),(168,172),(190,167)])}
{''.join(f'<path d="M{100+i*10.2:.0f} {197+6*math.sin(i/11*3.14):.0f}v9" stroke="{G}" stroke-width="2"/><circle cx="{100+i*10.2:.0f}" cy="{209+6*math.sin(i/11*3.14):.0f}" r="4" fill="{"#f6bd86" if i%2 else "#d9808a"}"/>' for i in range(12))}
<g><path d="M136 92C132 66 138 48 154 46C170 48 176 66 174 92C162 98 148 98 136 92Z" fill="#f3e6cb" stroke="{G}" stroke-width="2"/><path d="M160 88C178 90 186 108 186 126l-14 2C168 112 156 104 146 98z" fill="#efe0bf"/><path d="M168 126h22q2 6-4 7h-18z" fill="#b9727a"/>
<path d="M166 60C182 66 192 74 206 78" stroke="#b9774a" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M160 54C172 58 180 64 188 70" stroke="#f3e6cb" stroke-width="12" stroke-linecap="round"/>
<path d="M136 74q20 10 38 2v8q-20 8-38-2z" fill="#d9808a"/><circle cx="157" cy="34" r="12.5" fill="#b9774a"/><path d="M160 40q7-4 11 1" stroke="#22100a" stroke-width="3.4" fill="none" stroke-linecap="round"/><circle cx="163" cy="32" r="1.6" fill="#22100a"/>
<path d="M142 30C140 12 152 6 162 8C174 10 176 20 171 27C160 24 152 26 142 30Z" fill="#ee9c7e"/><path d="M144 24q14-12 28-6M148 16q12-8 24-2" stroke="{G}" stroke-width="2" fill="none"/><path d="M143 28c-10 8-12 20-8 32" stroke="#ee9c7e" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M206 78C240 96 266 96 300 90" stroke="#d9808a" stroke-width="2" fill="none"/></g></svg>'''
open(W+'camel.svg','w').write(camel)
# ---------------- doli with four bearers
def bearer(x,c,sh,cls):
    return f'''<g transform="translate({x} 0)"><g class="{cls}"><path d="M-6 232L-12 292" stroke="#f0e2c4" stroke-width="12" stroke-linecap="round"/><path d="M-20 296h18q3 6-2 7h-16z" fill="#b9727a" transform="translate(3 0)"/></g><g class="{'a' if cls=='b' else 'b'}"><path d="M7 232L12 292" stroke="#f7ecd4" stroke-width="12" stroke-linecap="round"/><path d="M4 296h18q3 6-2 7h-16z" fill="#b9727a" transform="translate(2 0)"/></g>
<path d="M-15 158C-18 190 -24 220 -30 244Q0 256 31 244C24 220 17 190 14 158Z" fill="{c}"/><path d="M-29 238Q0 250 30 238" stroke="{G}" stroke-width="5" fill="none"/><path d="M-10 190L-18 240M0 192V244M10 190L18 240" stroke="#0003" stroke-width="2"/>
<path d="M-16 184h31v9h-31z" fill="{sh}"/><path d="M6 164C22 158 24 142 12 130" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/><circle cx="12" cy="129" r="6" fill="#b9774a"/>
<path d="M-4 146h9v14h-9z" fill="#a5673d"/><circle cx="2" cy="137" r="13" fill="#b9774a"/><path d="M4 143q7-4 11 1" stroke="#22100a" stroke-width="3.2" fill="none" stroke-linecap="round"/><circle cx="8" cy="135" r="1.6" fill="#22100a"/>
<path d="M-13 133C-15 114 -2 108 8 111C20 114 20 123 16 130C6 126 -4 128 -13 133Z" fill="{sh}"/><path d="M-11 127q14-12 27-5M-7 119q12-8 23-1" stroke="{G}" stroke-width="2" fill="none"/></g>'''
swag=lambda x0,x1,y,n,d:''.join(f'<path d="M{x0+(x1-x0)*i/n:.0f} {y}q{(x1-x0)/n/2:.1f} {d} {(x1-x0)/n:.1f} 0" fill="none" stroke="#f3b765" stroke-width="5" stroke-dasharray=".1 5.5" stroke-linecap="round"/>' for i in range(n))
doli=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 312"><style>.a,.b{{animation:s .75s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 0}}.b{{animation-direction:alternate-reverse}}@keyframes s{{from{{transform:rotate(10deg)}}to{{transform:rotate(-10deg)}}}}.d{{animation:d .75s ease-in-out infinite alternate}}@keyframes d{{to{{transform:translateY(3px)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
{bearer(95,'#e9dcc0','#ee9c7e','a')}{bearer(515,'#e9dcc0','#e59abb','a')}
<g class="d"><path d="M8 122C120 122 150 92 280 92S440 122 552 122" fill="none" stroke="#a87850" stroke-width="13" stroke-linecap="round"/><path d="M8 120C120 120 150 90 280 90S440 120 552 120" fill="none" stroke="{G}" stroke-width="3"/><circle cx="8" cy="122" r="9" fill="{G}"/><circle cx="552" cy="122" r="9" fill="{G}"/>
<path d="M172 88C176 40 230 24 280 14C330 24 384 40 388 88Z" fill="#d9808a" stroke="{G}" stroke-width="4"/><path d="M226 88C228 50 254 28 280 14C306 28 332 50 334 88M280 14V88" stroke="{G}" stroke-width="2.5" fill="none"/><path d="M280 14l-6-8 6-10 6 10z" transform="translate(0 4)" fill="{G}"/>
<path d="M182 92h196v142H182z" fill="#e8b7b5"/><path d="M206 234V150C206 122 240 108 280 98C320 108 354 122 354 150V234Z" fill="#a8636c"/>
<path d="M250 234C244 190 250 160 262 146C268 130 292 130 298 146C310 160 316 190 310 234Z" fill="#d8596e"/><path d="M262 146C268 130 292 130 298 146C306 156 311 176 312 200" fill="none" stroke="{G}" stroke-width="3.5"/><path d="M268 150C270 140 290 140 292 150C294 166 286 176 280 176S266 166 268 150Z" fill="#c98a5e"/><path d="M268 152q12-14 24 0v-8q-12-12-24 0z" fill="#22100a"/><circle cx="280" cy="150" r="2.4" fill="{G}"/><path d="M273 158q3-2 5 0M282 158q3-2 5 0" stroke="#22100a" stroke-width="1.6" fill="none"/><path d="M277 168q3 2 6 0" stroke="#d9808a" stroke-width="2" fill="none"/>{dots(quad((266,186),(280,202),(294,186),7),2.6,G)}
<path d="M206 234V150C206 128 226 116 250 108C244 150 236 190 206 214ZM354 234V150C354 128 334 116 310 108C316 150 324 190 354 214Z" fill="#f6bd86" stroke="{G}" stroke-width="2.5"/>
<path d="M172 88h216v12H172z" fill="{G}"/>{swag(176,384,101,7,26)}<path d="M174 206h212v30H174z" fill="#d4848c" stroke="{G}" stroke-width="4"/>{''.join(f'<path d="M{190+i*22.5:.0f} 212l8 9-8 9-8-9z" fill="{G}"/>' for i in range(9))}
<path d="M184 100v106M376 100v106" stroke="{G}" stroke-width="7"/>{''.join(f'<path d="M{182+i*17.8:.0f} 238v8" stroke="{G}" stroke-width="2"/><circle cx="{182+i*17.8:.0f}" cy="250" r="4.5" fill="{"#f6bd86" if i%2 else G}"/>' for i in range(12))}</g>
{bearer(45,'#f5ead0','#8fc0ae','b')}{bearer(465,'#f5ead0','#ee9c7e','b')}</svg>'''
open(W+'doli.svg','w').write(doli)
# ---------------- ghoomar dancer
def dancer(sk,sk2,od,name,flip):
    folds=''.join(f'<path d="M{150+(i-5)*4.2:.0f} 176Q{150+(i-5)*13:.0f} 250 {150+(i-5)*25.5:.0f} {330-abs(i-5)**2*1.35:.0f}" stroke="#0002" stroke-width="3" fill="none"/>' for i in range(11))
    hem=quad((18,300),(150,366),(282,300),25)
    but=''.join(f'<path d="M{x:.0f} {y-26:.0f}l5 7-5 7-5-7z" fill="{G}"/>' for x,y in hem[1:-1:2])
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 372"><style>.k{{animation:k 2.4s ease-in-out infinite alternate;transform-origin:150px 176px}}@keyframes k{{from{{transform:skewX(-5deg) scaleX(.95)}}to{{transform:skewX(5deg) scaleX(1.03)}}}}.t{{animation:t 2.4s ease-in-out infinite alternate;transform-origin:150px 180px}}@keyframes t{{from{{transform:rotate(-3deg)}}to{{transform:rotate(3deg)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<path d="M134 330l-4 26h18l2-26zM160 330l6 26h18l-8-26z" fill="#b9774a"/><path d="M129 352h20M165 352h20" stroke="{G}" stroke-width="5"/>
<g class="t"><path d="M128 66C92 96 76 150 62 226C88 236 110 214 124 180Z" fill="{od}" stroke="{G}" stroke-width="3"/><path d="M172 66C204 92 222 130 236 196C214 206 190 200 176 176Z" fill="{od}" stroke="{G}" stroke-width="3"/></g>
<g class="k"><path d="M128 172C104 214 58 268 14 300Q150 368 286 300C242 268 196 214 172 172Z" fill="{sk}"/>{folds}<path d="M60 262Q150 306 240 262" stroke="{sk2}" stroke-width="13" fill="none"/><path d="M60 254Q150 298 240 254M58 270Q150 316 242 270" stroke="{G}" stroke-width="2.6" fill="none"/><path d="M30 288Q150 346 270 288L286 300Q150 368 14 300Z" fill="{sk2}"/><path d="M29 288Q150 346 271 288" stroke="{G}" stroke-width="3.5" fill="none"/><path d="M14 300Q150 368 286 300" stroke="{G}" stroke-width="6" fill="none"/>{but}{dots([(x,y-62) for x,y in hem[6:-6:2]],2.6,G)}</g>
<g class="t"><path d="M130 118C126 142 128 160 126 178Q150 190 174 178C172 160 174 142 170 118C160 108 140 108 130 118Z" fill="{sk2}"/><path d="M127 166Q150 176 173 166L174 180Q150 192 126 180Z" fill="{G}"/><path d="M140 106h20l4 14q-14 12-28 0z" fill="#c98a5e"/>{dots(quad((136,116),(150,138),(164,116),9),2.7,G)}
<path d="M134 124C104 122 92 96 100 58" stroke="#c98a5e" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M134 124C122 123 112 118 106 108" stroke="{sk2}" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M100 60C98 48 104 40 110 32M100 58C96 48 98 40 100 30" stroke="#c98a5e" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M93 74l14 2M94 68l13 2M95 81l13 1" stroke="#f7ecd4" stroke-width="4"/><circle cx="101" cy="55" r="2.6" fill="#d9808a"/>
<path d="M166 124C190 132 212 140 232 126" stroke="#c98a5e" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M166 124C178 129 188 133 197 134" stroke="{sk2}" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M231 127C242 122 248 116 252 108M231 127C243 125 250 122 258 118" stroke="#c98a5e" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M212 129l3 14M218 127l4 13M206 130l2 14" stroke="#f7ecd4" stroke-width="4"/>
<path d="M124 82C122 50 136 40 150 40S178 50 176 82C178 100 172 112 170 118L130 118C128 112 122 100 124 82Z" fill="{od}"/><path d="M150 50C168 50 171 66 169 82C167 98 158 108 150 108S133 98 131 82C129 66 132 50 150 50Z" fill="#c98a5e"/><path d="M130 80C128 58 140 50 150 50S172 58 170 80C166 66 158 60 150 58C142 60 134 66 130 80Z" fill="#22100a"/>
<path d="M124 118C116 92 122 40 150 40S184 92 176 118" fill="none" stroke="{G}" stroke-width="4"/><path d="M150 48v14" stroke="{G}" stroke-width="2.4"/><circle cx="150" cy="65" r="4.6" fill="{G}"/><circle cx="150" cy="65" r="2" fill="#d9808a"/><circle cx="150" cy="75" r="1.8" fill="#d9808a"/>
<path d="M136 80q5-5 10 0M154 80q5-5 10 0" stroke="#22100a" stroke-width="2" fill="none"/><path d="M137 84q4 3 9 0M154 84q5 3 9 0" stroke="#22100a" stroke-width="2.4" fill="none"/><path d="M150 84v7l3 1" stroke="#a5673d" stroke-width="1.6" fill="none"/><circle cx="145" cy="92" r="4" fill="none" stroke="{G}" stroke-width="1.6"/><path d="M145 98q5 4 10 0" stroke="#d9808a" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="130" cy="94" r="3.4" fill="{G}"/><circle cx="170" cy="94" r="3.4" fill="{G}"/></g></svg>'''
    open(W+name+'.svg','w').write(svg)
dancer('#eda0a8','#c9697a','#f6bd86','ghoomar1',0); dancer('#f6d48c','#e58f74','#eda0a8','ghoomar2',0); dancer('#d9b4dc','#86b9a5','#f8dc9c','ghoomar3',0)
# ---------------- Mehrangarh on its rock, above the blue city
random.seed(7)
L='#f3d2ae';M='#e9bd97';K='#bd8a6b'
s=[]
def rect(x,y,w,h,f,e=''): s.append(f'<path d="M{x:.0f} {y:.0f}h{w:.0f}v{h:.0f}h-{w:.0f}z" fill="{f}"{e}/>')
def merlon(x,y,w,f):
    n=max(2,round(w/11)); st=w/n
    s.append(f'<path d="'+''.join(f'M{x+i*st+1:.1f} {y}v-6q{st/2-1:.1f}-7 {st-2:.1f} 0v6z' for i in range(n))+f'" fill="{f}"/>')
def win(x,y,w,h,c='#a06a55'): return f'M{x:.1f} {y+h:.1f}v-{h*.6:.1f}q0-{h*.4:.1f} {w/2:.1f}-{h*.4:.1f}t{w/2:.1f} {h*.4:.1f}v{h*.6:.1f}z'
def chhatri(x,y,w,f=L):
    s.append(f'<path d="M{x-w*.42:.1f} {y}v-{w*.5:.1f}M{x-w*.14:.1f} {y}v-{w*.5:.1f}M{x+w*.14:.1f} {y}v-{w*.5:.1f}M{x+w*.42:.1f} {y}v-{w*.5:.1f}" stroke="{f}" stroke-width="{w*.09:.1f}"/><path d="M{x-w*.62:.1f} {y-w*.48:.1f}h{w*1.24:.1f}l-{w*.14:.1f}-{w*.1:.1f}h-{w*.96:.1f}z" fill="{K}"/><path d="M{x-w*.44:.1f} {y-w*.58:.1f}C{x-w*.5:.1f} {y-w*.95:.1f} {x-w*.12:.1f} {y-w*1.08:.1f} {x:.1f} {y-w*1.3:.1f}C{x+w*.12:.1f} {y-w*1.08:.1f} {x+w*.5:.1f} {y-w*.95:.1f} {x+w*.44:.1f} {y-w*.58:.1f}z" fill="{f}"/><path d="M{x:.1f} {y-w*1.25:.1f}v-{w*.28:.1f}" stroke="{G}" stroke-width="2"/>')
def palace(x,y,w,h,f,rows,cols):
    rect(x,y,w,h,f); merlon(x,y,w,f); rect(x+w*.82,y,w*.18,h,'#7a3a2022')
    s.append(f'<path d="M{x-4:.0f} {y+8:.0f}h{w+8:.0f}l-4-6h-{w:.0f}z" fill="{K}"/>')
    cw=w/cols; rh=(h-22)/rows; d='';j=''
    for r in range(rows):
        for c in range(cols):
            X=x+c*cw;Y=y+18+r*rh
            if (c%2==0 and r<rows-1):
                j+=f'<path d="M{X+cw*.1:.1f} {Y+rh*.18:.1f}q{cw*.4:.1f}-{rh*.32:.1f} {cw*.8:.1f} 0v{rh*.56:.1f}l-{cw*.16:.1f} {rh*.14:.1f}h-{cw*.48:.1f}l-{cw*.16:.1f}-{rh*.14:.1f}z" fill="#fbe5c8" stroke="{K}" stroke-width=".8"/>'
                d+=win(X+cw*.2,Y+rh*.26,cw*.17,rh*.3)+win(X+cw*.42,Y+rh*.22,cw*.17,rh*.34)+win(X+cw*.64,Y+rh*.26,cw*.17,rh*.3)
            else: d+=win(X+cw*.34,Y+rh*.26,cw*.32,rh*.42)
        d and s.append(f'<path d="M{x:.0f} {y+18+(r+1)*rh-3:.0f}h{w:.0f}" stroke="{K}" stroke-width="1.4" opacity=".6"/>')
    s.append(j+f'<path d="{d}" fill="#a06a55"/>')
def bastion(x,y,w,h,f):
    s.append(f'<path d="M{x} {y}h{w}l{w*.09:.0f} {h}h-{w*1.18:.0f}z" fill="{f}"/><path d="M{x+w*.72:.0f} {y}h{w*.28:.0f}l{w*.09:.0f} {h}h-{w*.3:.0f}z" fill="#7a3a2033"/>'); merlon(x-2,y,w+4,f)
    s.append(f'<path d="M{x-2} {y+9}h{w+4}M{x-2} {y+14}h{w+4}" stroke="{K}" stroke-width="1.5" opacity=".7"/>')
palace(250,150,150,150,'#eec6a2',4,7);palace(560,128,150,170,'#eec6a2',5,7);palace(740,170,170,140,'#e8bb96',4,8)
palace(385,96,190,200,L,5,8);palace(690,196,120,120,L,3,5);palace(180,204,110,110,'#eec6a2',3,5)
for x,y,w in [(410,90,26),(480,90,38),(552,90,26),(590,122,22),(680,122,22),(265,144,22),(385,144,20),(760,164,22),(890,164,22),(196,198,20)]: chhatri(x,y,w)
rect(120,282,860,150,M)
merlon(120,282,860,M)
for i,x in enumerate([110,232,352,470,600,724,846,948]): bastion(x,272-(i%2)*8,64,150+(i*37%30),[M,'#e3b38c'][i%2])
# rock
s.append('<path d="M0 520V452C40 438 70 410 108 396C160 380 210 404 262 388C330 380 380 402 440 390C520 378 580 400 650 388C720 380 780 402 850 390C910 384 960 398 1004 414C1040 430 1060 446 1080 452V520Z" fill="#cda088"/>')
for i in range(70):
    x=random.randint(70,1010);y=random.randint(400,440)
    s.append(f'<path d="M{x} {y}l{random.randint(-10,10)} {random.randint(24,60)}" stroke="{random.choice(["#b98a72","#dcb49c","#c4957c"])}" stroke-width="{random.randint(2,7)}" opacity=".7"/>')
# blue city
for row,(y0,cs) in enumerate([(462,['#b9cfe6','#c6d9ec','#adc6e0','#f3e6d0']),(492,['#cadcee','#b0c8e2','#d5e4f2','#f8ecd9','#bcd1e8']),(524,['#a8c2de','#bfd4ea','#cfe0f0','#f5e8d3','#b4cbe4'])]):
    x=-10
    while x<1090:
        w=random.randint(34,66);y=y0+random.randint(-14,10);c=random.choice(cs)
        rect(x,y,w,130,c); rect(x-1,y-3,w+2,5,'#ffffff55'); rect(x+w*.78,y,w*.22,130,'#1c355522')
        d=''.join(win(x+w*(.14+.3*i),y+14,w*.15,15) for i in range(2 if w<48 else 3)); s.append(f'<path d="{d}" fill="{random.choice(["#7f9dc0","#fff1c4","#7f9dc0"])}"/>')
        x+=w-2
open(W+'fort.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 580" preserveAspectRatio="xMidYMax slice">{"".join(s)}</svg>')
