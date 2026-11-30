"""스팀 상점용 인게임 스크린샷 (1920x1080). 사용: PYTHONPATH=tools python3 tools/steam_shots.py [장면...]  결과: build/steam/shot_<장면>.png"""
import asyncio, sys, os
from playwright.async_api import async_playwright
from h301 import newpage
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'build', 'steam')
RUN = "(n)=>{const G=__G;for(let i=0;i<n;i++){if(G.state!=='play'){if(!__s()){try{G.pick(0)}catch(e){}}continue}G.P.hp=G.P.max;G.P.inv=9;G.tick(1/30)}return G.state}"
SCENES = {
 'start': None,
 'wolf': "()=>{const G=__G;G.SAVE.chars.wolf=true;G.startGame('wolf');window.__rt=1;__lv(22);G.setT(560);for(let i=0;i<200;i++)G.spawnEnemy();}",
 'snail': "()=>{const G=__G;G.startGame('snail');window.__rt=2;__lv(22);G.setT(560);for(let i=0;i<200;i++)G.spawnEnemy();}",
 'chimera': "()=>{const G=__G;G.startGame('chimera');window.__rt=2;__lv(22);G.setT(500);for(let i=0;i<200;i++)G.spawnEnemy();}",
 'boss': "()=>{const G=__G;G.SAVE.diff.max=5;G.SAVE.shards=999;G.SAVE.diff.sel=4;G.startGame('snail');window.__rt=2;G.P.bossK='angel';__lv(25);G.enemies.length=0;G.raiseCastle();G.enterArena();}",
}
async def main():
    names = sys.argv[1:] or list(SCENES)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n in names:
            pg = await newpage(b, 1920, 1080)
            js = SCENES[n]
            if js: await pg.evaluate(js)
            await pg.evaluate(RUN, (210 if n!='boss' else 0) if js else 0)
            if n=='boss':
                for _ in range(40):
                    r = await pg.evaluate("()=>{const G=__G;for(let i=0;i<30;i++){if(G.state!=='play'){if(!__s()){try{G.pick(0)}catch(e){}}continue}G.P.hp=G.P.max;G.P.inv=9;G.tick(1/30)}return [!!G.arena,!!G.boss]}")
                    await pg.wait_for_timeout(500)
                    if r[0] and r[1]: break
                await pg.wait_for_timeout(8000)
                await pg.evaluate(RUN, 240)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(OUT, f'shot_{n}.png'))
            print(n, 'errs', pg.errs[:2]); await pg.close()
        await b.close()
asyncio.run(main())
