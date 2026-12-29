# 가는 선 시트 굽기: bash tools/pfx/ln_bake.sh [사양 이름 ln] [시트 pfxr] [표 PXLR]
set -e; SP=${1:-ln}; SH=${2:-pfxr}; TB=${3:-PXLR}; R=$(cd "$(dirname "$0")/../.."; pwd); python3 $R/tools/pfx/${SP%2}_spec.py; cp $R/tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/; mkdir -p ~/ext/hsfx; cp $R/tools/pfx/{export.mjs,pack.py} ~/ext/hsfx/; rm -rf /tmp/raw_$SH; cd ~/ext/hsfx
node export.mjs $R/tools/pfx/specs_$SP.json /tmp/raw_$SH | tail -1; NOFADE=1 SORT=1 METHOD=${METHOD:-6} python3 pack.py $R/src/assets/pfx /tmp/raw_$SH $SH 4096
R=$R SH=$SH TB=$TB python3 - <<'P'
import json,os
R=os.environ['R']; p=f"{R}/src/assets/pfx/{os.environ['SH']}.json"; J=json.load(open(p))
B=json.load(open(R+"/tools/pfx/boss2_base.json")) if os.environ["SH"]=="pfxx" else {}
for k in J:
    J[k]["px"]=2; J[k]["nw"]=1
    if k in B: J[k]["bs"]=B[k]
j=json.dumps(J,separators=(',',':')); open(p,'w').write(j); t=R+'/src/game_template.html'; s=open(t).read(); h='const '+os.environ['TB']+' = '; L=[l for l in s.split('\n') if l.startswith(h)]; assert len(L)==1; open(t,'w').write(s.replace(L[0],h+j+';')); print(os.environ['TB'],len(J),os.path.getsize(p[:-4]+'webp'))
P
python3 $R/tools/pfx/ln_outline.py $R/src/assets/pfx/$SH.json $R/src/assets/pfx/$SH.webp $([ $SH = pfxx ] && echo 1.6 || echo 1)
