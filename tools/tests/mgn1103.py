"""v11.03 만균의 어머니(지하 10층): 도트 확인 빌드로 입장 → 망 구조 · 실 끊김 · 세포 취소 · 낭종/싹 · 맥동 무한 반복 없음 · 튕겨 나옴 · 2페이즈 케이블/고리 통로 · 규칙 9 · 화면
사용: python3 src/build.py --dotcheck 뒤  PYTHONPATH=tools python3 tools/tests/mgn1103.py"""
import asyncio, os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('GAME_URL', 'file://' + os.path.join(ROOT, 'build', 'hell_survive_dotcheck.html'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import h301
from playwright.async_api import async_playwright
os.makedirs(os.path.join(ROOT, 'build', 'mgn'), exist_ok=True)
async def shot(pg, n): await pg.wait_for_timeout(120); await pg.screenshot(path=f'build/mgn/{n}.png')
# 판 다시 세우기: 망 새로 · 마왕 Idle · 나는 아래쪽
RESET = """(o)=>{const G=__G,P=G.P,e=G.boss,W=G.MGW;o=o||{};G.mgnClear();W.on=true;W.regrowOn=true;e.tele=[];G.mgnBuild();const A=new G.MgnAI(e);G.mgn=A;A.seen=true;e.ph=1;e.hp=e.max*(o.hp||0.9);e.st='Idle';e.stT=99;e.invul=false;A.shiftT=99;A.lashCd=99;
  P.x=W.cx+(o.px||0);P.y=W.cy+(o.py||380);P.inv=0;P.hp=P.max;G.cam.x=W.cx;G.cam.y=W.cy;return [W.nodes.length,W.edges.length]}"""
RUN = "(t)=>{const G=__G;for(let i=0;i<Math.round(t*60);i++)G.tick(1/60);return 1}"
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1400, 820); ev = pg.evaluate; out = {}; errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await ev("document.querySelector(`#broPanel .broB[data-b='mgn']`).click()")
        await pg.wait_for_function("__G.state==='play' && __G.boss && __G.boss.bk==='mgn'", timeout=60000)
        out['enter'] = await ev("(()=>{const G=__G,b=G.boss,W=G.MGW;return {mush:!!G.arena.mush,tier:G.P.tier,st:b.st,nodes:W.nodes.length,edges:W.edges.length,cells:G.mgnCells().length,inPoly:W.nodes.map(p=>G.inPoly(p.x,p.y)).every(Boolean),hpK:+(b.max).toFixed(0),pill:+(W.nodes[1].max/b.max).toFixed(3)}})()")
        await ev("(()=>{const G=__G,P=G.P,W=G.MGW;P.x=W.cx;P.y=W.cy+380;for(let i=0;i<400&&G.boss.st!=='Idle';i++)G.tick(1/30)})()"); await shot(pg, 'intro')
        out['afterIntro'] = await ev("__G.boss.st")
        # 1) 기둥을 부수면 이어진 실이 끊기고 칸이 줄어든다
        out['reset'] = await ev(RESET, {})
        out['cut'] = await ev("""(()=>{const G=__G,W=G.MGW;const c0=G.mgnCells().length,p=W.nodes[2];G.hurtE(p,p.hp*5,0,0,0,true);const nb=G.mgnNb(2).length;return {cells0:c0,cells1:G.mgnCells().length,nbAfter:nb,alive:p.alive,stump:+p.stumpT.toFixed(1)}})()""")
        out['regrow'] = await ev("""(()=>{const G=__G,W=G.MGW,p=W.nodes[2];for(let i=0;i<26*30;i++){G.P.inv=9;G.tick(1/30);}return {alive:p.alive,cells:G.mgnCells().length}})()""")
        # 2) 세포 발화: 칸 기둥 하나를 부수면 취소 · 칸이 없으면 안 씀
        await ev(RESET, {'hp': 0.6, 'py': 200})
        out['cell'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn;A.k=1;A.enterE();const tri=W.cell&&W.cell.tri.slice();if(!tri)return 'nocell';const p=W.nodes[tri[1]];G.hurtE(p,p.hp*5,0,0,0,true);return {tri,cancel:W.cell===null}})()""")
        await ev(RESET, {'hp': 0.6})
        out['cellNone'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn;for(const p of W.nodes)if(p.ring>=0&&p.ring%2===0){G.hurtE(p,p.hp*5,0,0,0,true)}G.boss.st='Idle';G.boss.stT=99;const n=G.mgnCells().length;A.k=1;const r=A.enterE();return {cells:n,ret:r}})()""")
        await ev(RESET, {'hp': 0.6, 'py': 260}); await ev("(()=>{const A=__G.mgn;A.k=1;A.enterE()})()"); await ev(RUN, 0.8); await shot(pg, 'cell_warn')
        out['cellHit'] = await ev("""(()=>{const G=__G,P=G.P,W=G.MGW;if(!W.cell){for(const p of W.nodes)if(!p.alive)G.mgnArm(p,false);G.mgn.k=1;G.mgn.enterE();}const T=G.mgnInset(W.cell.tri,G.MGN.cellInset);const cx=(T[0][0]+T[1][0]+T[2][0])/3,cy=(T[0][1]+T[1][1]+T[2][1])/3;P.x=cx;P.y=cy;P.inv=0;let h=0;for(let i=0;i<100;i++){const hp=P.hp;G.tick(1/60);if(P.hp<hp)h++;}return h})()""")
        # 3) 포자 낭종: 놔두면 싹 기둥 · 부수면 없음 · 2페이즈에 시듦
        await ev(RESET, {})
        out['pod'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn,o={};A.enterC();o.pods=W.pods.length;const ds=W.pods.map(p=>Math.hypot(p.x-G.P.x,p.y-G.P.y));o.minD=Math.round(Math.min(...ds));
          for(let i=0;i<60;i++){G.P.inv=9;G.tick(1/60);} const first=W.pods[0];G.hurtE(first,first.hp*5,0,0,0,true);o.popped=!W.pods.includes(first);
          const n0=W.nodes.length;for(let i=0;i<300;i++){G.P.inv=9;G.tick(1/60);}o.sprouts=W.nodes.filter(p=>p.sprout&&p.alive).length;o.newNodes=W.nodes.length-n0;o.cells=G.mgnCells().length;
          G.boss.hp=G.boss.max*0.39;for(let i=0;i<10;i++)G.tick(1/60);o.ph=G.boss.ph;o.sproutsAfter=W.nodes.filter(p=>p.sprout&&p.alive).length;return o})()""")
        # 4) 맥동이 고리 모양 망에서 멈추는지 (2페이즈 A · 1페이즈 A)
        await ev(RESET, {})
        out['pulse1'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn;A.k=1;G.mgn.place(1);A.enterA();let mx=0,booms=0;for(let i=0;i<600;i++){G.P.inv=9;G.tick(1/60);mx=Math.max(mx,W.pulses.length);}return {maxPulses:mx,left:W.pulses.length}})()""")
        await ev(RESET, {'hp': 0.39}); await ev(RUN, 2.5)
        out['pulse2'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn;G.boss.st='Idle';G.boss.stT=99;A.k=1;A.enterA();let mx=0,tele=0;for(let i=0;i<900;i++){G.P.inv=9;G.tick(1/60);mx=Math.max(mx,W.pulses.length);tele=Math.max(tele,G.boss.tele.length);}return {ph:G.boss.ph,maxPulses:mx,maxTele:tele,left:W.pulses.length}})()""")
        # 5) 튕겨 나옴 ×1.3 · 기둥 전멸 → 그루터기 3개 즉시
        await ev(RESET, {})
        out['eject'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn,e=G.boss,o={};A.place(3);const p=W.nodes[3];G.hurtE(p,p.hp*5,0,0,0,true);o.st=e.st;o.mul=+G.mgnDmgMul(e).toFixed(2);
          const h=e.hp;G.hurtE(e,1000,0,0,0,true);o.dealt=Math.round(h-e.hp);
          for(const q of W.nodes)if(q.alive)G.hurtE(q,q.hp*5,0,0,0,true);o.alive0=W.nodes.filter(q=>q.alive).length;for(let i=0;i<4*60;i++){G.P.inv=9;G.tick(1/60);}o.alive1=W.nodes.filter(q=>q.alive&&!q.sprout).length;o.stAfter=e.st;return o})()""")
        await ev(RESET, {}); await ev("(()=>{const G=__G,W=G.MGW,A=G.mgn;A.place(3);const p=W.nodes[3];G.hurtE(p,p.hp*5,0,0,0,true)})()"); await ev(RUN, 0.4); await shot(pg, 'eject')
        # 6) 2페이즈: 케이블 수 · 보호 · 고리 겹 수 · 통로
        await ev(RESET, {'hp': 0.41})
        out['ph2'] = await ev("""(()=>{const G=__G,W=G.MGW,A=G.mgn,e=G.boss,o={};e.hp=e.max*0.39;G.tick(1/60);o.st=e.st;o.inv=e.invul;o.center=W.nodes[0].alive;for(let i=0;i<150;i++){G.P.inv=9;G.tick(1/60);}
          o.cables=G.mgnCables().length;o.mul=+G.mgnDmgMul(e).toFixed(2);e.st='Idle';e.stT=99;A.k=1;A.enterF();let mr=0;for(let i=0;i<200;i++){G.P.inv=9;G.tick(1/60);mr=Math.max(mr,W.rings.length);}o.rings6=mr;
          for(let i=0;i<200;i++){G.P.inv=9;G.tick(1/60);}const p=W.nodes[1];G.hurtE(p,p.hp*5,0,0,0,true);G.hurtE(W.nodes[2],W.nodes[2].hp*5,0,0,0,true);G.hurtE(W.nodes[3],W.nodes[3].hp*5,0,0,0,true);o.stCut=e.st;o.cables3=G.mgnCables().length;o.mul3=+G.mgnDmgMul(e).toFixed(2);
          e.st='Idle';e.stT=99;A.enterF();const g=W.suck.gaps;o.gaps=g.length;let mr2=0;for(let i=0;i<200;i++){G.P.inv=9;G.tick(1/60);mr2=Math.max(mr2,W.rings.length);}o.rings3=mr2;
          // 내 쪽 ±45° 안에 늘 통로
          let near=0;for(let k=0;k<40;k++){const gg=G.mgnGaps(),pa=Math.atan2(G.P.y-W.cy,G.P.x-W.cx);if(gg.some(x=>Math.abs(Math.atan2(Math.sin(x.a-pa),Math.cos(x.a-pa)))<=G.MGN.gapNear+1e-6))near++;}o.nearGap=near+'/40';return o})()""")
        await ev(RESET, {'hp': 0.41}); await ev("(()=>{const G=__G;G.boss.hp=G.boss.max*0.39;for(let i=0;i<150;i++){G.P.inv=9;G.tick(1/60)}G.boss.st='Idle';G.boss.stT=99;G.mgn.k=1;G.mgn.enterF()})()"); await ev(RUN, 0.7); await shot(pg, 'suck'); await ev(RUN, 0.6); await shot(pg, 'release')
        # 규칙 9: 방출 고리 — 통로나 품 안으로 이속 기준 시간 안에 닿을 수 있는지 (자리 여러 곳)
        out['ringSafe'] = await ev("""(()=>{const G=__G,P=G.P,W=G.MGW,M=G.MGN;let ok=0,tot=0;for(let k=0;k<60;k++){const a=k/60*6.283,d=250+(k%5)*120;P.x=W.cx+Math.cos(a)*d;P.y=W.cy+Math.sin(a)*d;if(!G.inPoly(P.x,P.y))continue;tot++;
          const g=G.mgnGaps(),t=M.suckT+d/M.ringSp,reach=P.spd*t*0.8;let best=d-M.ringIn;for(const x of g){const da=Math.abs(Math.atan2(Math.sin(a-x.a),Math.cos(a-x.a)))-x.h*0.7;best=Math.min(best,Math.max(0,da)*d);}if(best<=reach)ok++;}return ok+'/'+tot+' spd '+Math.round(P.spd)})()""")
        # 규칙 9: 1페이즈 최대 위험 순간 — 내 둘레 260 안 50% 이상 안전 (맥동 폭발 + 세포 + 채찍 동시)
        await ev(RESET, {'hp': 0.6, 'py': 200})
        out['safe9'] = await ev("""(()=>{const G=__G,P=G.P,W=G.MGW,A=G.mgn,e=G.boss;A.k=1;A.enterE();A.k=1;A.enterG();for(let i=0;i<4;i++){const n=W.nodes[i+1];e.tele.push({k:'circle',x:n.x,y:n.y,r:100,ry:70,t:0,dur:9});}
          const T=W.cell?G.mgnInset(W.cell.tri,G.MGN.cellInset):null;let s=0,n=0;for(let i=0;i<400;i++){const a=Math.random()*6.283,r=260*Math.sqrt(Math.random()),x=P.x+Math.cos(a)*r,y=P.y+Math.sin(a)*r;if(!G.inPoly(x,y))continue;n++;let bad=false;
          if(T&&G.mgnInTri(x,y,T))bad=true;for(const t of e.tele){if(t.k==='circle'){const dx=(x-t.x)/t.r,dy=(y-t.y)/(t.ry||t.r);if(dx*dx+dy*dy<1)bad=true}else if(t.k==='rect'){const c=Math.cos(t.ang),s2=Math.sin(t.ang),u=(x-t.x)*c+(y-t.y)*s2,v=-(x-t.x)*s2+(y-t.y)*c;if(u>0&&u<t.len&&Math.abs(v)<t.w/2)bad=true}}if(!bad)s++;}return +(s/Math.max(1,n)).toFixed(2)})()""")
        await ev(RESET, {}); await ev("(()=>{const A=__G.mgn;A.k=1;A.place(0);A.enterA()})()"); await ev(RUN, 1.15); await shot(pg, 'pulse')
        await ev(RESET, {'py': 160}); await ev("(()=>{const A=__G.mgn;A.k=1;A.place(0);A.enterG()})()"); await ev(RUN, 0.6); await shot(pg, 'lash')
        # 전체 루프 오래 돌려서 오류·멈춤 없는지 (무적 · 자동 공격 켬)
        await ev(RESET, {'hp': 1.0})
        out['long'] = await ev("""(()=>{const G=__G,P=G.P,e=G.boss,seen=new Set();e.stT=0.5;G.mgn.shiftT=8;G.mgn.lashCd=0;for(let i=0;i<60*120;i++){P.inv=9;P.hp=P.max;G.tick(1/60);seen.add(e.st);if(i%600===0&&e.hp>e.max*0.1)e.hp-=e.max*0.07;if(G.state!=='play')break;}return {st:[...seen].sort(),ph:e.ph,hp:+(e.hp/e.max).toFixed(2),state:G.state}})()""")
        out['kill'] = await ev("""(()=>{const G=__G,e=G.boss;if(!e||e.hp<=0)return 'dead';e.hp=5;G.hurtE(e,5000,0,0,0,false);for(let i=0;i<30;i++)G.tick(1/60);return {nodes:G.MGW.nodes.length,mgnp:G.enemies.filter(q=>q.kind==='mgnp').length,boss:!!G.boss&&G.boss.hp>0}})()""")
        out['errs'] = errs[:5]
        print(json.dumps(out, ensure_ascii=False, indent=1))
        await b.close()
asyncio.run(main())
