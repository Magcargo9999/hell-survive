import json, numpy as np, sys, os
from PIL import Image
RAW=sys.argv[2] if len(sys.argv)>2 else '/root/ext/hsfx/raw'; NAME=sys.argv[3] if len(sys.argv)>3 else 'pfx'; W=int(sys.argv[4]) if len(sys.argv)>4 else 2048
M=json.load(open(RAW+'/meta.json'))
x=y=rowh=0; items=[]
if os.environ.get('SORT'): M.sort(key=lambda m:-m['h'])   # 키 큰 것부터 놓아 빈 자리를 줄인다
for m in M:
    a=np.fromfile(f"{RAW}/{m['name']}.rgba",np.uint8).reshape(m['n'],m['h'],m['w'],4)
    a=a.copy().astype(np.float32)
    h,w=m['h'],m['w']; E=max(6,int(min(w,h)*0.12))
    fx=np.clip(np.minimum(np.arange(w),w-1-np.arange(w))/E,0,1); fy=np.clip(np.minimum(np.arange(h),h-1-np.arange(h))/E,0,1)
    if not os.environ.get('NOFADE'): a[...,3]*=np.minimum.outer(fy,fx)[None]   # 칸 가장자리에서 빛이 네모로 잘리지 않게 (NOFADE=1이면 안 함 — 모양이 칸 끝까지 닿는 칼날·구슬 등)
    a=a.astype(np.uint8); a[a[...,3]<10]=0
    fr=[]
    for i in range(m['n']):
        if x+m['w']>W: x=0; y+=rowh+1; rowh=0
        fr.append([x,y]); items.append((a[i],x,y)); x+=m['w']+1; rowh=max(rowh,m['h'])
    m['fr']=fr
H=y+rowh
im=Image.new('RGBA',(W,H))
for a,x,y in items: im.paste(Image.fromarray(a,'RGBA'),(x,y))
out=sys.argv[1]
im.save(out+'/'+NAME+'.webp',lossless=True,quality=100,method=int(os.environ.get('METHOD','6')))
json.dump({m['name']:{**({'im':m['im']} if m.get('im') else {}),'w':m['w'],'h':m['h'],'ox':m['ox'],'oy':m['oy'],'fps':m['fps'],'fr':m['fr']} for m in M},open(out+'/'+NAME+'.json','w'),separators=(',',':'))
print(W,H)
