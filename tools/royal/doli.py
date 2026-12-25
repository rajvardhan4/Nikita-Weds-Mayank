from royal import *
LB,HD,HN,CF,BD=[D[k] for k in('limb','head','hand','cuff','body')]
def man(x,c,c2,sash,t1,t2,back=False):
    b=f'''{BD(c,c2,sash,'')}{HD(152,86,t1,t2)}'''
    return f'<g transform="translate({x} 0)">{b}</g>'
def grip(x,c): return f'''<g transform="translate({x} 0)">{LB('M122 156C108 196 150 204 184 158',c,24)}{CF(180,164,-50)}{HN(188,152,10)}</g>'''
pole='M8 156C250 156 330 118 550 118S850 156 1092 156'
sw=lambda x0,x1,y,n,d:''.join(f'<path d="M{x0+(x1-x0)*i/n:.0f} {y}q{(x1-x0)/n/2:.1f} {d} {(x1-x0)/n:.1f} 0" fill="none" stroke="#f39a1c" stroke-width="7" stroke-dasharray=".1 7" stroke-linecap="round"/>' for i in range(n))
bride=f'''<g transform="translate(280 158) scale(.66)"><path d="M-62 116C-66 70-44 42 0 36C44 42 66 70 62 116Z" fill="#c81f56" filter="url(#vol)"/>{dots(qd((-24,52),(0,98),(24,52),11),3.6,G)}<g>{face(0,0,1,0,'#c81f3c',2)}<path d="M0-66C44-66 54-34 52 2C50 40 60 74 66 116L36 116C38 70 40 30 34-12C28-36 14-46 0-46S-28-36-34-12C-40 30-38 70-36 116L-66 116C-60 74-50 40-52 2C-54-34-44-66 0-66Z" fill="#d01f3c" filter="url(#vol)"/><path d="M-36 116C-38 70-40 30-34-12C-28-36-14-46 0-46S28-36 34-12C40 30 38 70 36 116" stroke="{G}" stroke-width="6" fill="none"/></g></g>'''
box=f'''<g transform="translate(144 -14) scale(1.45)"><path d="M182 92h196v142H182z" fill="#5a1a34"/>{bride}
<path d="M190 234V100H262C250 150 232 196 190 222ZM370 234V100H298C310 150 328 196 370 222Z" fill="#f0a91c" stroke="{G}" stroke-width="2.5" filter="url(#vol)"/>
<path d="M172 88C176 40 230 24 280 14C330 24 384 40 388 88Z" fill="#c9284a" stroke="{G}" stroke-width="4" filter="url(#vol)"/><path d="M226 88C228 50 254 28 280 14C306 28 332 50 334 88Z" fill="#f0a91c" stroke="{G}" stroke-width="3"/><path d="M280 14V88" stroke="{G}" stroke-width="2.5"/><path d="M280 16l-6-9 6-12 6 12z" fill="url(#gd)" stroke="{GD}"/>
<path d="M170 86h220v14H170z" fill="url(#gd)" stroke="{GD}"/>{sw(176,384,102,7,22)}<path d="M184 100v106M376 100v106" stroke="{GD}" stroke-width="10"/><path d="M184 100v106M376 100v106" stroke="url(#gd)" stroke-width="7"/>
<path d="M172 204h216v34H172z" fill="#126248" stroke="{G}" stroke-width="5" filter="url(#vol)"/>{''.join(flower(192+i*25.2,221,9,"#f6c038" if i%2 else "#e2356f","#fff6da") for i in range(8))}{''.join(f'<path d="M{180+i*18.2:.0f} 240v9" stroke="{G}" stroke-width="2.5"/><circle cx="{180+i*18.2:.0f}" cy="253" r="5" fill="{["#c9284a","#f39a1c","#1f8f6a"][i%3]}"/>' for i in range(12))}</g>'''
rv=lambda x:rich(viv(x))
M=[(-70,'#fdf0d6','#e4d2ae','#d9808a','#ee9d8a','#d9808a'),(52,'#8fc0ae','#5e9d88','#f3c36b','#f3c36b','#e08e5a'),(724,'#f3c36b','#e08e5a','#d9808a','#d9808a','#c9626e'),(846,'#fdf0d6','#e4d2ae','#8fc0ae','#ee9d8a','#d9808a')]
body_=''.join(rv(man(*m)) for m in M); grips=''.join(rv(grip(m[0],m[1])) for m in M)
P_=f'<path d="{pole}" fill="none" stroke="#6b3a1e" stroke-width="19" stroke-linecap="round"/><path d="{pole}" fill="none" stroke="#a8683c" stroke-width="12" stroke-linecap="round"/><path d="{pole}" fill="none" stroke="{G}" stroke-width="4" stroke-dasharray="16 12"/><circle cx="10" cy="156" r="13" fill="url(#gd)" stroke="{GD}"/><circle cx="1090" cy="156" r="13" fill="url(#gd)" stroke="{GD}"/>'
open('art2/doli.svg','w').write(wrap('-4 -30 1108 464',body_+P_+box+grips))
