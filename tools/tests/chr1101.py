"""v11.01 코론존-레기온(지하 45층): 도트 확인 빌드로 입장 → 패턴별 화면·판정 · 빙의/구마(횟수 상한) · 스킬 카드 훔치기 · 포털 과부하·안전 자리 · 촉수 고리 · 절규(파괴/공포) · 환영·왕관·얼굴 · 규칙 9 · 오류
사용: python3 src/build.py --dotcheck 뒤  PYTHONPATH=tools python3 tools/tests/chr1101.py"""
import asyncio, os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('GAME_URL', 'file://' + os.path.join(ROOT, 'build', 'hell_survive_dotcheck.html'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import h301
from playwright.async_api import async_playwright
async def shot(pg, n): await pg.wait_for_timeout(120); await pg.screenshot(path=f'build/chr/{n}.png')
RESET = """(o)=>{const G=__G,P=G.P,e=G.boss,W=G.CHW;o=o||{};const bx=W.bx,by=W.by;G.chrClear();W.on=true;W.bx=bx;W.by=by;const A=new G.ChoronzonAI(e);G.chr=A;A.seen=true;
  e.ph=o.ph||1;e.hp=e.max*(o.hp||0.9);e.st='Idle';e.stT=99;e.invul=false;e.tele=[];W.scT=99;P.x=bx+(o.px||0);P.y=by+(o.py||600);P.posT=0;P.posImm=0;P.fearT=0;P.sealT=0;P.bindT=0;P.bindImm=0;G.cam.x=P.x;G.cam.y=P.y-150;return 1}"""
RUN = "(t)=>{const G=__G;for(let i=0;i<Math.round(t*60);i++)G.tick(1/60);return 1}"
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1400, 820); ev = pg.evaluate; out = {}
        await ev("document.querySelector(`#broPanel .broB[data-b='chr']`).click()")
        await pg.wait_for_function("__G.state==='play' && __G.boss && __G.boss.bk==='chr'", timeout=60000)
        out['enter'] = await ev("(()=>{const G=__G,b=G.boss,W=G.CHW;return {bk:b.bk,pan:!!G.arena.pan,tier:G.P.tier,st:b.st,bx:W.bx,by:W.by,inPoly:G.inPoly(W.bx,W.by+80),hp:Math.round(b.max)}})()")
        await ev("(()=>{const G=__G,P=G.P,W=G.CHW;P.x=W.bx;P.y=W.by+700;for(let i=0;i<400&&G.boss.st==='Intro';i++)G.tick(1/30)})()"); await shot(pg, 'intro')
        out['afterIntro'] = await ev("__G.boss.st")
        await ev(RESET, {'py': 330}); await ev(RUN, 0.3); await shot(pg, 'body')
        await ev(RESET, {'py': 330}); await ev("(()=>{const A=__G.chr;A.k=1;A.enterTentacleSweep()})()"); await ev(RUN, 1.25); await shot(pg, 'body_sweep')
        # A 빙의 · 소환진 · 구마 (상한 4번)
        await ev(RESET, {}); await ev("__G.chr.next()"); await ev(RUN, 1.2); await shot(pg, 'ghosts')
        out['ghosts'] = await ev("__G.CHW.ghosts.length")
        r = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,e=G.boss,o={exo:[]};
          for(let n=0;n<5;n++){P.posImm=0;P.posT=0;P.inv=0;P.shield=0;W.ghosts=[{x:P.x,y:P.y,a:0,t:5,warn:0.9,life:9,i:0}];G.tick(1/60);
            const S=W.sigil;if(!S){o.exo.push('nosigil');continue}const d=Math.hypot(S.x-P.x,S.y-P.y);o.sig=o.sig||[Math.round(d),G.inPoly(S.x,S.y)];o.pos=o.pos||P.posT;
            const h0=e.hp;P.x=S.x;P.y=S.y;for(let i=0;i<70&&W.sigil;i++)G.tick(1/60);o.exo.push(+(100*(h0-e.hp)/e.max).toFixed(2));o.vuln=W.vulnT>0;o.posAfter=P.posT;P.y+=200;}
          o.exoN=W.exoN;return o})()"""); out['exorcise'] = r
        await ev(RESET, {}); await ev("(()=>{const G=__G,P=G.P,W=G.CHW;P.inv=0;P.shield=0;P.posImm=0;W.ghosts=[{x:P.x,y:P.y,a:0,t:5,warn:0.9,life:9,i:0}];G.tick(1/60);if(!W.sigil)return;G.cam.x=(P.x+W.sigil.x)/2;G.cam.y=(P.y+W.sigil.y)/2})()"); await ev(RUN, 0.3); await shot(pg, 'possessed')
        # 빙의 중 투사체 왜곡 · 2페이즈 스킬 카드 훔치기
        out['deflect'] = await ev("""(()=>{const G=__G,P=G.P;const a=[];for(let i=0;i<40;i++){const s={x:P.x,y:P.y,vx:460,vy:0,life:1,hit:new Set()};G.shards=[s];G.tick(1/60);a.push(Math.abs(Math.atan2(s.vy,s.vx)))}G.shards=[];return {max:+Math.max(...a).toFixed(2),min:+Math.min(...a).toFixed(2),lim:+G.CHR.posAng.toFixed(2)}})()""")
        out['steal'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,e=G.boss;P.posT=0;P.posImm=0;W.sigil=null;e.ph=2;P.up.blade=2;G.chrPossess();const o={stolen:W.stolen&&W.stolen.id,upDuring:P.up.blade};for(let i=0;i<30;i++)G.tick(1/60);o.blades=W.stBlades.length;G.chrExorcise();o.upAfter=P.up.blade;o.left=W.stolen;P.up.blade=0;return o})()""")
        # B 포털 리코셰: 예고 화면 · 과부하 · 서 있으면 맞고 비켜서면 안 맞는다 + 닿을 수 있는 안전 자리
        await ev(RESET, {'py': 620}); await ev("(()=>{const G=__G,A=G.chr;A.k=Math.max(1,280/G.P.spd);A.enterPortalRicochet()})()"); await ev(RUN, 0.8); await shot(pg, 'portal_warn')
        out['portal'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,Q=W.port,C=G.CHR;const o={ports:W.ports.length,inPoly:Q.pairs.map(p=>[G.inPoly(p.a[0],p.a[1]),G.inPoly(p.b[0],p.b[1])])};
          const reach=P.spd*Q.warn;o.reach=Math.round(reach);o.K=+(Q.warn/C.ptWarn).toFixed(2);let safe=0,tot=0;const pad=C.ptR+10+G.PRf()+6;
          for(let a=0;a<6.28;a+=0.15)for(const rr of [0.35,0.7,1]){const x=P.x+Math.cos(a)*reach*rr,y=P.y+Math.sin(a)*reach*rr;if(!G.inPoly(x,y))continue;tot++;
            const ok=Q.pairs.every(p=>{for(let k=0;k<C.ptN;k++){const ang=p.ang+(k-(C.ptN-1)/2)*C.ptSpread,dx=x-p.b[0],dy=y-p.b[1],al=dx*Math.cos(ang)+dy*Math.sin(ang),pe=Math.abs(-dx*Math.sin(ang)+dy*Math.cos(ang));if(al>-pad&&pe<pad)return false}return true});if(ok)safe++}
          o.safe=safe+'/'+tot;return o})()""")
        out['portalStand'] = await ev("""(()=>{const G=__G,P=G.P;let n=0;const N=Math.round(60*(G.CHW.port.warn+2.2));for(let i=0;i<N;i++){P.inv=0;P.dodge=0;G.tick(1/60);if(P.inv>0)n++}return n})()""")
        await shot(pg, 'portal_fire')
        await ev(RESET, {'py': 620}); await ev("(()=>{const A=__G.chr;A.k=1;A.enterPortalRicochet();for(const p of __G.CHW.ports){for(let i=0;i<3;i++){p.hitT=0;__G.chrProxyHit(p,10,0,0,0,false)}}})()")
        out['portalOver'] = await ev("""(()=>{const G=__G,W=G.CHW;let mx=0,tot=0,seen=new Set();for(let i=0;i<260;i++){G.P.inv=9;G.tick(1/60);for(const s of W.spears)if(!seen.has(s)){seen.add(s);tot++}}return {over:W.ports.map(p=>p.over),spears:tot}})()""")
        # C 촉수 휩쓸기: 거리별 판정
        await ev(RESET, {}); await ev("(()=>{const A=__G.chr;A.k=1;A.enterTentacleSweep()})()"); await ev(RUN, 0.75); await shot(pg, 'sweep_warn'); await ev(RUN, 0.5); await shot(pg, 'sweep_fire')
        out['sweep'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,o={};for(const [nm,px,py] of [['near',0,120],['mid',-250,300],['mid2',300,250],['far',0,640]]){
          const bx=W.bx,by=W.by;G.chrClear();W.on=true;W.bx=bx;W.by=by;const A=new G.ChoronzonAI(G.boss);G.chr=A;A.seen=true;G.boss.st='Idle';G.boss.stT=99;W.scT=99;A.k=1;A.enterTentacleSweep();let n=0;
          for(let i=0;i<150;i++){P.x=bx+px;P.y=by-40+py;P.inv=0;P.dodge=0;G.tick(1/60);if(P.inv>0)n++}o[nm]=n}return o})()""")
        # 패시브 절규: 깨기 / 못 깨면 공포(피해 없음)
        await ev(RESET, {}); await ev("__G.chrScreamStart()"); await ev(RUN, 0.9); await shot(pg, 'scream')
        out['scream'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,e=G.boss,S=W.scream,o={prio:G.nearestEnemy(2000)===S.face};G.hurtE(S.face,S.need*0.6,0,0,0,true);o.acc=S.acc>0;G.hurtE(S.face,S.need*0.6,0,0,0,true);o.broke=!W.scream;o.st=e.st;
          e.st='Idle';G.chrScreamStart();W.ghosts=[];W.spears=[];W.tele=[];let lost=0;for(let i=0;i<130;i++){P.inv=0;G.tick(1/60);if(P.inv>0)lost++;}o.fear=+P.fearT.toFixed(2);o.seal=[+(P.sealT||0).toFixed(2),P.sealK];o.lost=lost;o.gone=!W.scream;return o})()""")
        # D 군단의 개방: 환영 · 왕관 · 얼굴 · 검은 팔
        await ev(RESET, {'hp': 0.31, 'ph': 2, 'py': 700}); await ev("(()=>{const G=__G,e=G.boss;e.hp=e.max*0.29;G.tick(1/60)})()"); await shot(pg, 'unbound')
        out['unbound'] = await ev("[__G.boss.st,__G.boss.invul,__G.boss.ph]"); await ev(RUN, 1.8); await ev("(()=>{const G=__G;G.cam.x=G.CHW.cx;G.cam.y=G.CHW.cy})()"); await shot(pg, 'legion_show'); await ev(RUN, 2.4); await shot(pg, 'legion_hidden')
        out['legion'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,e=G.boss,L=W.legion,o={clones:W.clones.length,crowns:W.clones.filter(c=>c.crown).length,inv:e.invul};
          const fake=W.clones.find(c=>!c.crown),real=W.clones.find(c=>c.crown);let h=e.hp;G.hurtE(e,5000,0,0,0,true);o.bodyImmune=e.hp===h;G.hurtE(fake,5000,0,0,0,true);o.fakeImmune=e.hp===h;G.hurtE(real,e.max*0.02,0,0,0,true);o.realDmg=e.hp<h;
          G.hurtE(real,e.max*0.5,0,0,0,true);o.broke=!W.legion;o.st=e.st;o.faces=W.faces.length;o.crown=!!W.crown;o.mul=G.chrDmgMul(e);return o})()"""); await shot(pg, 'legion_break')
        out['crown'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,e=G.boss,o={};const pr0=G.PRf(),d0=P.dmg;for(const f of W.faces.slice()){P.x=f.x;P.y=f.y;G.tick(1/60)}o.eat=P.chrEat;o.pr=G.PRf()-pr0;o.dmg=+(P.dmg/d0).toFixed(3);
          P.x=W.crown.x;P.y=W.crown.y;G.tick(1/60);o.king=W.kingT>0;const h=e.hp;for(let i=0;i<120;i++)G.tick(1/60);o.kingDmg=+(100*(h-e.hp)/e.max).toFixed(2);return o})()"""); await shot(pg, 'king')
        out['armSigil'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,F=G.CHR.fin;W.kingT=0;W.arms=[];W.sigil={x:P.x+200,y:P.y,t:0,hold:0};let bad=0,n=0,foot=0;for(let i=0;i<4000;i++){W.arms=[];G.chrArmAdd();for(const a of W.arms){n++;if(Math.hypot(a.x-W.sigil.x,a.y-W.sigil.y)<F.armSig)bad++;if(Math.hypot(a.x-P.x,a.y-P.y)<F.armR)foot++;if(!G.inPoly(a.x,a.y))bad+=1000}}W.sigil=null;W.arms=[];return {n,bad,foot}})()""")
        # 규칙 9: 환영 공격은 한 번에 하나 · 늘 닿을 수 있는 안전 자리
        await ev(RESET, {'hp': 0.25, 'ph': 3, 'py': 700}); await ev("(()=>{const G=__G;G.boss.ph=3;G.chrLegionStart();G.chr.idle(1)})()")
        out['rule9'] = await ev("""(()=>{const G=__G,P=G.P,W=G.CHW,F=G.CHR.fin;let maxAct=0,maxWarn=0,minSafe=1,frames=0;P.x=W.cx;P.y=W.cy;
          for(let i=0;i<60*26;i++){P.inv=9;P.bindT=0;G.tick(1/60);const act=W.tele.filter(t=>t.t>=t.warn).length;maxAct=Math.max(maxAct,act);maxWarn=Math.max(maxWarn,W.tele.length);
            if(i%6===0){let safe=0,tot=0;for(let a=0;a<6.28;a+=0.4)for(const d of [0,90,180]){const x=P.x+Math.cos(a)*d,y=P.y+Math.sin(a)*d;if(!G.inPoly(x,y))continue;tot++;
              const hitT=W.tele.some(t=>{const dd=Math.hypot(x-t.x,y-t.y);let pa=Math.atan2(y-t.y,x-t.x);const mid=(t.a0+t.a1)/2;let da=pa-mid;da=Math.atan2(Math.sin(da),Math.cos(da));return dd>t.r0-24&&dd<t.r1+24&&Math.abs(da)<(t.a1-t.a0)/2+0.1});
              const hitA=W.arms.some(q=>Math.hypot(x-q.x,y-q.y)<F.armR+24);if(!hitT&&!hitA)safe++}frames++;minSafe=Math.min(minSafe,safe/Math.max(1,tot))}}
          return {maxAct,maxWarn,minSafe:+minSafe.toFixed(2),arms:W.arms.length,legion:!!W.legion}})()""")
        await ev("(()=>{const G=__G;G.cam.x=G.P.x;G.cam.y=G.P.y})()"); await shot(pg, 'legion_fight')
        # 그냥 싸우기 90초(오류 찾기) → 처치
        await ev(RESET, {'hp': 1.0, 'py': 500}); await ev("(()=>{__G.CHW.scT=3;__G.boss.stT=0.5})()")
        out['fight'] = await ev("""(()=>{const G=__G,P=G.P,e=G.boss,seen={};for(let i=0;i<60*90&&G.boss;i++){G.tick(1/60);seen[G.boss?G.boss.st:'dead']=1;if(i%600===0&&G.boss)G.boss.hp-=G.boss.max*0.09}return {st:Object.keys(seen),hp:G.boss?+(G.boss.hp/G.boss.max).toFixed(2):0,ph:G.boss&&G.boss.ph}})()""")
        await shot(pg, 'fight')
        out['kill'] = await ev("""(()=>{const G=__G;if(!G.boss)return 'already';const e=G.boss;for(const c of G.CHW.clones.slice())if(c.crown)G.hurtE(c,e.max,0,0,0,true);if(G.boss){G.boss.invul=false;G.hurtE(G.boss,G.boss.max*3,0,0,0,true)}for(let i=0;i<120;i++)G.tick(1/60);return {boss:!!G.boss,on:G.CHW.on,chrp:G.enemies.filter(q=>q.kind==='chrp').length,pos:G.P.posT}})()""")
        for k, v in out.items(): print(k, json.dumps(v, ensure_ascii=False))
        print('errors', pg.errs[:6]); await b.close()
asyncio.run(main())
