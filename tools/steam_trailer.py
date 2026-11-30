"""스팀 트레일러 프레임 캡처 (게임 코드는 건드리지 않음). 사용: PYTHONPATH=tools python3 tools/steam_trailer.py <구간 a|b> [프레임수]
구간 a = 늑대 필드(성장·진화·대군), 구간 b = 타락천사 마왕방. 결과 build/steam/trailer/<구간>/00000.jpg ... (30fps, 1920x1080, HUD 켜짐)"""
import asyncio, sys, os, shutil, time
from playwright.async_api import async_playwright
from h301 import newpage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'build', 'steam', 'trailer')
# 한 프레임: 조이스틱으로 피하며 맴돌기 → 1/30초 진행 → 그리기. 상태가 선택창이면 알려 준다.
STEP = """(a)=>{const G=__G,P=G.P,j=G.joy;const mode=a.mode,t=a.t;
 if(G.state!=='play'){return G.state}
 let tx=0,ty=0;
 if(mode==='boss'&&G.boss){const b=G.boss;let dx=P.x-b.x,dy=P.y-b.y;const d=Math.hypot(dx,dy)||1;const R=a.R||190;const rad=(d-R)/R;
  const px=-dy/d,py=dx/d;const s=Math.sin(t*0.5)>0?1:-1;tx=-dx/d*rad*1.4+px*s*0.9;ty=-dy/d*rad*1.4+py*s*0.9}
 else{let rx=0,ry=0;for(const e of G.enemies){const dx=P.x-e.x,dy=P.y-e.y,d2=dx*dx+dy*dy;if(d2<90000&&d2>1){const d=Math.sqrt(d2);rx+=dx/d*(1-d/300);ry+=dy/d*(1-d/300)}}
  const w=t*0.9;tx=rx*0.55+Math.cos(w)*0.8;ty=ry*0.55+Math.sin(w)*0.8}
 const m=Math.hypot(tx,ty)||1;const k=Math.min(1,m);j.on=true;j.x=tx/m*k;j.y=ty/m*k;
 P.hp=P.max;G.tick(1/30);G.render();return G.state}"""
# 적을 늑대 둘레에 모아 첫 장면부터 빽빽하게 (멀리 흩어진 적은 둘레 300~520px 고리로 옮긴다, 모자라면 더 부른다)
GATHER = """()=>{const G=__G,P=G.P;if(G.enemies.length<75){for(let i=0;i<25;i++)G.spawnEnemy()}
 for(const e of G.enemies){if(e.boss||e.kind==='boss')continue;const dx=e.x-P.x,dy=e.y-P.y;if(dx*dx+dy*dy>640*640){const a=Math.random()*6.283,r=300+Math.random()*220;e.x=P.x+Math.cos(a)*r;e.y=P.y+Math.sin(a)*r}}}"""
async def shot(pg, path):
    await pg.screenshot(path=path, type='jpeg', quality=93)
async def main():
    seg = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 99999
    d = os.path.join(OUT, seg); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await newpage(b, 1920, 1080)
        await pg.evaluate("()=>{__G.SAVE.set.speed=0}")   # 실시간 루프는 멈추고 우리가 프레임을 하나씩 민다
        idx = 0; t0 = time.time()
        async def snap(n=1):
            nonlocal idx
            for _ in range(n):
                await shot(pg, os.path.join(d, f'{idx:05d}.jpg')); idx += 1
        async def hold_choice(frames, pick):
            """선택창(카드·갈림길)을 보여 주고 고른다"""
            await pg.wait_for_timeout(450); await pg.evaluate("()=>{__G.render()}"); 
            n1 = frames // 2; await snap(n1); await pg.wait_for_timeout(300); await snap(frames - n1)
            await pg.evaluate(pick)
        if seg == 'a':
            await pg.evaluate("()=>{const G=__G;G.SAVE.chars.wolf=true;G.startGame('wolf');window.__rt=1;window.__fin=0;__lv(4);G.setT(150);for(let i=0;i<70;i++)G.spawnEnemy();__G.P.hp=__G.P.max}")
            await pg.evaluate(GATHER)
            await pg.evaluate("()=>{}")
            await pg.wait_for_timeout(500)
            LV = "()=>{const G=__G;G.addExp(G.P.need)}"
            CAST = "()=>{try{__G.cast()}catch(e){}}"
            QUIET = lambda n: "()=>{const G=__G;let g=0;while(G.P.lvl<%d&&g++<999){if(__s())continue;if(G.state==='play'){__cond();G.P.hp=G.P.max;G.addExp(G.P.need);G.tick(1/30)}else break}while(__s());}" % n
            ev = {110: LV, 200: LV, 270: LV, 340: QUIET(9), 345: LV,      # 5,6,7 카드 → 9까지 조용히 → 10 갈림길
                  700: QUIET(19), 705: LV, 800: CAST, 880: CAST, 950: CAST}                                  # 19까지 조용히 → 20 최종 진화
            t = 0; maxf = N; done = set()
            while idx < maxf:
                st = await pg.evaluate(STEP, {'mode': 'field', 't': t / 30}); t += 1
                if st == 'play':
                    await snap()
                    if idx % 12 == 0: await pg.evaluate(GATHER)
                    for k in sorted(ev):
                        if idx >= k and k not in done: done.add(k); await pg.evaluate(ev[k]); break
                elif st == 'levelup':
                    title = await pg.evaluate("()=>document.getElementById('levelTitle').textContent")
                    fork = ('갈림길' in title) or ('최종' in title)
                    await hold_choice(44 if fork else 24, "()=>{__s()}")
                elif st == 'evolve':
                    await pg.evaluate("()=>{__G.tick(1/30);__G.render()}"); await snap()
                else:
                    await pg.evaluate("()=>{__s()}")
                if idx % 60 == 0: print('a', idx, 'lv', await pg.evaluate("()=>__G.P.lvl"), 'st', st, int(time.time() - t0), 's', flush=True)
        if seg == 'b':
            await pg.evaluate("()=>{const G=__G;G.SAVE.chars.wolf=true;G.SAVE.diff.max=5;G.SAVE.shards=999;G.SAVE.diff.sel=4;G.startGame('wolf');window.__rt=1;window.__fin=0;G.P.bossK='angel';__lv(25);G.enemies.length=0;G.raiseCastle();G.enterArena();}")
            for _ in range(60):
                r = await pg.evaluate("()=>{const G=__G;for(let i=0;i<30;i++){if(G.state!=='play'){if(!__s()){try{G.pick(0)}catch(e){}}continue}G.P.hp=G.P.max;G.P.inv=9;G.tick(1/30)}return [!!G.arena,!!G.boss]}")
                await pg.wait_for_timeout(400)
                if r[0] and r[1]: break
            await pg.wait_for_timeout(5000)
            await pg.evaluate("()=>{const G=__G;for(let i=0;i<330;i++){if(G.state!=='play'){__s();continue}G.P.hp=G.P.max;G.P.inv=9;G.tick(1/30)}}")
            CAST = "()=>{try{__G.cast()}catch(e){}}"; ev = {60: CAST, 200: CAST, 330: CAST}; done = set(); t = 0
            while idx < N:
                st = await pg.evaluate(STEP, {'mode': 'boss', 't': t / 30, 'R': 175}); t += 1
                if st == 'play':
                    await snap()
                    for k in sorted(ev):
                        if idx >= k and k not in done: done.add(k); await pg.evaluate(ev[k]); break
                else: await pg.evaluate("()=>{__s()}")
                if idx % 60 == 0: print('b', idx, 'st', st, 'boss', await pg.evaluate("()=>{const b=__G.boss;return b?Math.round(b.hp/b.max*100):-1}"), int(time.time() - t0), 's', flush=True)
        print('seg', seg, 'frames', idx, 'errs', pg.errs[:2]); await b.close()
asyncio.run(main())
