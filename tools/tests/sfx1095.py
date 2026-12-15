"""v10.95 마왕별 효과음: 묶음(sfxb.ogg) 불러오기 · 모든 키 재생 · 도트 확인 목록으로 마왕마다 들어가 실제로 난 소리 키 기록
GAME_URL=http://localhost:포트/index.html 로 (분리 배포본 — 소리 파일을 따로 불러온다)"""
import asyncio, os, json
from playwright.async_api import async_playwright
URL = os.environ.get('GAME_URL', 'http://localhost:8765/index.html')
SEC = float(os.environ.get('SEC', '22'))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto(URL, timeout=180000); await pg.wait_for_function('!!(window.__G && __G.startGame)', timeout=180000); await pg.wait_for_timeout(1500)
        await pg.mouse.click(5, 5); await pg.evaluate('__G.audioInit()')
        await pg.wait_for_function('__G.sfxState().bufB && __G.sfxState().buf', timeout=60000)
        st = await pg.evaluate('__G.sfxState()'); print('소리 묶음', st)
        keys = await pg.evaluate('Object.keys(__G.SFXB)'); bad = []
        for i in range(0, len(keys), 12):   # 동시에 28개까지라 12개씩 나눠 튼다
            bad += await pg.evaluate("""(ks) => { const bad = []; for (const k of ks) { const n0 = __G.sfxState().live; __G.sfx('hit', k); if (__G.sfxState().live <= n0) bad.push(k); } return bad; }""", keys[i:i + 12])
            await pg.wait_for_timeout(2700)
        print('전체 키', len(keys), '재생 안 된 키', bad[:20])
        await pg.evaluate('window.__sfxLog = []')
        await pg.click('#etcBtn'); await pg.wait_for_timeout(300); await pg.click('#dotBtn'); await pg.wait_for_timeout(300)
        ks = await pg.evaluate("[...document.querySelectorAll('#dotList .broB[data-b]')].map(b => b.dataset.b)")
        only = os.environ.get('ONLY'); ks = only.split(',') if only else ks
        res = {}
        for k in ks:
            await pg.evaluate('window.__sfxLog = []')
            await pg.click(f'#dotList .broB[data-b="{k}"]')
            for _ in range(120):
                if await pg.evaluate("__G.state==='play' && !!__G.boss"): break
                await pg.wait_for_timeout(250)
            t = 0
            while t < SEC:
                await pg.wait_for_timeout(2000); t += 2
                if t % 6 == 0: await pg.keyboard.press('KeyK')   # 마왕 체력 -20% → 페이즈 전환 소리
            log = await pg.evaluate('window.__sfxLog.slice()')
            c = {}
            for v in log: c[v] = c.get(v, 0) + 1
            res[k] = c; print(k, ' '.join(f'{a}:{n}' for a, n in sorted(c.items())))
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(800)
            if not await pg.evaluate("document.getElementById('dotBox').classList.contains('show')"):
                await pg.click('#etcBtn'); await pg.wait_for_timeout(300); await pg.click('#dotBtn'); await pg.wait_for_timeout(300)
        json.dump(res, open('build/chk/sfx1095.json', 'w'), ensure_ascii=False)
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())
