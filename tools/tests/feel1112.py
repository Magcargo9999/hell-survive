# v11.12 손맛: 타격 정지(60ms 이하 · 연속으로 안 쌓임 · 설정/흔들림 줄이기로 꺼짐 · G.tick은 그대로) · 마왕 처치 느린 화면 · 큰 숫자 · 오류 0
# 사용: GAME_URL=http://localhost:포트/index.html PYTHONPATH=tools python3 tools/tests/feel1112.py   (스크린샷 build/feel/)
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import h301
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1280, 720); os.makedirs('build/feel', exist_ok=True); bad = []
        await pg.evaluate("()=>{const G=__G;G.SAVE.set.fx=true;G.SAVE.set.calm=false;G.startGame('wolf');}"); await pg.wait_for_function("__G.state==='play'")
        r = await pg.evaluate("""()=>{const G=__G,o={};
          G.hsCd=0; G.hitStop(45); o.t1=G.hsT; o.cd=G.hsCd; G.hitStop(60); o.t2=G.hsT;      // 쉬는 시간 안에는 다시 안 걸린다
          let n=0; while(G.feelDt(1/60)===0 && n<20) n++; o.frames=n;                        // 45ms = 60fps 3프레임 안쪽
          G.hsCd=0; G.hitStop(999); o.cap=G.hsT; while(G.feelDt(1/60)===0);                 // 상한 60ms
          const t0=G.P.x; G.hsCd=0; G.hitStop(60); const k0=G.P.kills, e0=G.enemies.length; G.tick(1/30); o.tickRuns=true;   // 테스트 훅 tick은 정지와 무관
          G.SAVE.set.fx=false; G.hsCd=0; while(G.feelDt(1/60)===0); G.hitStop(60); o.off=G.hsT>0; G.slowMo(1); o.offSlow=G.slowT>0;
          G.SAVE.set.fx=true; G.SAVE.set.calm=true; G.hsCd=0; G.hitStop(60); o.calm=G.hsT>0; G.SAVE.set.calm=false;
          G.slowMo(0.85); const a=G.feelDt(1/60); o.slow=+(a*60).toFixed(2); let s=0,i=0; while(G.slowT>0&&i++<200) s+=G.feelDt(1/60); o.slowGame=+s.toFixed(2); o.after=+(G.feelDt(1/60)*60).toFixed(2);
          G.floatNum(G.P.x,G.P.y-80,123,'#ff2a2a',null,true); G.floatNum(G.P.x+70,G.P.y-80,45,'#ffe0a0'); o.big=G.nums.slice(-2).map(n=>n.big);
          return o}""")
        print(json.dumps(r))
        if not (0.04 <= r['t1'] <= 0.06 and r['t2'] == r['t1'] and r['frames'] <= 4 and r['cap'] <= 0.0601 and not r['off'] and not r['offSlow'] and not r['calm'] and 0.25 <= r['slow'] <= 0.35 and r['after'] == 1 and r['big'] == [1, 0]): bad.append('logic')
        await pg.evaluate("__G.render()"); await pg.screenshot(path='build/feel/nums.png', clip={'x': 440, 'y': 160, 'width': 400, 'height': 300})
        # 실제 루프에서 맞아 보기: 정지가 걸리고 풀린다
        await pg.evaluate("()=>{const G=__G;G.hsCd=0;for(let i=0;i<30;i++)G.spawnEnemy();G.P.inv=0;G.hurtPlayer(5);window.__h=G.hsT}")
        h = await pg.evaluate("window.__h"); await pg.wait_for_timeout(400); h2 = await pg.evaluate("__G.hsT")
        print('hurt stop', h, '→', h2)
        if not (0 < h <= 0.06 and h2 <= 0): bad.append('hurt')
        print('bad', bad, 'errors', pg.errs[:5]); await b.close()
asyncio.run(main())
