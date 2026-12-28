"""v11.22 공용 카드 합치기: 없앤 카드가 안 나오는지 · 바뀐 조합 네 개가 뜨는지 · 옛 혈랑왕 기록의 카드 이전 · 카드 글 스크린샷"""
import asyncio, json, os
from playwright.async_api import async_playwright
from h301 import newpage
START = "([c,r,f,fin])=>{const G=__G;Object.assign(G.SAVE.chars,{[c]:true});G.SAVE.diff.max=0;G.startGame(c);const P=G.P;if(r)P.route=r;P.fin=fin||'';P.form=f;G.coreSet();}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await newpage(b); bad = []
        for a, sid, need in [(['wolf','',0,''],'inferno',['aura','ignite']), (['wolf','',0,''],'iron',['guard','heart']), (['octo','',2,''],'oDrain',['deepRoot','heart']), (['lizard','guard',2,'guard'],'tower',['rooted','heart'])]:
            await pg.evaluate(START, a)
            r = await pg.evaluate("""([sid,need])=>{const G=__G,P=G.P;const ids=G.cardDefs().map(u=>u.id);const s=G.SYNERGIES.find(x=>x.id===sid);
              for(const n of need)P.up[n]=3;const ok=G.fits(s)&&s.need.every(n=>(P.up[n]||0)>=3)&&need.every(n=>s.need.includes(n));
              return {ok,can:need.every(n=>ids.includes(n)),gone:!ids.includes('armor')&&!ids.includes('exp')&&!G.SYNERGIES.some(x=>x.id==='harvest'),n:ids.length}}""", [sid, need])
            print(sid, r); bad += [sid] if not (r['ok'] and r['can'] and r['gone']) else []
        r = await pg.evaluate("""()=>{const G=__G;Object.assign(G.SAVE.chars,{wolf:true});G.startGame('wolf');const P=G.P;P.up={armor:3,heart:3,exp:2,harvest:1,claw:1};G.SAVE.fw.snap=G.snapP();G.SAVE.fw.open=true;G.startFw();return G.P.up}""")
        print('snap', r); bad += ['snap'] if r != {'heart':5,'magnet':2,'claw':1} else []
        os.makedirs('build/cards', exist_ok=True)
        for c in ('wolf', 'octo'):
            await pg.evaluate(START, [c, '', 0, ''])
            await pg.evaluate("""()=>{const G=__G,P=G.P;for(const u of G.cardDefs())if(!['heart','magnet','guard'].includes(u.id))P.banned[u.id]=1;G.addExp(P.need);G.tick(1/30);}""")
            await pg.wait_for_timeout(500); await pg.screenshot(path=f'build/cards/lv_{c}.png')
        print('BAD', bad, 'errs', pg.errs); await b.close()
asyncio.run(main())
