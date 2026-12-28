"""v11.23 핵심 패시브 이펙트 사진: 패시브마다 새 그림이 실제로 나오는 순간을 찍어 build/core/fx_<id>.png 한 장으로 모은다 + 한 번도 안 나온 그림 보고
사용: (python3 src/build.py --split 뒤) python3 -m http.server 8124 & GAME_URL=http://localhost:8124/index.html PYTHONPATH=tools python3 tools/tests/fx1123.py [패시브 id …]"""
import asyncio, io, os, sys
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
import h301
sys.argv, pick = sys.argv[:1], sys.argv[1:]
from core1121 import FORMS, SET
WANT = {'thief': ['codrink', '*comark', '*coveil', '*coblood'], 'shades': ['*coshrise', 'coshbite', 'coshfade', '*coshleap', '*coshrun', '*coshidle'], 'heads': ['cobite'], 'moon': ['comoonup', '*cobmoon', '*comoon'], 'tribute': ['*cotithe', '*coslash'],
 'weak': ['copop', 'cohunt', '*coweak', '*corain'], 'quill': ['copull', '*coquill'], 'boomer': ['coturn', 'cocurse', '*coback'], 'limbs': ['colimbup', 'coslam', 'coslamb', '*coink'], 'frost': ['cofhit', 'cofrost', 'cobluff', '*cocry'],
 'fuse': ['*cobomb', '*cofuseb'], 'brace': ['*coset', 'cobrace', '*cocharge', '*coready', '*cosplit'], 'flow': ['coburst', '*coheat', '*corage'], 'pool': ['cogush', '*copool', '*cowater', '*costep'], 'tipwhip': ['cotip', 'coyank', 'cogal']}
RUN = """([id,want,done,maxT])=>{const G=__G,P=G.P; const S=window.__S||(window.__S={t:0,seen:{}}); if(!window.__wrap){window.__wrap=1; const D=CanvasRenderingContext2D.prototype.drawImage; window.__draw={}; const by={}; for(const k in G.PXL){const L=G.PXL[k]; if(L.im==='pfxp')for(const f of L.fr)by[f[0]+','+f[1]]=k;} CanvasRenderingContext2D.prototype.drawImage=function(im,a,b,...r){ if(im===G.IMG.pfxp&&r.length>2){const k=by[a+','+b]; if(k)window.__draw[k]=(window.__draw[k]||0)+1;} return D.call(this,im,a,b,...r);}; }
  for(let i=0;i<maxT*60;i++){ S.t+=1/60; P.hp=Math.max(P.hp,P.max*0.5); P.inv=Math.min(P.inv,0.2); if(P.o2!==undefined)P.o2=100;
    const a=S.t*0.9, c=S.t%6, mv = id==='brace' ? c<0.6 : id==='shades' ? c<4.6 : id==='tipwhip' ? true : id==='quill' ? true : c<4.5; for(const k of ['KeyW','KeyA','KeyS','KeyD'])G.keys.delete(k);
    if(mv){ if(id==='tipwhip'){G.keys.add(S.t%1.6<0.8?'KeyD':'KeyA');} else if(id==='quill'){ const t=G.enemies.find(e=>e.kind==='boss'||e.big)||G.enemies[0]; if(t){ const dx=P.x-t.x,dy=P.y-t.y,away=c>3?1:-1,d=Math.hypot(dx,dy); if(away>0||d>200){ if(dx*away>20)G.keys.add('KeyD'); if(dx*away<-20)G.keys.add('KeyA'); if(dy*away>20)G.keys.add('KeyS'); if(dy*away<-20)G.keys.add('KeyW'); if(away>0&&!G.keys.size)G.keys.add('KeyD'); } } }
      else { if(Math.cos(a)>0.38)G.keys.add('KeyD'); if(Math.cos(a)<-0.38)G.keys.add('KeyA'); if(Math.sin(a)>0.38)G.keys.add('KeyS'); if(Math.sin(a)<-0.38)G.keys.add('KeyW'); } }
    if(i%240===10&&P.skill&&P.skT<=0)G.castSkill(); G.tick(1/60); if(G.state==='levelup')G.pick(0);
    if(id==='heads'){ while(G.enemies.length>1)G.enemies.pop(); const e=G.enemies[0]; if(e){ e.hp=e.max; if(Math.hypot(e.x-P.x,e.y-P.y)>150){e.x=P.x+90;e.y=P.y;} } }
    if(id==='limbs'&&S.t>6)for(const e of G.enemies){ if(e.hp>0){e.max=Math.max(e.max,9e4); e.hp=e.max;} if((e.lsN|0)>=1&&(e.lsN|0)<3)e.lsN=3; }   // 넷째 타격만 남겨 둔다
    if(id==='pool')P.cs.p&&P.cs.p.forEach(z=>{z.t=Math.max(z.t,2)});
    if(G.enemies.length<(id==='heads'?1:6))for(let j=0;j<4;j++)G.spawnEnemy();
    for(const q of G.pfxs){ if(want.includes(q.k)&&!done.includes(q.k)){ const L=G.PXL[q.k],n=L.fr.length/L.fps; if(q.t>n*0.32&&q.t<n*0.6&&Math.hypot(q.x-P.x,q.y-P.y)<420){ G.render(); return q.k; } } }
    if(i%5===0){ window.__draw={}; G.render(); for(const k of want)if(k[0]==='*'&&!done.includes(k)&&window.__draw[k.slice(1)])return k; }
  } return null; }"""
async def main():
    miss = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox']); pg = await h301.newpage(b, 1280, 720)
        await pg.evaluate("()=>{for(const k of ['wolf','snail','archer','chimera','lizard','twins','ghost','octo','gun','fish'])__G.SAVE.chars[k]=true}")
        for f in FORMS:
            if f[0] not in WANT or (pick and f[0] not in pick): continue
            await pg.evaluate(SET, list(f) + [True]); await pg.evaluate("()=>{window.__S=null}")
            await pg.evaluate("""([id])=>{const G=__G,P=G.P; if(['weak','quill','frost','heads','limbs'].includes(id)){} for(let i=0;i<12;i++)G.spawnEnemy(); G.enemies.slice(0,8).forEach((e,i)=>{e.hp=e.max=e.max*(i<4?60:2); if(id==='weak'&&i<3)e.elite=true; const a=i*0.9; e.x=P.x+Math.cos(a)*220; e.y=P.y+Math.sin(a)*170;}); }""", [f[0]])
            want, done, shots = WANT[f[0]], [], []
            for _ in range(len(want) + 1):
                k = await pg.evaluate(RUN, [f[0], want, done, 26])
                if not k: break
                done.append(k); im = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop((290, 90, 990, 610)); ImageDraw.Draw(im).text((6, 6), k, fill='yellow'); shots.append(im)
            if shots:
                n = min(3, len(shots)); M = Image.new('RGB', (704 * n, 524 * ((len(shots) + n - 1) // n)))
                for i, im in enumerate(shots): M.paste(im, (i % n * 704, i // n * 524))
                M.save(f'build/core/fx_{f[0]}.png')
            m = [k for k in want if k not in done]; miss.update({f[0]: m} if m else {}); print(f[0], '찍음', done, '못 봄', m, 'errs', pg.errs[:3]); pg.errs.clear()
        await b.close()
    print('못 본 그림', miss)
asyncio.run(main())
