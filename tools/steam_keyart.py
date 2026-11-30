"""스팀 대표 이미지용 장면 캡처(HUD·피해 숫자 끔). 사본 build/steam/ks.html 에서만 HUD를 끈다 — 게임 코드는 안 건드림. 결과 build/steam/ka_*.png"""
import asyncio, os, sys
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, 'build', 'steam')
SRC = os.path.join(R, 'build', 'hell_survive.html'); KS = os.path.join(S, 'ks.html')
def make_copy():
    s = open(SRC, encoding='utf-8').read()
    for a, b in (("function drawHud() {", "function drawHud() { if (window.__noHud) return;"),
                 ("function floatNum(x, y, txt, color) {", "function floatNum(x, y, txt, color) { if (window.__noHud) return;"),
                 ("function drawArenaExit(wx, wy) {", "function drawArenaExit(wx, wy) { if (window.__noHud) return;")):
        assert s.count(a) == 1, a; s = s.replace(a, b, 1)
    open(KS, 'w', encoding='utf-8').write(s)
HELP = open(os.path.join(R, 'tools', 'h301.py'), encoding='utf-8').read().split('HELP="""')[1].split('"""')[0]
STEP = "(n)=>{const G=__G;for(let i=0;i<n;i++){if(G.state!=='play'){if(!__s()){try{G.pick(0)}catch(e){}}continue}G.P.hp=G.P.max;G.P.inv=9;G.tick(1/30)}return G.state}"
async def page(b):
    pg = await b.new_page(viewport={'width': 1920, 'height': 1080}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.errs = errs
    await pg.goto('file://' + KS); await pg.wait_for_function('window.__G&&__G.ready', timeout=90000); await pg.wait_for_timeout(300); await pg.evaluate(HELP)
    await pg.evaluate("()=>{window.__noHud=true;__G.SAVE.set.nums=false}"); return pg
async def main():
    if not os.path.exists(KS): make_copy()
    names = sys.argv[1:] or ['field', 'arena']
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n in names:
            pg = await page(b)
            if n == 'field':
                await pg.evaluate("()=>{const G=__G;G.startGame('wolf');window.__rt=1;__lv(22);G.setT(560);for(let i=0;i<80;i++)G.spawnEnemy();}")
                await pg.evaluate(STEP, 330)
            if n.startswith('arena'):
                D = int(n[5:] or 330)
                await pg.evaluate("()=>{const G=__G;G.SAVE.diff.max=5;G.SAVE.shards=999;G.SAVE.diff.sel=4;G.startGame('wolf');window.__rt=1;G.P.bossK='angel';__lv(25);G.enemies.length=0;G.raiseCastle();G.enterArena();}")
                for _ in range(40):
                    r = await pg.evaluate("()=>{const G=__G;for(let i=0;i<30;i++){if(G.state!=='play'){if(!__s()){try{G.pick(0)}catch(e){}}continue}G.P.hp=G.P.max;G.P.inv=9;G.tick(1/30)}return [!!G.arena,!!G.boss]}")
                    await pg.wait_for_timeout(500)
                    if r[0] and r[1]: break
                await pg.wait_for_timeout(8000)
                await pg.evaluate(STEP, 150)
                await pg.evaluate("(d)=>{const G=__G,b=G.boss,P=G.P;P.x=b.x;P.y=b.y+d;}", D)
                await pg.evaluate(STEP, 12)
                await pg.evaluate("(d)=>{const G=__G,b=G.boss,P=G.P;P.x=b.x;P.y=b.y+d;G.tick(1/60)}", D)
                print(await pg.evaluate("()=>{const G=__G,b=G.boss,P=G.P;return [b&&Math.round(b.x),b&&Math.round(b.y),Math.round(P.x),Math.round(P.y)]}"))
            await pg.wait_for_timeout(300); await pg.screenshot(path=os.path.join(S, f'ka_{n}.png')); print(n, 'errs', pg.errs[:2]); await pg.close()
        await b.close()
asyncio.run(main())
