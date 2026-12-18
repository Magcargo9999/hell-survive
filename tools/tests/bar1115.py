# v11.15 체력바 잔상(lagBar: 내 체력 · 마왕 · 미니 보스 — HUD 표시만) + 창 등장 연출(dwinIn 0.14초 · 화면 효과 끔/흔들림 줄이기면 없음) 확인
# 사용: GAME_URL=http://localhost:포트/index.html PYTHONPATH=tools python3 tools/tests/bar1115.py   (스크린샷 build/ui15/)
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import h301
from playwright.async_api import async_playwright
async def main():
    os.makedirs('build/ui15', exist_ok=True); bad = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1280, 720)
        an = "()=>{document.getElementById('setBtn').click();const d=document.querySelector('#setBox .dwin')||document.querySelector('.overlay.show .dwin');return getComputedStyle(d).animationName}"
        a1 = await pg.evaluate(an); cls0 = await pg.evaluate("document.documentElement.classList.contains('nofx')")
        await pg.evaluate("document.getElementById('setFx').click()"); cls1 = await pg.evaluate("document.documentElement.classList.contains('nofx')")
        a2 = await pg.evaluate("getComputedStyle(document.querySelector('.overlay.show .dwin')).animationName")
        await pg.evaluate("document.getElementById('setFx').click()"); cls2 = await pg.evaluate("document.documentElement.classList.contains('nofx')")
        await pg.evaluate("document.getElementById('setClose').click()")
        print('win', a1, cls0, cls1, a2, cls2)
        if not (a1 == 'dwinIn' and cls0 is False and cls1 is True and a2 == 'none' and cls2 is False): bad.append('win')
        await pg.evaluate("()=>{const G=__G;G.SAVE.diff.max=5;G.SAVE.shards=999;G.SAVE.diff.sel=3;G.startGame('ghost');G.P.bossK='skel';__lv(25);G.enemies.length=0;G.raiseCastle();G.enterArena();}")
        await pg.wait_for_function("__G.boss && __G.state==='play'", timeout=60000)
        await pg.evaluate("()=>{const G=__G;G.P.inv=99;G.P.hp=G.P.max;}"); await pg.wait_for_timeout(700)
        hp0 = await pg.evaluate("()=>{const G=__G;const o={p0:G.lagS.p&&G.lagS.p.v,b0:G.lagS.b&&G.lagS.b.v,hp:G.P.hp,max:G.P.max,bhp:G.boss.hp,bmax:G.boss.max};G.P.hp=G.P.max*0.6;G.boss.hp=G.boss.hp-G.boss.max*0.2;o.bfr=G.boss.hp/G.boss.max;return o}")
        await pg.wait_for_timeout(120); mid = await pg.evaluate("()=>({p:__G.lagS.p.v,b:__G.lagS.b.v,pf:__G.P.hp/__G.P.max,bf:__G.boss.hp/__G.boss.max,max:__G.P.max,bmax:__G.boss.max})"); await pg.screenshot(path='build/ui15/lag_mid.png')
        await pg.wait_for_timeout(1500); end = await pg.evaluate("()=>({p:__G.lagS.p.v,b:__G.lagS.b.v,pf:__G.P.hp/__G.P.max,bf:__G.boss.hp/__G.boss.max,hp:__G.P.hp,max:__G.P.max,bhp:__G.boss.hp})"); await pg.screenshot(path='build/ui15/lag_end.png')
        print(json.dumps(hp0)); print(json.dumps(mid)); print(json.dumps(end))
        if not (mid['p'] > mid['pf'] + 0.2 and mid['b'] > mid['bf'] + 0.05): bad.append('trail')
        if not (abs(end['p'] - end['pf']) < 1e-6 and abs(end['b'] - end['bf']) < 0.02): bad.append('settle')
        if not (abs(end['hp'] - end['max'] * 0.6) < 1e-6 and end['max'] == hp0['max']): bad.append('stat')   # 수치는 그대로
        off = await pg.evaluate("()=>{const G=__G;G.SAVE.set.fx=false;G.P.hp=G.P.max*0.3;return new Promise(r=>setTimeout(()=>{r({p:G.lagS.p.v,pf:G.P.hp/G.P.max});G.SAVE.set.fx=true},100))}")
        print('off', off)
        if abs(off['p'] - off['pf']) > 1e-6: bad.append('off')
        print('bad', bad, 'errors', pg.errs[:5]); await b.close()
asyncio.run(main())
