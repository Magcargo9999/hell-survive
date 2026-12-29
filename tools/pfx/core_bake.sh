set -e
cd /home/claude/hell-survive; python3 tools/pfx/core_spec.py; cp tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/; cp tools/pfx/export.mjs ~/ext/hsfx/; rm -rf /tmp/rawp
cd ~/ext/hsfx; node export.mjs /home/claude/hell-survive/tools/pfx/specs_core.json /tmp/rawp | tail -1
cp /home/claude/hell-survive/tools/pfx/pack.py . ; METHOD=${METHOD:-6} SORT=1 NOFADE=1 python3 pack.py /home/claude/hell-survive/src/assets/pfx /tmp/rawp pfxp 4096
cd /home/claude/hell-survive; ls -l src/assets/pfx/; python3 - <<'P'
import re
s=open('src/game_template.html').read(); import json
t=json.load(open('src/assets/pfx/pfxp.json')); D=json.load(open('tools/pfx/core_list.json'))
for k,v in D.items():
    if len(v)>5 and v[5]: t[k]['px']=v[5]
    if v[0]=='co-ln': t[k]['nw']=1   # v11.29 검수에서 고른 새 그림
j=json.dumps(t,separators=(',',':')); open('src/assets/pfx/pfxp.json','w').write(j)
L=[l for l in s.split('\n') if l.startswith('const PXLP = ')]; assert len(L)==1
s=s.replace(L[0],'const PXLP = '+j+';'); open('src/game_template.html','w').write(s); print('PXLP',len(j))
P
python3 tools/pfx/ln_outline.py src/assets/pfx/pfxp.json src/assets/pfx/pfxp.webp 1
