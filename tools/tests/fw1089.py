"""v10.89 공허의 마해룡 포식자의 파도 새 모션 확인 → build/pfx/fw_*.png (오른쪽·왼쪽 위·아래 세 방향)"""
import asyncio, os, sys
sys.path.insert(0, 'tools')
from playwright.async_api import async_playwright
from h301 import newpage
async def main():
    os.makedirs('build/pfx', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await newpage(b, 1280, 720)
        await pg.evaluate("()=>{const G=__G;G.SAVE.chars.fish=true;G.startGame('fish');}")
        await pg.wait_for_function("__G.state==='play'", timeout=60000)
        await pg.evaluate("()=>__lv(21)")
        await pg.wait_for_function("!!__G.IMG.pfxf && !!__G.IMG.fish2", timeout=60000)
        print(await pg.evaluate("({form:__G.P.form,skill:__G.P.skill})"))
        for n, (dx, dy) in enumerate([(1, 0), (-0.7, -0.7), (0, 1)]):
            await pg.evaluate(f"()=>{{const G=__G,P=G.P;for(let i=0;i<10;i++)G.spawnEnemy();for(const e of G.enemies){{e.hp=e.max=1e6;e.x=P.x+{dx}*(150+Math.random()*400)+(Math.random()-0.5)*120;e.y=P.y+{dy}*(150+Math.random()*400)+(Math.random()-0.5)*120;}}P.lastX={dx};P.lastY={dy};P.skT=0;P.hp=P.max;G.cast();}}")
            for i, w in enumerate([60, 200, 250]):
                await pg.wait_for_timeout(w); await pg.screenshot(path=f'build/pfx/fw_{n}_{i}.png')
            await pg.wait_for_timeout(1500)
        print('errors', pg.errs[:5]); await b.close()
asyncio.run(main())
