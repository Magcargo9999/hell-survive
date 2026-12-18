# v11.10 보스방 맞춤 확대: 넓은 화면(1920·2560·3440)에서 보스방 11곳 — 맵 끝까지 걸어가도 화면에 맵 밖(빈 공간)이 안 보이는지
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('GAME_URL', 'file://' + os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'build', 'hell_survive_dotcheck.html'))
import h301
from playwright.async_api import async_playwright
SIZES = [(1920, 1080), (2560, 1440), (3440, 1440)]
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); bad = []
        for (w, h) in SIZES:
            pg = await h301.newpage(b, w, h); os.makedirs('build/fit', exist_ok=True)
            for k in await pg.evaluate("__G.DOT_ROOMS.map(q=>q[0])"):
                await pg.evaluate("k=>__G.dotRoomGo(k)", k)
                await pg.wait_for_function("__G.state==='play' && __G.arena", timeout=60000)
                worst = await pg.evaluate("""()=>{const G=__G,P=G.P; let worst=0, z=0;
                  const v0=G.view(); const pts=[[0,0],[v0.aw,0],[0,v0.ah],[v0.aw,v0.ah],[v0.aw/2,0],[v0.aw/2,v0.ah],[0,v0.ah/2],[v0.aw,v0.ah/2]];
                  for(const [x,y] of pts){ P.x=x; P.y=y; for(let i=0;i<40;i++)G.tick(1/30); const v=G.view(); z=v.ZM;
                    const o=Math.max(0,-(v.cx-v.W/2), (v.cx+v.W/2)-v.aw, -(v.cy-v.H/2), (v.cy+v.H/2)-v.ah); worst=Math.max(worst,o);}
                  return [Math.round(worst), +z.toFixed(3), v0.aw, v0.ah]}""")
                if k in ('monkey', 'shk', 'fw'):
                    await pg.evaluate("()=>{const G=__G,P=G.P,v=G.view(); P.x=0; P.y=v.ah/2; for(let i=0;i<40;i++)G.tick(1/30); G.render()}")
                    await pg.screenshot(path=f'build/fit/{k}_{w}.png')
                print(w, k, worst)
                if worst[0] > 1: bad.append((w, k))
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
            print(w, 'errors', pg.errs[:3]); await pg.close()
        print('bad', bad)
        await b.close()
asyncio.run(main())
