"""v10.78 웹 데모 검증: demo/ 폴더를 로컬 서버로 띄워 확인한다.
사용: python3 src/build.py --demo && python3 tools/tests/demo1078.py [포트]
결과 표 + 스크린샷 build/demo_shots/*.png"""
import asyncio, json, os, sys, subprocess, time, functools, http.server, threading
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
SHOT = os.path.join(ROOT, 'build', 'demo_shots'); os.makedirs(SHOT, exist_ok=True)
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.join(ROOT, 'demo'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(Q, directory=os.path.join(ROOT, 'demo')))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{PORT}/index.html'
LATER = ['원예의 여왕', '해군 제독', '파리지옥', '어인왕', '백곰', '루드라', '릴세르카', '화염죄수', '불구렁이', '화염 호랑이', '도깨비', '반업수', '강철이', '티탄', '암전의 사냥꾼',
         '쌍두천사', '각성한 원숭이', '시체고래', '온실주', '팔한지옥', '팔열지옥', '타르타로스', '판데모니움', '어인섬', '악마 식물원', '업경', '해저좀비', '가시관 무당벌레', '서리혈랑', '황금 악마 임프']
rows = []
def ok(name, cond, note=''):
    rows.append((name, bool(cond), note)); print(('ok   ' if cond else 'FAIL ') + name + ('  — ' + str(note) if note else ''))

async def page(b, save=None, w=1280, h=800, mob=False):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
    pg.on('requestfailed', lambda r: errs.append('requestfailed: ' + r.url))
    if save is not None: await ctx.add_init_script('if(!sessionStorage.getItem("__sv")){sessionStorage.setItem("__sv","1");localStorage.setItem("hellSurvivorSave1",' + json.dumps(json.dumps(save)) + ')}')
    await pg.goto(URL)
    await pg.wait_for_function('window.__G&&__G.ready', timeout=90000); await pg.wait_for_timeout(600)
    pg.errs = errs; return ctx, pg

async def txt(pg, sel): return await pg.evaluate(f"()=>{{const e=document.querySelector({json.dumps(sel)});return e?e.innerText:''}}")
def later(t): return [w for w in LATER if w in t]

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        # ① 처음 켠 데모
        ctx, pg = await page(b)
        ok('제목', (await pg.title()) == '먹이에서 마왕까지 — 데모', await pg.title())
        await pg.screenshot(path=SHOT + '/01_start.png')
        ok('[의견·후원] 버튼 (오른쪽 위)', await pg.evaluate("()=>{const e=document.getElementById('demoBtn');return !!e&&e.offsetParent!==null}"))
        await pg.click('#demoBtn'); await pg.wait_for_timeout(300)
        r = await pg.evaluate("()=>({open:document.getElementById('demoBox').classList.contains('show'),form:getComputedStyle(document.getElementById('dFormRow')).display,don:getComputedStyle(document.getElementById('dDonRow')).display,none:getComputedStyle(document.getElementById('dNone')).display})")
        await pg.screenshot(path=SHOT + '/02_feedback_empty.png')
        ok('의견·후원 창 열림 · 링크가 비면 줄 숨김', r['open'] and r['form'] == 'none' and r['don'] == 'none' and r['none'] != 'none', r)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        ok('Esc로 닫힘 · 게임이 시작되지 않음', await pg.evaluate("()=>!document.getElementById('demoBox').classList.contains('show')&&__G.state==='menu'"))
        await pg.evaluate("()=>{__DEMO.links.form='https://docs.google.com/forms/d/e/TEST/viewform?usp=pp_url';__DEMO.links.formEnv='entry.123';__DEMO.links.donate='https://example.com/donate'}")
        await pg.click('#demoBtn'); await pg.wait_for_timeout(200)
        r = await pg.evaluate("()=>({form:getComputedStyle(document.getElementById('dFormRow')).display,don:getComputedStyle(document.getElementById('dDonRow')).display,url:__DEMO.formUrl()})")
        await pg.screenshot(path=SHOT + '/03_feedback_links.png')
        ok('링크가 있으면 두 줄 보임 · 폼 주소에 환경 미리 채움', r['form'] != 'none' and r['don'] != 'none' and 'entry.123=' in r['url'] and '%EB%8D%B0%EB%AA%A8' in r['url'], r['url'][:160])
        async with pg.expect_popup() as pop: await pg.click('#dFormBtn')
        p2 = await pop.value; ok('새 탭으로 열림', 'docs.google.com' in p2.url or p2.url != URL, p2.url[:80]); await p2.close()
        await pg.click('#demoClose'); await pg.wait_for_timeout(200)
        ok('[닫기]로 닫힘', await pg.evaluate("()=>!document.getElementById('demoBox').classList.contains('show')"))
        # 기타: 연습장만
        await pg.click('#etcBtn'); await pg.wait_for_timeout(300)
        vis = await pg.evaluate("()=>[...document.querySelectorAll('#etcBox .etcrow')].filter(e=>e.offsetParent!==null).map(e=>e.querySelector('b').innerText)")
        await pg.screenshot(path=SHOT + '/04_etc.png')
        ok('기타: 연습장만 보임', vis == ['연습장'], vis)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        # 보스 러시
        await pg.evaluate("()=>{for(const o of document.querySelectorAll('.overlay'))if(o.id!=='startBox')o.classList.remove('show')}")
        rb = await txt(pg, '#rushBtn'); await pg.click('#rushBtn'); await pg.wait_for_timeout(200); hint = await txt(pg, '#hint')
        ok('보스 러시: 잠금 + 정식판 표시 · 누르면 정식판 안내', '정식판' in rb and '정식판' in hint and not await pg.evaluate("()=>__G.rush||false"), (rb, hint))
        await pg.hover('#rushBtn'); await pg.wait_for_timeout(200); await pg.screenshot(path=SHOT + '/05_rush_locked.png')
        ok('설정 버전 표시', (await pg.evaluate("()=>{document.getElementById('setBtn').click();const v=document.getElementById('setVer').textContent;document.getElementById('setBox').classList.remove('show');return v}")).startswith('데모 v'))
        ok('콘솔 오류 0 (첫 화면)', not pg.errs, pg.errs[:5]); await ctx.close()

        # ② 예전 기록이 많은 세이브 (지하 45층 · 25·30층 마왕 처치 · 20층 클리어)
        old = {'shards': 99999, 'diff': {'max': 44, 'sel': 30, 'clr': 44}, 'dex': {'kills': {'boss16': 1, 'boss19': 1, 'boss12': 1, 'boss': 3, 'boss2': 2, 'boss27': 1, 'boss4': 1, 'boss6': 1, 'boss7': 1, 'boss8': 1}, 'seen': {}},
               'rush': {'open': True, 'o30': True}, 'ch': {'open': True}, 'chars': {'wolf': True, 'snail': True, 'archer': True, 'chimera': True, 'lizard': True, 'twins': True, 'ghost': True, 'gun': True}}
        ctx, pg = await page(b, old)
        r = await pg.evaluate("()=>({max:__G.SAVE.diff.max,sel:__G.SAVE.diff.sel,ready:__DEMO.rushReady(),open:__G.OPEN_TIER})")
        ok('예전 기록이 있어도 지하 10층까지 · 보스 러시 잠김', r['max'] == 9 and r['sel'] <= 9 and r['ready'] is False and r['open'] == 9, r)
        tabs = await pg.evaluate("()=>[...document.querySelectorAll('#hellTabs button')].map(b=>({t:b.innerText,d:b.disabled}))")
        ok('지옥 탭: 1·2지옥 열림 · 3지옥 이후 정식판 잠금', tabs[0]['d'] is False and tabs[1]['d'] is False and all(t['d'] and '정식판' in t['t'] for t in tabs[2:]), tabs)
        await pg.click('#hellTabs button:nth-child(2)'); await pg.wait_for_timeout(200)
        fl = await pg.evaluate("()=>[...document.querySelectorAll('#hellFloors button')].map(b=>({t:b.innerText,d:b.disabled}))")
        ok('층: 지하 6~10층 열림', len(fl) == 5 and not any(f['d'] for f in fl), fl)
        await pg.screenshot(path=SHOT + '/06_floors.png')
        await pg.hover('#hellTabs button:nth-child(3)'); await pg.wait_for_timeout(200); await pg.screenshot(path=SHOT + '/07_floor_tip.png')
        await pg.click('#diffPlus'); await pg.click('#diffPlus'); await pg.wait_for_timeout(100)
        ok('▶로 지하 11층 이상 못 감', await pg.evaluate("()=>__G.SAVE.diff.sel<=9"))
        await pg.click('#rushBtn'); await pg.wait_for_timeout(100)
        ok('boss16·boss19 처치 기록이 있어도 보스 러시 안 열림', '정식판' in await txt(pg, '#hint') and not await pg.evaluate("()=>!!__G.rush"))
        cards = await txt(pg, '#charCards')
        ok('마계 물고기: 정식판에서 해금', '정식판에서 해금' in cards and '지하 20층' not in cards)
        # 상점 · 도감 · 업적 · 심장 · 가챠 문구
        leaks = {}
        await pg.click('#soulBtn'); await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#shopBox .hubtabs button, #shopBox button')].find(x=>x.innerText.includes('캐릭터 상점'));b&&b.click()}"); await pg.wait_for_timeout(300)
        t = await txt(pg, '#shopBox'); leaks['상점'] = later(t); await pg.screenshot(path=SHOT + '/08_shop_char.png'); await pg.keyboard.press('Escape')
        await pg.evaluate("()=>__G.openDex()"); await pg.wait_for_timeout(500)
        for tab in ['char', 'mon', 'heart']:
            await pg.evaluate(f"()=>{{const b=document.querySelector('.dextabs button[data-dt={tab}]');b&&b.click()}}"); await pg.wait_for_timeout(700)
            t = await pg.evaluate("()=>[...document.querySelectorAll('#dexList > *')].filter(e=>e.offsetParent!==null).map(e=>e.innerText).join('\\n')")
            leaks['도감 ' + tab] = later(t); await pg.screenshot(path=SHOT + f'/09_dex_{tab}.png')
        await pg.keyboard.press('Escape')
        await pg.evaluate("()=>__G.openAch()"); await pg.wait_for_timeout(300)
        t = await txt(pg, '#achBox'); leaks['업적'] = later(t); await pg.screenshot(path=SHOT + '/10_ach.png')
        ok('업적: 정식판 업적은 개수만', '정식판 업적' in t, t.split('\n')[0] if t else '')
        await pg.keyboard.press('Escape')
        await pg.evaluate("()=>__DEMO.heart()"); await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{const b=document.getElementById('hHelpBtn');b&&b.click()}"); await pg.wait_for_timeout(200)
        t = await txt(pg, '#heartBox'); leaks['마왕 심장'] = later(t); await pg.screenshot(path=SHOT + '/11_heart.png'); await pg.keyboard.press('Escape')
        await pg.evaluate("()=>__DEMO.gacha()"); await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const b=document.getElementById('gTabDex');b&&b.click()}"); await pg.wait_for_timeout(400)
        t = await txt(pg, '#gachaBox'); leaks['스킨 가챠'] = later(t); await pg.keyboard.press('Escape')
        ok('상점·도감·업적·심장·가챠에 3지옥 이후 이름 없음', not any(leaks.values()), {k: v for k, v in leaks.items() if v})
        # 챌린지 풀
        r = await pg.evaluate("()=>({pool:__G.chBossPool(),sets:__G.chClearedSets()})")
        ok('챌린지 마왕 풀: 지하 10층 안 마왕 + 촉수마왕·삼위일체 (온실주 없음)', all(k in ['monkey', 'eye', 'slm', 'skel', 'angel', 'shk', 'tox', 'ab', 'tri', 'fw'] for k in r['pool']), r)
        ok('콘솔 오류 0 (예전 세이브 · 창들)', not pg.errs, pg.errs[:5])
        # ③ 지하 10층 마왕 처치 → 데모 끝
        await pg.evaluate("()=>{for(const o of document.querySelectorAll('.overlay'))if(o.id!=='startBox')o.classList.remove('show');__G.SAVE.diff.sel=9;__G.startGame('wolf')}")
        for _ in range(80):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("()=>__G.state==='play'"): break
        await pg.evaluate("()=>{const G=__G,P=G.P;P.inv=999;G.raiseCastle();G.enterArena()}")
        for _ in range(80):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("()=>!!__G.boss&&__G.boss.hp>0"): break
        await pg.keyboard.press('KeyP'); await pg.wait_for_timeout(300)
        ok('일시정지에 [의견·후원] · 일시정지에서만 열림', await pg.evaluate("()=>{document.getElementById('pDemoBtn').click();return document.getElementById('demoBox').classList.contains('show')}"))
        await pg.screenshot(path=SHOT + '/12_pause_feedback.png')
        await pg.evaluate("()=>{document.getElementById('demoClose').click()}"); await pg.keyboard.press('KeyP'); await pg.wait_for_timeout(200)
        ok('게임 중(일시정지 아님)엔 안 열림', await pg.evaluate("()=>{__DEMO.boxOpen();return !document.getElementById('demoBox').classList.contains('show')}"))
        await pg.evaluate("()=>{const G=__G,e=G.boss;e.hp=0;G.bossDefeated()}")
        for _ in range(120):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("()=>document.getElementById('overBox').classList.contains('show')"): break
        t = await txt(pg, '#overBox'); await pg.screenshot(path=SHOT + '/13_demo_end.png')
        ok('지하 10층 마왕 처치 → 데모는 여기까지 + [의견 보내기]', '데모는 여기까지' in t and '의견 보내기' in t, t[:200])
        ok('[의견 보내기] → 링크가 없으면 의견·후원 창', await pg.evaluate("()=>{document.getElementById('dEndFb').click();const o=document.getElementById('demoBox').classList.contains('show');document.getElementById('demoClose').click();return o}"))
        ok('지하 11층은 열리지 않음', await pg.evaluate("()=>__G.SAVE.diff.max===9&&__G.OPEN_TIER===9"), await pg.evaluate("()=>__G.SAVE.diff"))
        ok('콘솔 오류 0 (판 진행 · 마왕전 · 결과 화면)', not pg.errs, pg.errs[:5]); await ctx.close()

        # ④ 모바일 화면: 오른쪽 위 버튼이 겹치지 않는지
        ctx, pg = await page(b, None, 412, 915, True)
        r = await pg.evaluate("()=>{const bs=[...document.querySelectorAll('#topBtns button')].filter(e=>e.offsetParent!==null).map(e=>e.getBoundingClientRect());let ov=0;for(let i=0;i<bs.length;i++)for(let j=i+1;j<bs.length;j++){const a=bs[i],c=bs[j];if(a.left<c.right-1&&c.left<a.right-1&&a.top<c.bottom-1&&c.top<a.bottom-1)ov++}return {n:bs.length,ov,w:Math.max(...bs.map(q=>q.right))}}")
        await pg.screenshot(path=SHOT + '/14_mobile.png')
        ok('모바일: 오른쪽 위 버튼 겹침 없음 · 화면 안', r['ov'] == 0 and r['w'] <= 412, r)
        ok('콘솔 오류 0 (모바일)', not pg.errs, pg.errs[:5]); await ctx.close()
        await b.close()
    srv.shutdown()
    bad = [r for r in rows if not r[1]]
    print('\n결과', len(rows) - len(bad), '/', len(rows), '통과')
    json.dump(rows, open(os.path.join(SHOT, 'result.json'), 'w'), ensure_ascii=False)
    sys.exit(1 if bad else 0)
asyncio.run(main())
