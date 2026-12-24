# v11.20 글 점검: 창·선택 카드·배너를 찍고 화면에 보이는 글자 수를 센다.  사용법: GAME_URL=http://localhost:8123/index.html PYTHONPATH=tools python3 tools/tests/txt1120.py <폴더>
import asyncio, sys, os
from playwright.async_api import async_playwright
from h301 import newpage
OUT = sys.argv[1] if len(sys.argv) > 1 else 'build/txt/a'; os.makedirs(OUT, exist_ok=True)
CNT = "id=>{const b=document.getElementById(id);if(!b)return -1;return (b.innerText||'').replace(/\\s+/g,'').length}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await newpage(b, 1280, 720); res = []
        async def shot(n, box=None):
            await pg.wait_for_timeout(180); await pg.screenshot(path=f'{OUT}/{n}.jpg', type='jpeg', quality=80)
            if box: res.append((n, await pg.evaluate(CNT, box)))
        await pg.evaluate("()=>{const S=__G.SAVE;S.shards=99999;Object.assign(S.chars,{wolf:true,snail:true,archer:true,chimera:true,lizard:true,twins:true,ghost:true,octo:true,gun:true,fish:true});S.diff.max=44;S.diff.clr=44;}")
        await shot('00_start', 'startBox')
        async def begin(ch, rt=0, fin=0):
            await pg.evaluate("([c,r,f])=>{const G=__G;window.__rt=r;window.__fin=f;G.startGame(c);G.updateDiff&&0}", [ch, rt, fin]); await pg.wait_for_function("__G.state==='play'||__G.state==='levelup'", timeout=30000)
        # 레벨업까지만 올리고 창에서 멈춘다
        async def to(lv, key):
            return await pg.evaluate("""([n,k])=>{const G=__G;let g=0;while(g++<20000){const s=G.state,t=document.getElementById('levelTitle').textContent;if(s==='levelup'){if(k&&t.includes(k)&&G.P.lvl>=n)return t;__s();continue}if(s==='evolve'){G.tick(1/30);continue}if(s!=='play')return s;if(!k&&G.P.lvl>=n)return 'ok';__cond();G.P.hp=G.P.max;G.P.inv=9;G.addExp(G.P.need);G.tick(1/30)}return 'x'}""", [lv, key])
        await begin('wolf'); print(await to(4, '레벨')); await shot('01_levelup', 'levelBox')
        await pg.evaluate("()=>{const e=document.querySelector('#cards .card');e.click()}"); await shot('02_levelup_back', 'levelBox')
        for ch, rt, fin, nm in [('wolf',0,0,'wolf'),('lizard',0,0,'liz'),('archer',0,0,'arch'),('chimera',0,0,'chim'),('snail',0,0,'snail'),('ghost',0,0,'ghost'),('twins',0,0,'twin')]:
            await pg.evaluate("()=>{location.hash='';}"); await begin(ch, rt, fin)
            if ch != 'twins':
                print(nm, await to(10, '갈림길')); await shot(f'1_{nm}_route', 'levelBox')
            if ch in ('wolf','lizard','archer'):
                print(nm, await to(20, '최종 진화')); await shot(f'2_{nm}_final', 'levelBox')
            print(nm, await to(10 if ch=='twins' else 20, '스킬')); await shot(f'3_{nm}_skill', 'levelBox')
            await pg.evaluate("()=>{const e=document.querySelector('#cards .card');e&&e.click()}"); await shot(f'4_{nm}_skill_back', 'levelBox')
            await pg.evaluate("()=>{let g=0;while(__G.state!=='play'&&g++<400)__s()}")
            if ch in ('twins','lizard'): await pg.keyboard.press('p'); await shot(f'5_{nm}_pause', 'pauseBox'); await pg.keyboard.press('p')
        for L, ch in [(2,'gun'),(5,'lizard'),(5,'archer'),(15,'lizard'),(9,'ghost'),(9,'lizard')]:
            await begin(ch); await to(L, None); await pg.evaluate("()=>{for(let i=0;i<4;i++)__G.tick(1/30)}")
            t = await pg.evaluate("()=>__G.banner&&__G.banner.txt"); res.append((f'banner_{ch}{L}', len(t or ''))); await shot(f'6_banner_{ch}{L}')
        for id_, fn in [('setBox','0'),('shopBox','openShop'),('heartBox','openHeart'),('gachaBox','openGacha'),('achBox','openAch'),('dexBox','openDex'),('chBox','openChMenu')]:
            await pg.reload(); await pg.wait_for_function('window.__G&&__G.ready', timeout=60000); await pg.wait_for_timeout(300)
            ok = await pg.evaluate("n=>{try{(0,eval)(n)();return 1}catch(e){return ''+e}}", fn); print(id_, ok); await shot('7_' + id_, id_)
        for r in res: print(r)
        print('errs', pg.errs); await b.close()
asyncio.run(main())
