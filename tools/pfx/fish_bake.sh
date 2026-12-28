# 포식자의 파도(pfxf) 굽기: bash tools/pfx/fish_bake.sh (METHOD=2 빠르게)
set -e
cd /home/claude/hell-survive; cp tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/; cp tools/pfx/export.mjs tools/pfx/pack.py ~/ext/hsfx/; rm -rf /tmp/rawf
cd ~/ext/hsfx; node export.mjs /home/claude/hell-survive/tools/pfx/specs_fish.json /tmp/rawf | tail -1
METHOD=${METHOD:-6} SORT=1 NOFADE=1 python3 pack.py /home/claude/hell-survive/src/assets/pfx /tmp/rawf pfxf 2048
cd /home/claude/hell-survive; python3 - <<'P'
import json
t=json.load(open('src/assets/pfx/pfxf.json'))
for v in t.values(): v['px']=2
j=json.dumps(t,separators=(',',':')); open('src/assets/pfx/pfxf.json','w').write(j)
s=open('src/game_template.html').read(); L=[l for l in s.split('\n') if l.startswith('const PXLF = ')]; assert len(L)==1
s=s.replace(L[0],'const PXLF = '+j+';   // 공허의 마해룡 포식자의 파도 (pfxf · tools/pfx/hs/fw-px.js · specs_fish.json · fish_bake.sh, v11.25 굵은 도트)'); open('src/game_template.html','w').write(s); print('PXLF',len(j))
P
