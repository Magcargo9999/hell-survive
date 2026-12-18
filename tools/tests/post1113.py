# v11.13 후처리: 지옥별 색감(비네트 색) · 빛 번짐 — 화면 효과를 끄면 예전 화면과 같음 · 번짐 캔버스 가로 480 이하 · 느린 기기 자동 끔 · 오류 0 · 켬/끔 비교 그림(build/post/)
# 사용: GAME_URL=http://localhost:포트/index.html PYTHONPATH=tools python3 tools/tests/post1113.py [층 번호(0부터)…]
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import h301
from playwright.async_api import async_playwright
TIERS = [int(x) for x in sys.argv[1:]] or [0, 5, 10, 15, 20, 25, 30, 35, 40]
async def main():
    os.makedirs('build/post', exist_ok=True); bad = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--enable-gpu-rasterization', '--ignore-gpu-blocklist'])
        for t in TIERS:
            pg = await h301.newpage(b, 1280, 720)
            await pg.evaluate("t=>{const G=__G,S=G.SAVE;for(const k of Object.keys(G.CHARS))S.chars[k]=true;S.diff.max=44;S.diff.clr=44;S.shards=999999;S.diff.sel=t;G.BLOOM.auto=false;G.startGame('chimera');}", t)
            await pg.wait_for_function("__G.state==='play'", timeout=60000)
            await pg.evaluate("()=>{const G=__G;window.__rt=1;__lv(21);G.setT(420);for(let i=0;i<120;i++)G.spawnEnemy();for(let i=0;i<150;i++){G.P.inv=1;G.P.hp=G.P.max;if(G.state==='levelup'||G.state==='evolve')__s();else G.tick(1/30)}window.requestAnimationFrame=()=>0;performance.now=(n=>()=>n)(performance.now());}")
            await pg.wait_for_timeout(120)
            r = await pg.evaluate("""()=>{const G=__G,o={set:G.P.fset};G.SAVE.set.fx=false;o.keyOff=G.gradeKey();G.render();G.SAVE.set.fx=true;o.keyOn=G.gradeKey();G.blmN=0;G.render();o.bw=G.BLM&&G.BLM.w;o.grade=!!G.GRADE[G.P.fset];return o}""")
            await pg.evaluate("()=>{__G.SAVE.set.fx=false;__G.render()}"); await pg.screenshot(path=f'build/post/t{t:02d}_off.png')
            await pg.evaluate("()=>{__G.SAVE.set.fx=true;__G.blmN=0;__G.render()}"); await pg.screenshot(path=f'build/post/t{t:02d}_on.png')
            ok = r['keyOff'] == 'hell' and r['keyOn'] == r['set'] and r['grade'] and r['bw'] and r['bw'] <= 480 and not pg.errs
            print(t, json.dumps(r), 'OK' if ok else 'BAD', pg.errs[:2], flush=True)
            if not ok: bad.append(t)
            await pg.close()
        print('bad', bad); await b.close()
asyncio.run(main())
