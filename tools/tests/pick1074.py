# v10.74 카드 선택 렉·입력 회귀 테스트
#  1) 실제 마우스 클릭·숫자키로 스킬 카드를 고르면 창이 닫히고 게임이 이어진다 (예전 테스트는 G.pick만 불렀다)
#  2) 진화 갈림길·최종 진화: 창이 떠 있는 동안 후보 그림을 미리 만들고, 고르는 순간·진화 연출 프레임이 끊기지 않는다
#  3) 고른 뒤 안 고른 후보의 확대 그림은 메모리에서 비운다
#  4) 모든 캐릭터에서 선택 한 번이 동기적으로 LIMIT ms를 넘지 않는다
# 실행: PYTHONPATH=tools python3 tools/tests/pick1074.py
import asyncio, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from playwright.async_api import async_playwright
from h301 import newpage

LIMIT = 30   # ms
fails = []
def check(ok, msg):
    print(('ok   ' if ok else 'FAIL ') + msg)
    if not ok: fails.append(msg)

async def real_input(b):
    pg = await newpage(b, 1280, 800)
    await pg.evaluate("()=>{__G.startGame('wolf')}")
    await pg.wait_for_timeout(1200)
    for k, how in enumerate(['mouse', 'key', 'mouse', 'key']):
        await pg.evaluate("()=>{__G.P.inv=99;__G.P.hp=__G.P.max;if(__G.state==='play')__G.addExp(__G.P.need)}")
        await pg.wait_for_timeout(300)
        lv = await pg.evaluate("()=>__G.state==='levelup'?__G.P.lvl:-1")
        if lv < 0: check(False, f'{how}: 레벨업 창이 안 열림'); continue
        if how == 'mouse':
            bb = await pg.locator('#cards .pick').nth(k % 3).bounding_box()
            await pg.mouse.click(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2)
        else:
            await pg.keyboard.press('Digit%d' % (k % 3 + 1))
        await pg.wait_for_timeout(300)
        r = await pg.evaluate("()=>({st:__G.state,box:document.getElementById('levelBox').classList.contains('show')})")
        check(r['st'] == 'play' and not r['box'], f'{how}로 선택 → 창 닫힘·게임 재개 (Lv.{lv}) {r}')
    check(not pg.errs, f'페이지 오류 없음 {pg.errs[:2]}')
    await pg.close()

EVO = """async ([ch,ri])=>{const G=__G,P=G.P;Object.assign(G.SAVE.chars,{[ch]:true});G.startGame(ch);await new Promise(r=>setTimeout(r,4000));
 const out={evo:[],tick:0,pre:[],left:[]};let g=0;
 while(P.lvl<21&&g++<3000){
  if(G.state==='levelup'){const t=document.getElementById('levelTitle').textContent;const c=G.choices;
    if(t.includes('갈림길')||t.includes('최종 진화')){
      await new Promise(r=>setTimeout(r,800));   // 미리 만드는 시간
      const pt=G.preTint;const ok=c.map((u,i)=>i).filter(i=>!c[i].locked);const i=ok[ri%ok.length];
      out.pre.push(pt?Object.keys(pt.made).length:-1);
      const made=pt?pt.made:{};const t0=performance.now();G.pick(i);out.evo.push([t.replace(/\\s+Lv.*$/,''),c[i].name,Math.round(performance.now()-t0)]);
      for(const k in made)if(k!==c[i].key)for(const im of made[k])if(G.HQ.has(im))out.left.push(k);
    } else G.pick(0); continue}
  if(G.state==='evolve'){const t0=performance.now();G.tick(1/30);out.tick=Math.max(out.tick,performance.now()-t0);continue}
  P.hp=P.max;P.inv=9;G.addExp(P.need);G.tick(1/30)}
 out.tick=Math.round(out.tick);return out}"""

ALL = """async ([ch,seed])=>{const G=__G,P=G.P;Object.assign(G.SAVE.chars,{[ch]:true});G.startGame(ch);await new Promise(r=>setTimeout(r,600));
 let r=seed;const rnd=()=>{r=(r*9301+49297)%233280;return r/233280};let worst=[0,''];let g=0;
 while(P.lvl<26&&g++<3000){
  if(G.state==='levelup'){const c=G.choices;const ok=c.map((u,i)=>i).filter(i=>!c[i].locked);const i=ok[(rnd()*ok.length)|0];const nm=c[i].name;
    const t0=performance.now();G.pick(i);const d=performance.now()-t0;if(d>worst[0])worst=[Math.round(d),nm];continue}
  if(G.state==='evolve'){G.tick(1/30);continue}
  P.hp=P.max;P.inv=9;G.addExp(P.need);G.tick(1/30)}
 return worst}"""

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        await real_input(b)
        for ch, ri in [('wolf', 0), ('wolf', 1), ('lizard', 0), ('archer', 0), ('ghost', 1)]:
            pg = await newpage(b, 1280, 800)
            r = await pg.evaluate(EVO, [ch, ri])
            check(all(n > 0 for n in r['pre']), f'{ch}: 진화 후보 그림 미리 만듦 {r["pre"]}')
            check(all(e[2] <= LIMIT for e in r['evo']), f'{ch}: 진화 선택 {r["evo"]}')
            check(r['tick'] <= LIMIT, f'{ch}: 진화 연출 가장 긴 프레임 {r["tick"]}ms')
            check(not r['left'], f'{ch}: 안 고른 후보 그림 비움 {r["left"]}')
            check(not pg.errs, f'{ch}: 페이지 오류 없음 {pg.errs[:2]}')
            await pg.close()
        for ch in ['wolf', 'snail', 'archer', 'chimera', 'lizard', 'twins', 'ghost', 'octo', 'gun', 'fish']:
            pg = await newpage(b, 1000, 620)
            w = await pg.evaluate(ALL, [ch, 3])
            check(w[0] <= LIMIT, f'{ch}: 선택 한 번 최대 {w[0]}ms ({w[1]})')
            await pg.close()
        await b.close()
    print('FAIL', len(fails) if fails else 'none')
    sys.exit(1 if fails else 0)

asyncio.run(main())
