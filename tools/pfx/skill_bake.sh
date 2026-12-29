# v11.26 플레이어 스킬 개편 시트 pfxq — 가는 선과 빛, 게임에서 정수 배율(×2)로만 그린다
set -e
R=$(cd "$(dirname "$0")/../.."; pwd); cp $R/tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/; mkdir -p ~/ext/hsfx; cp $R/tools/pfx/{export.mjs,pack.py} ~/ext/hsfx/; rm -rf /tmp/rawq; cd ~/ext/hsfx
node export.mjs $R/tools/pfx/specs_skill.json /tmp/rawq; NOFADE=1 METHOD=${METHOD:-6} python3 pack.py $R/src/assets/pfx /tmp/rawq pfxq 4096
R=$R python3 - <<'P'
import json,os,re
import numpy as np
from PIL import Image
R=os.environ['R']; J=json.load(open(R+'/src/assets/pfx/pfxq.json')); p=R+'/src/assets/pfx/pfxq.webp'; A=np.array(Image.open(p).convert('RGBA'))
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
v=J.get('blpil')
if v:   # 기둥 윗끝이 네모로 잘려 보이지 않게 점으로 흩뜨린다
    for x,y in v['fr']:
        for r in range(40): A[y+r,x:x+v['w'],3]=np.where(np.tile(B[r%4],v['w']//4+1)[:v['w']]<(r+1)/41,A[y+r,x:x+v['w'],3],0)
Image.fromarray(A).save(p,lossless=True,quality=100,method=6)
j=json.dumps(J,separators=(',',':')); open(R+'/src/assets/pfx/pfxq.json','w').write(j)
t=R+'/src/game_template.html'; s=open(t).read(); L=[l for l in s.split('\n') if l.startswith('const PXLQ = ')]; assert len(L)==1; open(t,'w').write(s.replace(L[0],'const PXLQ = '+j+';')); print('PXLQ',list(J),os.path.getsize(p))
P
