# v11.08 스켈레톤·쌍두천사·마안·타락천사 pixelfx: 도트 확인 빌드로 보스방에 들어가 장면을 직접 만들고, 게임 루프를 멈춘 채 그려서 스크린샷
import asyncio, sys, os
from playwright.async_api import async_playwright
URL = 'file:///home/claude/hell-survive/build/hell_survive_dotcheck.html'   # 먼저 python3 src/build.py --dotcheck
OUT = '/home/claude/hell-survive/build/pfxu/'; os.makedirs(OUT, exist_ok=True)
CASES = [
 ('skel', 'skel', """boss.x=P.x+380;boss.y=P.y-200;for(let i=0;i<2;i++)G.skp.push({x:P.x-300+i*60,y:P.y-60+i*80,ang:0.3*i,sp:0,t:0.3,life:1.5,hit:false});G.skSp.push({k:'pillar',x:P.x-150,y:P.y+120,t:0.25,life:0.7,sc:1,s:0.5},{k:'spike',x:P.x+120,y:P.y+130,t:0.15,life:0.6,sc:1,s:0.5});G.lasers.push({x0:P.x-500,y0:P.y-250,x1:P.x+100,y1:P.y-180,t:0.05,life:0.3});"""),
 ('twa', 'twa', """const T=G.TWW;P.x=T.bx;P.y=T.by+380;G.cam.x=P.x;G.cam.y=P.y-150;T.blades={t:2.2,W:1.9,Sw:0.6,del:0.15,rest:0.5,hit:false,prev:[0,0,0,0],armsOn:false};T.fx.push({k:'palm',x:P.x-150,y:P.y+60,t:0.15,life:0.5},{k:'ting',x:P.x+80,y:P.y-60,t:0.1,life:0.3},{k:'absorb',x:P.x,y:P.y,c:'g',t:0.15,life:0.4});"""),
 ('angel', 'angel', """boss.x=P.x+380;boss.y=P.y-160;G.anFx.push({k:'judge',x:P.x+300,y:P.y-200,t:0.1,life:0.5});"""),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL)
        await pg.wait_for_function('!!(window.__G && __G.dotGo)', timeout=120000); await pg.wait_for_timeout(1500)
        for bk, nm, js in CASES:
            if sys.argv[1:] and nm not in sys.argv[1:]: continue
            print(nm, flush=True); await pg.evaluate(f"__G.dotGo('{bk}')")
            for _ in range(80):
                if await pg.evaluate("__G.state==='play' && !!__G.boss && !!__G.IMG.pfxs"): break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(3000)
            print(await pg.evaluate("[__G.state, !!__G.boss, !!__G.IMG.pfxs, __G.boss&&__G.boss.bk]"), flush=True)
            await pg.evaluate("void(window.__raf=window.requestAnimationFrame, window.requestAnimationFrame=f=>{window.__p=f;return 0})")
            await pg.wait_for_timeout(100)
            await pg.evaluate("(()=>{const G=__G,boss=G.boss,P=G.P,SN=G.SN,SNW=G.SNW,CV=G.CV,CVW=G.CVW,STL=G.STL,STLW=G.STLW,BYU=G.BYU,BYUW=G.BYUW,KGW=G.KGW,snMouth=G.snMouth,snCrack=G.snCrack,pfx=G.pfx,pfxs=G.pfxs; boss.invul=false; window.__grn=" + ("true" if nm=="grn" else "false") + "; " + js + "})()")
            for k in range(3):
                await pg.evaluate("__G.wallT+=0.13; for(const q of __G.pfxs) q.t+=0.13; __G.render(); if(window.__grn){const G=__G,c=document.querySelector('canvas'),W=innerWidth,H=innerHeight,wx=x=>x-G.cam.x+W/2,wy=y=>y-G.cam.y+H/2;G.grnFloor(wx,wy);G.grnTop(wx,wy);}")
                await pg.screenshot(path=f'{OUT}{bk}_{nm}_{k}.png')
            await pg.evaluate("void(window.requestAnimationFrame=window.__raf, window.__p&&(window.__raf(window.__p),window.__p=null), __G.dotMenu())")
            await pg.wait_for_timeout(400)
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())
