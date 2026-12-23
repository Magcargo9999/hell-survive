"""v11.18 마왕에게 들어가는 지속 피해 비율 확인 (단일 파일 빌드 build/hell_survive.html)"""
import asyncio, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, R + '/tools')
import h301
from playwright.async_api import async_playwright
JS = """([ch,rt,src])=>{const G=__G;G.SAVE.chars[ch]=true;G.startGame(ch);const P=G.P;P.route=rt;P.crit=0;const e={kind:'boss',bk:'monkey',hp:1e6,max:1e6,x:P.x+50,y:P.y,r:50,kx:0,ky:0,tele:[]};
  const f=()=>G.hurtE(e,100,0,0,0,true);const h=e.hp;src?G.withSrc(src,f):f();return Math.round(h-e.hp)}"""
CASES = [('snail','venom','trail',45),('snail','lava','basic',45),('snail','venom','sk:blast',45),('snail','venom','ignite',12),('snail','venom','aura',30),('fish','','fishAura',45),('chimera','flame','burn',45),('gun','','g:F',12),('wolf','','aura',30),('wolf','','trail',12)]
async def main():
    bad = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await h301.newpage(b, 1000, 640)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        for c in CASES:
            v = await pg.evaluate(JS, list(c[:3])); print(c, v); bad += [] if v == c[3] else [c]
        for ch in ('fish', 'snail'):
            t = await pg.evaluate("""ch=>{const G=__G;G.startGame(ch);if(ch==='snail')G.P.route='venom';window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyP',key:'p'}));return [...document.querySelectorAll('.pnote')].map(x=>x.innerText).join(' | ')}""", ch)
            print(t); bad += [] if '45%' in t else [ch + ' note']
        await pg.screenshot(path=R + '/build/dot1118.png'); print('errs', errs); bad += errs
    print('FAIL' if bad else 'OK', bad)
asyncio.run(main())
