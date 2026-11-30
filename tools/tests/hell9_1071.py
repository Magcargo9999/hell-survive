"""v10.71 9지옥 판데모니움(지하 41~45층) 마왕 배치 — 층 개방 · pickBossK 확률 · 각 층 보스방 입장(맵 선택·그림 대기) · 40초 전투 오류 없음
사용: PYTHONPATH=tools python3 tools/tests/hell9_1071.py [층 번호(1부터)...]"""
import asyncio, sys, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from playwright.async_api import async_playwright
import h301
async def ev(pg, js):
    try: return await pg.evaluate(js)
    except Exception as ex: return 'ERR ' + str(ex).split('\n')[0][:300]
async def main():
    only = [int(a) - 1 for a in sys.argv[1:]]
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1280, 720); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        await pg.wait_for_function('__G.IMG&&__G.IMG.boss', timeout=90000)
        print('tiers', await ev(pg, "()=>{const G=__G,o={};o.open=G.OPEN_TIER;o.top=G.TOP_TIER;o.set=[39,40,44].map(t=>G.floorSet(t));o.cnt={};for(const t of [36,37,38,39,40,41,42,43,44]){const c={};for(let i=0;i<400;i++){const k=G.pickBossK(t);c[k]=(c[k]||0)+1}o.cnt[t+1]=c}return JSON.stringify(o)}"))
        for t in (only or [36, 37, 38, 39, 40, 41, 42, 43, 44]):
            for bk in ({40: ['angel'], 44: ['twa']}.get(t) or {37: ['amk'], 38: ['amk', 'stl'], 39: ['hnt'], 41: ['angel', 'stl', 'amk'], 42: ['stl', 'hnt', 'byu']}.get(t) or ['ttn']):
                pg2 = await h301.newpage(b, 1280, 720); e2 = []
                pg2.on('pageerror', lambda e: e2.append(str(e))); pg2.on('console', lambda m: e2.append(m.text) if m.type == 'error' else None)
                await pg2.wait_for_function('__G.IMG&&__G.IMG.boss', timeout=90000)
                await ev(pg2, f"()=>{{const G=__G;G.SAVE.diff.max=44;G.SAVE.diff.sel={t};G.SAVE.shards=1e8;G.startGame('archer')}}")
                for i in range(80):
                    if await ev(pg2, "()=>__G.state") == 'play': break
                    await asyncio.sleep(0.5)
                await ev(pg2, f"()=>{{const G=__G,P=G.P;__lv(30);P.inv=99;P.max=1e7;P.hp=P.max;P.bossK='{bk}';G.raiseCastle();G.enterArena()}}")
                ok = False
                for i in range(60):
                    await asyncio.sleep(0.5)
                    if await ev(pg2, "()=>!!__G.boss&&__G.state==='play'"): ok = True; break
                r = await ev(pg2, "()=>{const G=__G,P=G.P,o={};o.fset=P.fset;o.tier=P.tier;o.arena=G.arena&&Object.keys(G.arena).join('/');o.bk=G.boss&&G.boss.bk;o.an3=!!G.anV;o.hp=G.boss&&Math.round(G.boss.max);return JSON.stringify(o)}")
                n = 0
                for i in range(40):
                    await ev(pg2, "()=>{const G=__G,P=G.P;for(let k=0;k<30;k++){P.inv=99;P.hp=P.max;if(G.boss){G.boss.hp=Math.max(G.boss.max*0.6,G.boss.hp)}G.tick(1/30)}}")
                st = await ev(pg2, "()=>__G.state")
                await pg2.screenshot(path=f'build/h9_{t+1}_{bk}.png')
                print(f'{t+1}층 {bk}: entered={ok} state={st} {r} errs={e2[:2]}')
                await pg2.close()
        print('ERR', errs[:3]); await b.close()
asyncio.run(main())
