"""이펙트 미리보기: python3 core_prev.py <specs.json> <출력.png> [배율] [이름,이름…]"""
import json,subprocess,sys,os
from PIL import Image,ImageDraw
spec,out,sc=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 3
only=set(sys.argv[4].split(',')) if len(sys.argv)>4 else None
S=[s for s in json.load(open(spec)) if not only or s['name'] in only]; json.dump(S,open('/tmp/sp.json','w'))
D=os.path.dirname(os.path.abspath(__file__)); subprocess.run(f'cp {D}/hs/*.js ~/ext/pixelfx/src/fx/hs/ && cp {D}/export.mjs ~/ext/hsfx/ && cd ~/ext/hsfx && rm -rf /tmp/rawprev && node export.mjs /tmp/sp.json /tmp/rawprev',shell=True,check=True)
R=[]
for m in json.load(open('/tmp/rawprev/meta.json')):
    im=Image.frombytes('RGBA',(m['w'],m['h']*m['n']),open(f"/tmp/rawprev/{m['name']}.rgba",'rb').read()); n=min(m['n'],max(3,1000//((m['w']+4)*sc)))
    r=Image.new('RGB',((m['w']+4)*sc*n,m['h']*sc+14),(46,40,48)); ImageDraw.Draw(r).text((2,1),f"{m['name']} {m['w']}x{m['h']} {m['n']}f",fill='yellow')
    for k in range(n):
        i=round(k*(m['n']-1)/max(1,n-1)); f=im.crop((0,i*m['h'],m['w'],(i+1)*m['h'])).resize((m['w']*sc,m['h']*sc),0); r.paste(f,(k*(m['w']+4)*sc,14),f)
    R.append(r)
rows=[];cur=[]
for r in R:
    if cur and sum(c.width for c in cur)+r.width>2000: rows.append(cur);cur=[]
    cur.append(r)
rows.append(cur); M=Image.new('RGB',(2000,sum(max(c.height for c in q)+4 for q in rows)),(20,16,20)); y=0
for q in rows:
    x=0
    for c in q: M.paste(c,(x,y)); x+=c.width+6
    y+=max(c.height for c in q)+4
M.save(out); print(M.size)
