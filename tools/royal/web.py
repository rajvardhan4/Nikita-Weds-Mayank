from PIL import Image
import os
A='/home/user/Nikita-Weds-Mayank/art/'; S='/tmp/claude-0/s/373090035784/scratchpad/art2/'
n={'g1':'lady-1','g2':'lady-2','g3':'lady-3','g4':'lady-4','g5':'lady-5','h1':'haldi-1','h2':'haldi-2','h3':'haldi-3','k1':'kalash','elephant':'elephant','groom':'groom','umbrella':'umbrella','dhol':'dhol','sheh':'shehnai','manj':'manjira','bearer':'bearer','camel':'camel','urli':'marigold','haldi':'haldi-pot','haveli':'haveli','garden':'garden'}
t=0
for k,v in n.items():
    i=Image.open(S+k+'.png'); i.save(A+v+'.webp',quality=88,method=6,alpha_quality=92); z=os.path.getsize(A+v+'.webp'); t+=z; print(v,i.size,z//1024,end=' | ')
print('\nKB',t//1024)
