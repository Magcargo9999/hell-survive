# 선 그림 시트에 어두운 바깥 테두리 한 점 (밝은 방에서도 선이 읽히게) — ln_outline.py <json> <webp> [속 채움 배율] [이름 앞머리...]
import json,sys,numpy as np
from PIL import Image
j,w,f=sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 1; pre=tuple(sys.argv[4:])
J=json.load(open(j)); A=np.array(Image.open(w).convert('RGBA')).astype(np.int32)
for k,v in J.items():
    if v.get('px')!=2 or not v.get('nw') or (pre and not k.startswith(pre)): continue
    for x,y in v['fr']:
        c=A[y:y+v['h'],x:x+v['w']]; a=c[...,3].copy()
        if f!=1: m=(a>0)&(a<150); c[...,3]=np.where(m,np.minimum(170,(a*f).astype(int)),a); a=c[...,3].copy()
        s=np.where(a>=110,a,0); n=np.zeros_like(a); n[1:]=np.maximum(n[1:],s[:-1]); n[:-1]=np.maximum(n[:-1],s[1:]); n[:,1:]=np.maximum(n[:,1:],s[:,:-1]); n[:,:-1]=np.maximum(n[:,:-1],s[:,1:])
        m=(a<70)&(n>0); o=(n*0.62).astype(int); t=np.maximum(a,o); r=np.where(m,o/np.maximum(1,t),0)[...,None]
        c[...,:3]=np.where(m[...,None],c[...,:3]*(1-r)+np.array([9,5,13])*r,c[...,:3]); c[...,3]=np.where(m,t,a)
Image.fromarray(A.astype('uint8')).save(w,lossless=True,quality=100,method=6 if len(A)<9000 else 4); print('outline',w.split('/')[-1])
