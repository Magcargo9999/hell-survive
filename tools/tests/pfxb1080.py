# v10.80 마왕 pixelfx: 도트 확인 빌드로 보스방에 들어가 실제 함수를 불러 스크린샷
import asyncio, sys
from playwright.async_api import async_playwright
URL = 'file:///home/claude/hell-survive/build/hell_survive_dotcheck.html'   # 먼저 python3 src/build.py --dotcheck
OUT = '/home/claude/hell-survive/build/pfxb/'
import os; os.makedirs(OUT, exist_ok=True)
CASES = [
 ('skel', 'slam', "skImpact(boss)", 0.25),
 ('skel', 'spikes', "skStart(boss,'spikes')", 1.3),
 ('skel', 'souls', "skStart(boss,'souls')", 1.45),
 ('monkey', 'land', "bossLand(boss)", 0.25),
 ('monkey', 'rain', "boss.st='chase';boss.invul=false;boss.shield=false;boss.ex=['rain'];boss.exT=0;tierEx(boss,0.01)", 1.25),
 ('eye', 'tent', "eyeTent({x:P.x+60,y:P.y,r:120,r2:300})", 0.35),
 ('tox', 'gas', "toxGas(boss)", 0.55),
 ('tox', 'core', "boss.x=P.x+150;boss.y=P.y-60;toxCore(boss)", 0.15),
 ('adm', 'land', "admLand({x1:P.x+180,y1:P.y-40,r:110,dm:0}); admCannonBreak({x:P.x-200,y:P.y+40})", 0.3),
 ('kng', 'pillar', "for(let i=0;i<5;i++)pfx('kg_pillar',P.x-260+i*130,P.y-60,KG.piR/40,{sp:1.6})", 0.35),
 ('snk', 'burst', "pfx('sn_burst',P.x+150,P.y,300/75,{sp:1.2});pfx('sn_pillar',P.x-200,P.y,1.7,{sp:1.6})", 0.35),
 ('byu', 'smite', "pfx('by_smite',P.x+150,P.y,180/52,{sp:1.3});for(let i=0;i<6;i++)pfx('by_blade',P.x-300+i*45,P.y+80,1.0,{sp:1.8});pfx('by_claw',P.x-100,P.y-80,2.6,{ang:0.6,sp:0.9})", 0.3),
 ('stl', 'slam', "pfx('st_slam',P.x+180,P.y,250/75);pfx('st_spike',P.x-200,P.y,150/70,{sp:1.7});pfx('st_claw',P.x-60,P.y-100,2.8,{ang:-0.4,sp:0.9})", 0.3),
 ('vft', 'bleed', "for(let i=0;i<3;i++)pfx('vf_bleed',P.x-120+i*120,P.y+30,1.6,{sp:1.6})", 0.25),
 ('qn', 'shatter', "pfx('gr_shatter',P.x+100,P.y,85/45,{sp:1.2})", 0.25),
 ('lil', 'frw', "{const L=760,a=0.3;for(let i=0;i<=8;i++)pfx('frw_spike',P.x-360+Math.cos(a)*L*i/8,P.y-100+Math.sin(a)*L*i/8,0.85,{sp:1.8,dl:i*0.012,fl:i%2?-1:1})}", 0.3),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL)
        await pg.wait_for_function('!!(window.__G && __G.dotGo)', timeout=120000); await pg.wait_for_timeout(1500)
        for bk, nm, js, wt in CASES:
            if sys.argv[1:] and nm not in sys.argv[1:]: continue
            await pg.evaluate(f"__G.dotGo('{bk}')")
            for _ in range(60):
                ok = await pg.evaluate("__G.state==='play' && !!__G.boss && !!__G.IMG.pfxb")
                if ok: break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(2600)
            await pg.evaluate("{const boss=__G.boss; boss.stT=99; boss.exT=99;}")
            await pg.evaluate("(()=>{const G=__G,boss=G.boss,P=G.P,KG=G.KG,pfx=G.pfx;const {skImpact,skStart,bossLand,tierEx,eyeTent,toxGas,toxCore,admLand,admCannonBreak}=G;"+js+"})()")
            await pg.wait_for_timeout(int(wt * 1000))
            await pg.screenshot(path=f'{OUT}{bk}_{nm}.png')
            await pg.evaluate("__G.dotMenu()")
            await pg.wait_for_timeout(300)
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())
