# v11.09 보스방 점검: 도트확인 빌드에서 보스방 버튼 전부 눌러 입장 · 마왕 없음 · 출발점이 걷는 곳 안 · 위로 걸어 다님 · G 걷는 곳 표시 스크린샷 · F 빠르게 · 오류 0
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('GAME_URL', 'file://' + os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'build', 'hell_survive_dotcheck.html'))
import h301
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1280, 720)
        os.makedirs('build/room', exist_ok=True)
        await pg.screenshot(path='build/room/list.png', full_page=True)
        keys = await pg.evaluate("__G.DOT_ROOMS.map(q=>q[0])")
        n = await pg.evaluate("document.querySelectorAll('#broPanel [data-r]').length")
        print('buttons', n, 'rooms', len(keys)); bad = []
        for k in keys:
            await pg.evaluate("k=>document.querySelector(`#broPanel [data-r='${k}']`).click()", k)
            await pg.wait_for_function("__G.state==='play' && __G.arena", timeout=60000)
            r = await pg.evaluate("()=>{const G=__G,P=G.P; return {boss:!!G.boss, start:G.inPoly(P.x,P.y), x:P.x|0, y:P.y|0, en:G.enemies.length}}")
            await pg.keyboard.down('KeyW')
            d1 = await pg.evaluate("()=>{const G=__G,P=G.P,y=P.y; for(let i=0;i<30;i++)G.tick(1/30); return y-P.y}")
            await pg.keyboard.press('KeyF')
            d2 = await pg.evaluate("()=>{const G=__G,P=G.P,y=P.y; for(let i=0;i<30;i++)G.tick(1/30); return y-P.y}")
            await pg.keyboard.up('KeyW')
            r['walk'] = [round(d1), round(d2)]; r['inside'] = await pg.evaluate("__G.inPoly(__G.P.x,__G.P.y)")
            await pg.keyboard.press('KeyG')
            fast = await pg.evaluate("()=>{__G.tick(1/30); __G.render(); return [__G.dotRoomG, __G.P.dotFast>0]}")
            await pg.screenshot(path=f'build/room/{k}.png')
            await pg.keyboard.press('KeyG')
            await pg.evaluate("()=>{__G.tick(1/30);__G.render()}"); await pg.screenshot(path=f'build/room/{k}_plain.png')
            r['g_f'] = fast; print(k, json.dumps(r, ensure_ascii=False))
            if r['boss'] or not r['start'] or not r['inside'] or r['walk'][0] < 40 or r['walk'][1] < r['walk'][0] * 1.5 or not all(fast): bad.append(k)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        print('bad', bad, 'errors', pg.errs[:5])
        await b.close()
asyncio.run(main())
