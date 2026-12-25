from royal import *
s=C['camel']; s=re.sub(r'<style>.*?</style>','',s,flags=re.S); s=re.sub(r'^<svg[^>]*>|</svg>$','',s.strip())
a=s.index('<circle cx="157" cy="34" r="12.5"'); b=s.index('<path d="M206 78C240 96'); 
s=s[:a]+D['head'](156,30,'#ee9d8a','#d9808a',.52)+dots(qd((143,50),(156,72),(170,50),9),2.4,'#5e9d88')+dots(qd((146,50),(156,64),(167,50),7),1.9,'#ffffff')+s[b:]
open('art2/camel.svg','w').write(wrap('30 -14 325 350',rich(viv(s).replace('#d4848c','#c9284a'))))
