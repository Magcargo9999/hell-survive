# 받은 도트 이펙트의 찌꺼기만 지운다 (가리기만, 색·모양은 그대로) → *_c.webp
import sys,os,numpy as np
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../src/assets/')
B=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64
def dith(a,k):   # k(0~1)보다 바둑무늬 값이 크면 지운다 — 네모난 끝이 점으로 흩어진다
    h,w=k.shape; a[...,3]=np.where(np.tile(B,(h//8+1,w//8+1))[:h,:w]<k,a[...,3],0); return a
sv=lambda a,p: Image.fromarray(a).save(R+p,lossless=True,quality=100,method=6)
# 칠흑의 화살: 아래 테두리 선·글자 자국 줄을 지우고, 화살 둘레 타원 밖은 점으로 흩뜨린다
a=np.array(Image.open(R+'skin/skelF_arrow.webp').convert('RGBA')); h,w=a.shape[:2]; a[132:]=0
y,x=np.mgrid[0:h,0:w]; e=np.sqrt(((x-w*0.52)/(w*0.5))**2+((y-54)/(66))**2); k=np.clip((1.02-e)/0.42,0,1); k=np.where((abs(y-54)<9)&(x>6),1,k); sv(dith(a,k),'skin/skelF_arrow_c.webp')
# 화염 줄기: 위아래 테두리 줄
f=np.array(Image.open(R+'opt/flmfx.webp').convert('RGBA')); s=f[124:216,0:435]; hh=s.shape[0]; yy=np.minimum(np.arange(hh),hh-1-np.arange(hh))[:,None]; xx=(434-np.arange(435))[None]
k=np.clip((yy-2)/9,0,1)*np.clip((xx-2)/16,0,1); f[124:216,0:435]=dith(s.copy(),k); sv(f,'opt/flmfx_c.webp')
# 수호령: 오른쪽이 잘린 두 마리의 끝을 점으로
g=np.array(Image.open(R+'gg/gg.webp').convert('RGBA'))
for X,Y,W,H in ((584,585,122,125),(708,585,124,122),(834,585,118,125)):
    s=g[Y:Y+H,X:X+W]; d=np.minimum(np.arange(W),W-1-np.arange(W))[None].repeat(H,0); v=np.minimum(np.arange(H),H-1-np.arange(H))[:,None].repeat(W,1); g[Y:Y+H,X:X+W]=dith(s.copy(),np.clip((np.minimum(d,v)+1)/9,0,1))
sv(g,'gg/gg_c.webp')
