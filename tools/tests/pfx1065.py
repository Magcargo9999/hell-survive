# v10.65 pixelfx 스킬 이펙트 화면 확인: 진화 → 적 소환 → 스킬 → 몇 프레임 뒤 스크린샷
import asyncio,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
from h301 import newpage
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import re
_src=open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'smoke.py')).read()
SJS=re.search(r'JS="""(.*?)"""',_src,re.S).group(1)
CASES=[('wolf','abyss','','howl',[6,14]),('wolf','crimson','holy','bloodrain',[24,34]),('wolf','crimson','blood','drain',[6,14]),('wolf','twin','','cerb',[8,16]),
('snail','venom','','blast',[4,10]),('snail','lava','','lava',[10,20]),('snail','bomb','','bomb',[14,24]),
('chimera','','','dive',[40,46]),('chimera','dream','','rush',[12,22]),('lizard','','rage','rage',[6,12]),('lizard','','water','tide',[6,12]),
('lizard','','rage','shell',[10,30]),('ghost','','','gsummon',[6,12]),('ghost','','','lhead',[6,12]),('ghost','','','gcharge',[3,8]),('snail','venom','','venomhit',[20,26]),('snail','lava','','lavahit',[20,26])]
FORCE={'shell':'shell','gsummon':'gsummon','lhead':'lhead','gcharge':'gcharge'}
SPAWN="""()=>{const G=__G,P=G.P; G.enemies.length=0; for(let i=0;i<14;i++) G.spawnEnemy(i/14*6.283, 150+ (i%3)*60); for(const e of G.enemies){e.spd=0;e.hp=e.max=1e7;} P.inv=99; P.skT=0;}"""
async def main():
    only=sys.argv[1:]
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        for ch,rt,fin,name,fr in CASES:
            if only and name not in only: continue
            pg=await newpage(b,1100,680)
            await pg.evaluate("()=>{__G.SAVE.chars.ghost=true}")
            r=await pg.evaluate(SJS,[ch,rt,fin])
            if name in FORCE: await pg.evaluate("(k)=>{__G.P.skill=k}",FORCE[name])
            await pg.wait_for_function("()=>!!__G.IMG.pfx",timeout=60000)
            await pg.evaluate(SPAWN); await pg.wait_for_timeout(400)
            if name.endswith('hit'): await pg.evaluate("()=>{window.__noCast=1}")
            for k,f in enumerate(fr):
                await pg.evaluate("([n,first])=>{const G=__G; if(first&&window.__noCast!==1){G.P.skT=0; G.cast();} for(let i=0;i<n;i++){G.P.hp=G.P.max;G.tick(1/30);} }",[f if k==0 else f-fr[k-1],k==0])
                await pg.screenshot(path=f'build/pfx/{name}_{k}.png')
            print(name, r['skill'], r['route'], r['fin'], pg.errs[:2])
            await pg.close()
        await b.close()
asyncio.run(main())
