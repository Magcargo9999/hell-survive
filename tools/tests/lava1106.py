# v11.06 팔열지옥 불 pixelfx (불구렁이 · 영벌의 화염죄수): 도트 확인 빌드로 보스방에 들어가 장면을 직접 만들고, 게임 루프를 멈춘 채 그려서 스크린샷
import asyncio, sys, os
from playwright.async_api import async_playwright
URL = 'file:///home/claude/hell-survive/build/hell_survive_dotcheck.html'   # 먼저 python3 src/build.py --dotcheck
OUT = '/home/claude/hell-survive/build/pfxs/'; os.makedirs(OUT, exist_ok=True)
CASES = [
 ('snk', 'trench', """boss.x=P.x+380;boss.y=P.y-260;SNW.cracks=[];let x=P.x-520,y=P.y+150,a=-0.25;for(let i=0;i<22;i++){const nx=x+Math.cos(a)*SN.crSeg,ny=y+Math.sin(a)*SN.crSeg;snCrack(x,y,nx,ny,boss);const c=SNW.cracks[SNW.cracks.length-1];if(i<15){c.hard=true;c.t=1;c.life=i<4?1.2:6;}else c.t=(i-15)*0.11;x=nx;y=ny;a+=Math.sin(i*0.7)*0.35;}"""),
 ('snk', 'mound', """boss.under=true;boss.st='tunnel';boss.x=P.x+200;boss.y=P.y+20;"""),
 ('snk', 'ring', """boss.x=P.x+600;boss.y=P.y-300;SNW.ring={x:P.x,y:P.y,r:330,t:2,ph:'up'};"""),
 ('snk', 'suck', """boss.x=P.x+420;boss.y=P.y-40;boss.st='suck';boss.an='gape';boss.anT=1;boss.face=-1;SNW.suck={ph:'suck',t:0.5,ang:Math.PI};const m=snMouth(boss);for(let i=0;i<40;i++){const a=Math.PI+(Math.random()-0.5)*2*SN.suHalf,r=200+Math.random()*600;pfx('snwind',m.x+Math.cos(a)*r,m.y+Math.sin(a)*r,2.5,{ang:a});pfxs[pfxs.length-1].t=Math.random()*0.45;}"""),
 ('snk', 'balls', """boss.x=P.x+300;boss.y=P.y-200;for(let i=0;i<12;i++){const a=i/12*6.283;SNW.balls.push({x:boss.x+Math.cos(a)*(120+i*14),y:boss.y-20+Math.sin(a)*(90+i*10),vx:Math.cos(a)*260,vy:Math.sin(a)*200,life:3});}for(let i=0;i<5;i++)SNW.bolts.push({x:P.x-300+i*50,y:P.y-100+i*20,vx:300,vy:60,life:3});"""),
 ('cvt', 'atone', """boss.x=P.x+260;boss.y=P.y-40;boss.st='atone';boss.an='kneel';boss.anT=1;boss.stT=3;CVW.reflFx=0.25;"""),
 ('cvt', 'furn', """boss.x=P.x+260;boss.y=P.y-40;boss.an='furn';boss.st='furnace';for(let i=0;i<10;i++)CVW.embers.push({x:P.x-300+i*40,y:P.y+120,vx:200,vy:(i-5)*20,life:1.2});"""),
 ('cvt', 'chain', """boss.x=P.x+380;boss.y=P.y-60;CVW.tether={t:3,warnT:0};CVW.chain={ph:'fly',t:0.2,x:boss.x,y:boss.y-150,ang:Math.PI*0.8,s:300,n:0,w:1,a:1};"""),
 ('stl', 'pool', """boss.x=P.x+420;boss.y=P.y-200;STLW.pools.push({x:P.x-260,y:P.y+60,r:200*STL.plK*1.6,t:1,T:9});for(let i=0;i<8;i++)STLW.trail.push({x:P.x-200+i*STL.trGap*0.8,y:P.y-120+i*18,t:0.5});"""),
 ('stl', 'breath', """boss.x=P.x+380;boss.y=P.y-60;boss.st='breath';const A=G.stlAI;A.br={ang:Math.PI,t:0.8,tick:9};"""),
 ('byu', 'blades', """boss.x=P.x+420;boss.y=P.y-250;const pts=[];for(let i=0;i<9;i++)pts.push({x:P.x-300+i*70,y:P.y+90,d:i*0.04});BYUW.blades.push({pts,cx:P.x,cy:P.y+90,px:0,py:1,len:600,t:BYU.wlWarn+0.25,warn:BYU.wlWarn,life:9,hitT:9,hit:true});BYUW.rings.push({x:P.x+60,y:P.y-30,r:180,t:0.4,dur:BYU.stWarn,from:BYU.stFrom,done:false});BYUW.lasers.push({x:P.x+380,y:P.y-300,ang:2.6,t:0.05});"""),
 ('kng', 'water', """boss.x=P.x+380;boss.y=P.y-160;const KG=G.KG;KGW.geysers.push(new G.AirGeyser(P.x-260,P.y+40));KGW.geysers.push(new G.AirGeyser(P.x,P.y+10));for(const g of KGW.geysers)g.t=1;KGW.mirrors.forEach((m,i)=>{m.down=0;});for(let i=0;i<4;i++)KGW.bolts.push(new G.MirrorBolt(P.x-400+i*60,P.y-150,300,40,1));KGW.tether={x:P.x+250,y:P.y-50,t:0,life:9};KGW.ring={x:P.x+300,y:P.y+60,t:0,n:3,k:1,fx:[{t:0.2,ro:500,ri:400}]};"""),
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
            await pg.evaluate("(()=>{const G=__G,boss=G.boss,P=G.P,SN=G.SN,SNW=G.SNW,CV=G.CV,CVW=G.CVW,STL=G.STL,STLW=G.STLW,BYU=G.BYU,BYUW=G.BYUW,KGW=G.KGW,snMouth=G.snMouth,snCrack=G.snCrack,pfx=G.pfx,pfxs=G.pfxs; boss.invul=false; " + js + "})()")
            for k in range(3):
                await pg.evaluate("__G.wallT+=0.13; for(const q of __G.pfxs) q.t+=0.13; __G.render();")
                await pg.screenshot(path=f'{OUT}{bk}_{nm}_{k}.png')
            await pg.evaluate("void(window.requestAnimationFrame=window.__raf, window.__p&&(window.__raf(window.__p),window.__p=null), __G.dotMenu())")
            await pg.wait_for_timeout(400)
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())
