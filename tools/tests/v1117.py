"""v11.17 검수 수정 확인 — 도트 확인 빌드(python3 src/build.py --dotcheck)로 실행.
 그림이 파일 안에 들었는지 · 강철이 근접 때 큰 패턴이 나오는지 · 코론존 화면 위치·혈창 피해 · 비스듬한 벽 미끄러짐"""
import asyncio, os, sys, json
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, R + '/tools')
os.environ.setdefault('GAME_URL', 'file://' + R + '/build/hell_survive_dotcheck.html')
import h301
from playwright.async_api import async_playwright
O = R + '/build/audit/v1117'; os.makedirs(O, exist_ok=True)
async def go(pg, k):
    await pg.evaluate("k=>document.querySelector(`#broPanel [data-b='${k}']`).click()", k)
    await pg.wait_for_function("__G.boss&&__G.state==='play'&&__G.arena", timeout=90000)
MOVE = """const mv=(vx,vy)=>{K.clear();if(vx>.38)K.add('KeyD');if(vx<-.38)K.add('KeyA');if(vy>.38)K.add('KeyS');if(vy<-.38)K.add('KeyW')};"""
async def main():
    bad = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1280, 720)
        # 1·6 코론존: 첫 순간부터 도트
        await go(pg, 'chr'); r = await pg.evaluate("()=>({sheet:!!__G.IMG.chrSheet,w:__G.IMG.chrSheet&&__G.IMG.chrSheet.width})"); print('chr', r); bad += [] if r['sheet'] and r['w'] > 1000 else ['chr sheet']
        # 3 코론존 위치: 60초 동안 화면 안에 보이는 몸 높이 비율
        r = await pg.evaluate("""()=>{const G=__G,P=G.P,K=G.keys;P.y=G.boss.y+420;P.x=G.boss.x;let n=0,vis=0,lo=1,hid=0,dy=0;%s
          for(let i=0;i<1800;i++){const a=i/30*1.4;mv(Math.cos(a),Math.sin(a));G.tick(1/30);if(i<150||!G.boss)continue;const v=G.view(),top=G.boss.y-20-360-v.cy+v.H/2,bot=top+360,s=Math.max(0,Math.min(v.H,bot)-Math.max(95,top))/360,x=Math.abs(G.boss.x-v.cx)<v.W/2+60;const q=x?s:0;n++;vis+=q;if(q<.3)hid++;dy=Math.max(dy,P.y-G.boss.y)}
          K.clear();return{vis:+(vis/n).toFixed(2),hidden:+(hid/n).toFixed(2),dy:dy|0}}""" % MOVE); print('chr view 720', r)
        await pg.evaluate("__G.render()"); await pg.screenshot(path=O + '/chr.jpg', type='jpeg', quality=75)
        # 2 강철이: 2페이즈에서 붙어 돌 때 상태별 횟수
        await go(pg, 'stl')
        r = await pg.evaluate("""()=>{const G=__G,P=G.P,K=G.keys,c={};let last='',run=0,mx=0;%s
          for(let i=0;i<90;i++)G.tick(1/30);G.boss.hp=G.boss.max*.5;
          for(let i=0;i<2400;i++){const B=G.boss;if(!B)break;if(B.hp<B.max*.35)B.hp=B.max*.5;const dx=P.x-B.x,dy=P.y-B.y,d=Math.hypot(dx,dy)||1,s=d<200?.7:d>300?-.7:0;mv(-dy/d+dx/d*s,dx/d+dy/d*s);G.tick(1/30);
            if(B.st!==last){last=B.st;if(last!=='chase'){c[last]=(c[last]||0)+1;if(last==='claw')mx=Math.max(mx,++run);else run=0}}}
          K.clear();return{c,maxClaw:mx}}""" % MOVE); print('stl', json.dumps(r)); bad += ['stl claw %d' % r['maxClaw']] if r['maxClaw'] > 4 else []
        # 5 벽 미끄러짐: 방마다 안쪽 점에서 8방향으로 1.5초 — 벽에 닿은 뒤에도 벽을 못 넘고, 비스듬한 벽에선 계속 움직임
        for k in await pg.evaluate("__G.DOT_ROOMS.map(r=>r[0])"):
            await pg.evaluate("k=>__G.dotRoomGo(k)", k); await pg.wait_for_function("k=>__G.dotRoom===k&&__G.state==='play'&&__G.arena", arg=k, timeout=90000)
            r = await pg.evaluate("""()=>{const G=__G,P=G.P,K=G.keys;for(let i=0;i<60;i++)G.tick(1/30);const v=G.view(),D=['KeyD','KeyA','KeyS','KeyW'],ex=G.arenaExit();let n=0,out=0,slid=0,stop=0,jump=0;
              for(let y=0;y<v.ah;y+=v.ah/12)for(let x=0;x<v.aw;x+=v.aw/12){if(!G.inPoly(x,y)||(ex&&y>ex.y-200))continue;for(const d of D){P.x=x;P.y=y;P.svx=P.svy=0;K.clear();K.add(d);let px=x,py=y;
                for(let i=0;i<90;i++){px=P.x;py=P.y;G.tick(1/30);const m=Math.hypot(P.x-px,P.y-py);if(!G.inPoly(P.x,P.y))out++;if(m>30)jump++;if(ex&&P.y>ex.y-60)break;const side=d==='KeyD'||d==='KeyA'?Math.abs(P.y-py):Math.abs(P.x-px);if(side>1)slid++;else if(m<.5)stop++}n++}}
              K.clear();return{n,out,slid,stop,jump}}"""); print(k, r); bad += [k] if r['out'] or r['jump'] else []
        print('bad', bad, 'errors', pg.errs[:3]); await b.close()
asyncio.run(main())
