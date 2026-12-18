"""v10.82 기타 → 마왕 도트 확인: 목록 → 보스방 → Esc 목록 → 세이브가 들어가기 전 그대로인지 (혈랑왕은 SAVE를 바꾸는 경로)"""
import asyncio, json
from playwright.async_api import async_playwright
URL = 'file:///home/claude/hell-survive/build/hell_survive.html'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto(URL, timeout=180000); await pg.wait_for_function('!!(window.__G && __G.startGame)', timeout=180000); await pg.wait_for_timeout(2500)
        before = await pg.evaluate("localStorage.getItem('hellSurvivorSave1')")
        await pg.click('#etcBtn'); await pg.wait_for_timeout(300); await pg.click('#dotBtn'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='build/chk/dot_list.png')
        n = await pg.evaluate("document.querySelectorAll('#dotList .broB').length"); print('목록 버튼', n)
        for k in ['monkey', 'fw', 'vft']:
            await pg.click(f'#dotList .broB[data-b="{k}"]')
            for _ in range(80):
                if await pg.evaluate("__G.state==='play' && !!__G.boss"): break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(4000)
            await pg.keyboard.press('KeyK'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'build/chk/dot_{k}.png')
            st = await pg.evaluate("[__G.state, __G.boss && __G.boss.bk, Math.round(__G.boss.hp/__G.boss.max*100)]"); print(k, st)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(600)
            print(' 목록 다시 열림', await pg.evaluate("document.getElementById('dotBox').classList.contains('show')"))
        for k in ['bear', 'fw']:   # v11.09 보스방 점검
            await pg.click(f'#dotList .broB[data-r="{k}"]')
            await pg.wait_for_function("__G.state==='play' && !!__G.arena", timeout=60000); await pg.wait_for_timeout(1500)
            await pg.keyboard.press('KeyG'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'build/chk/dotroom_{k}.png'); print('room', k, await pg.evaluate("[!!__G.boss, __G.dotRoom, __G.dotRoomG]"))
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(600)
        for k in ['fish:2', 'wolf:1:crimson', 'ghost:2k']:   # v10.99 플레이어
            await pg.click(f'#dotList .dpB[data-p="{k}"]')
            await pg.wait_for_function("__G.state==='play'", timeout=60000); await pg.wait_for_timeout(1500)
            await pg.keyboard.press('KeyH'); await pg.wait_for_timeout(150); await pg.keyboard.press('KeyJ'); await pg.wait_for_timeout(400)
            d = await pg.evaluate("__G.state"); await pg.wait_for_timeout(2800); a = await pg.evaluate("[__G.state, __G.P.char, __G.P.form]")
            await pg.screenshot(path=f'build/chk/dotp_{k.replace(":","_")}.png'); print(k, d, a)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(600)
        after = await pg.evaluate("localStorage.getItem('hellSurvivorSave1')")
        print('세이브 그대로', before == after, 'errors', errs)
        await b.close()
asyncio.run(main())
