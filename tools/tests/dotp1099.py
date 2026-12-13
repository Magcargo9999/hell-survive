# v10.99 플레이어 도트 확인: 도트확인 빌드에서 플레이어 형태 버튼 전부 눌러 시작 · 이동·공격·스킬·H 피격·J 사망 · 오류 0
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('GAME_URL', 'file://' + os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'build', 'hell_survive_dotcheck.html'))
import h301
from playwright.async_api import async_playwright
SHOT = set(sys.argv[1:])
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1100, 680)
        await pg.screenshot(path='build/dotp/list.png')
        keys = await pg.evaluate("Object.keys(__G.DOTP)")
        n = await pg.evaluate("document.querySelectorAll('#broPanel .dpB').length")
        print('buttons', n, 'keys', len(keys)); bad = []
        for k in keys:
            await pg.evaluate("k=>document.querySelector(`#broPanel .dpB[data-p='${k}']`).click()", k)
            await pg.wait_for_function("__G.state==='play'", timeout=30000)
            r = await pg.evaluate("""()=>{const G=__G,P=G.P; const o={form:P.form,route:P.route,fin:P.fin,skill:P.skill,hp:P.max};
              for(let i=0;i<60;i++){P.ax=1;G.tick(1/30)}
              if(P.skill){P.skT=0;G.cast()} for(let i=0;i<40;i++)G.tick(1/30); return o}""")
            await pg.keyboard.press('KeyH'); await pg.evaluate("()=>{for(let i=0;i<6;i++)__G.tick(1/30)}")
            if k in SHOT: await pg.screenshot(path=f'build/dotp/{k.replace(":","_")}_hit.png')
            await pg.keyboard.press('KeyJ'); st = await pg.evaluate("__G.state")
            await pg.evaluate("()=>{for(let i=0;i<20;i++)__G.tick(1/30)}")
            if k in SHOT: await pg.screenshot(path=f'build/dotp/{k.replace(":","_")}_die.png')
            await pg.evaluate("()=>{for(let i=0;i<70;i++)__G.tick(1/30)}"); st2 = await pg.evaluate("__G.state")
            if k in SHOT: await pg.screenshot(path=f'build/dotp/{k.replace(":","_")}.png')
            print(k, json.dumps(r, ensure_ascii=False), st, st2)
            if st != 'dead' or st2 != 'play': bad.append(k)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(150)
        print('bad', bad, 'errors', pg.errs[:5])
        await b.close()
asyncio.run(main())
