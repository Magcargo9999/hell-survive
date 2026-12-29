# v11.07 온실주·파리지옥·해군 제독·티탄 pixelfx: 도트 확인 빌드로 보스방에 들어가 장면을 직접 만들고, 게임 루프를 멈춘 채 그려서 스크린샷
import asyncio, sys, os
from playwright.async_api import async_playwright
URL = 'file:///home/claude/hell-survive/build/hell_survive_dotcheck.html'   # 먼저 python3 src/build.py --dotcheck
OUT = '/home/claude/hell-survive/build/pfxt/'; os.makedirs(OUT, exist_ok=True)
CASES = [
 ('vft', 'grn', """boss.x=P.x+500;boss.y=P.y-300;const GRW=G.GRW;GRW.frost.push({x:P.x-300,y:P.y+80,r:85,t:1,life:4},{x:P.x-120,y:P.y+160,r:85,t:1,life:4});GRW.ring={x:P.x+180,y:P.y+40,r:230,t:1,life:6,tick:0};GRW.fx.push({k:'pollen',x:P.x-200,y:P.y-120,t:0.4,life:0.9,r:380},{k:'boom',x:P.x+50,y:P.y-160,t:0.15,life:0.45,r:92},{k:'lash',x:P.x+300,y:P.y-200,ang:2.4,half:0.5,len:370,t:0.15,life:0.3});boss.tele.push({seed:true,x:P.x-60,y:P.y-60,t:0.5,dur:1.15,done:false});P.hypT=2;"""),
 ('vft', 'vft', """boss.x=P.x+400;boss.y=P.y-150;const VFW=G.VFW;for(let i=0;i<4;i++)VFW.fx.push({k:'skull',x0:boss.x,y0:boss.y-40,x:P.x-200+i*90,y:P.y+100,t:0.2+i*0.1,life:0.8});for(let i=0;i<3;i++)VFW.fx.push({k:'drain',x0:P.x,y0:P.y-30,x:boss.x,y:boss.y-90,t:0.1+i*0.12,life:0.5});VFW.fx.push({k:'sboom',x:P.x-250,y:P.y-120,t:0.12,life:0.45});"""),
 ('adm', 'adm', """boss.x=P.x+300;boss.y=P.y-60;G.admFx.push({k:'slash',x:boss.x,y:boss.y,ang:Math.PI,t:0.1,life:0.28},{k:'spawn',x:P.x-200,y:P.y+100,t:0.25,life:0.6});"""),
 ('ttn', 'ttn', """boss.x=P.x+380;boss.y=P.y-260;const TTW=G.TTW,TTN=G.TTN;TTW.wave={x:boss.x,y:boss.y,t:0.3,r:520,gaps:[0.5,2.6,4.6],hit:false};TTW.fx.push({k:'lash',x:boss.x,y:boss.y,ang:2.4,half:0.8,r:420,t:0.15,life:0.4},{k:'hgring',x:P.x-150,y:P.y+60,t:0.2,life:0.6});"""),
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
