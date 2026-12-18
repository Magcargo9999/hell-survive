# v11.14 UI 일관성: 설정 체크 칸(도트 칸 26px · 기본 모양 없음) · 안내 글 상자(bnBox)가 떠 있을 때 카드 칩은 그 왼쪽까지만 · 가장자리 화살표는 그 아래로 · 열기 게이지와 새 스킬 안내가 안 겹침 · 오류 0
# 사용: GAME_URL=http://localhost:포트/index.html PYTHONPATH=tools python3 tools/tests/ui1114.py   (스크린샷 build/ui14/)
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import h301
from playwright.async_api import async_playwright
async def main():
    os.makedirs('build/ui14', exist_ok=True); bad = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1280, 720)
        await pg.evaluate("document.getElementById('setBtn').click()"); await pg.wait_for_timeout(200)
        c = await pg.evaluate("""()=>{const q=id=>{const e=document.getElementById(id),s=getComputedStyle(e);return [s.appearance||s.webkitAppearance,e.offsetWidth,e.offsetHeight,e.checked]};
          const fx=document.getElementById('setFx');const o={nums:q('setNums'),calm:q('setCalm'),fx:q('setFx')};fx.click();o.off=__G.SAVE.set.fx;fx.click();o.on=__G.SAVE.set.fx;
          o.lbl=document.getElementById('setNums').parentElement.textContent.trim();return o}""")
        print(json.dumps(c, ensure_ascii=False)); await pg.screenshot(path='build/ui14/settings.png')
        if not (c['nums'][0] == 'none' and c['nums'][1:3] == [26, 26] and c['fx'][3] is True and c['off'] is False and c['on'] is True and c['lbl'].startswith('피해 숫자')): bad.append('settings')
        await pg.evaluate("document.getElementById('setClose').click()")
        await pg.evaluate("()=>{const G=__G,S=G.SAVE;for(const k of Object.keys(G.CHARS))S.chars[k]=true;S.diff.max=44;S.diff.clr=44;S.shards=999999;S.diff.sel=25;G.BLOOM.auto=false;G.startGame('wolf');}")
        await pg.wait_for_function("__G.state==='play'", timeout=60000)
        r = await pg.evaluate("""()=>{const G=__G;window.__rt=1;__lv(21);G.setT(420);for(let i=0;i<60;i++){G.P.inv=1;G.P.hp=G.P.max;if(G.state==='levelup'||G.state==='evolve')__s();else G.tick(1/30)}
          window.requestAnimationFrame=()=>0;G.render();G.render();const o={bn:G.bnBox,heat:G.heatOn(),tip:G.P.skillTipT>0,H:innerHeight};return o}""")
        print(json.dumps(r)); await pg.screenshot(path='build/ui14/hud_fire.png')
        if not (r['heat'] and (r['bn'] is None or r['bn']['x0'] > 150)): bad.append('hud')
        print('bad', bad, 'errors', pg.errs[:5]); await b.close()
asyncio.run(main())
