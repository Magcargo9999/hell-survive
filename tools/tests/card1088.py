"""v10.88 스킬 카드 이펙트 pixelfx 확인: 칼날·구슬·오라·낙뢰·충격파·방어막·빙결·뼈 → build/pfx/card_*.png"""
import asyncio, os, sys
sys.path.insert(0, 'tools')
from playwright.async_api import async_playwright
from h301 import newpage
async def main():
    os.makedirs('build/pfx', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await newpage(b, 1280, 720)
        await pg.evaluate("()=>{const G=__G;G.startGame('wolf');}")
        await pg.wait_for_function("__G.state==='play'", timeout=60000)
        await pg.wait_for_function("!!__G.IMG.pfxc", timeout=60000)
        await pg.evaluate("""()=>{const G=__G,P=G.P;for(const id of ['blade','orb','aura','thunder','nova','guard','freeze','shard'])for(let i=0;i<5;i++){const u=G.UPGRADES.find(u=>u.id===id);G.takeCard(u);}
          P.shield=99;for(let i=0;i<14;i++)G.spawnEnemy();for(const e of G.enemies){const a=Math.random()*6.28;e.x=P.x+Math.cos(a)*(120+Math.random()*220);e.y=P.y+Math.sin(a)*(90+Math.random()*160);}}""")
        for i in range(5):
            await pg.evaluate("()=>{const G=__G;G.P.hp=G.P.max;G.P.inv=9;for(const e of G.enemies){e.hp=e.max=1e7;if(Math.random()<0.4)G.freezeE(e,true);} }")
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'build/pfx/card_{i}.png')
        print('errors', pg.errs[:5]); await b.close()
asyncio.run(main())
