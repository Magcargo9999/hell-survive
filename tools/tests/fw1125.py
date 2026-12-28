"""v11.25 공허의 마해룡 포식자의 파도(굵은 도트) 확인: 세 방향 × 여섯 순간을 한 장으로 → build/pfx/fw1125.png
사용: python3 -m http.server 8124 & GAME_URL=http://localhost:8124/index.html PYTHONPATH=tools python3 tools/tests/fw1125.py"""
import asyncio, base64, io, os, sys
sys.path.insert(0, 'tools')
from PIL import Image
from playwright.async_api import async_playwright
from h301 import newpage
T = [0.12, 0.3, 0.55, 0.8, 0.95, 1.2]
async def main():
    os.makedirs('build/pfx', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox']); pg = await newpage(b, 1280, 720)
        await pg.evaluate("()=>{const G=__G;G.SAVE.chars.fish=true;G.startGame('fish');}")
        await pg.wait_for_function("__G.state==='play'", timeout=60000)
        await pg.evaluate("()=>__lv(21)"); await pg.wait_for_function("!!__G.IMG.pfxf && !!__G.IMG.fish2", timeout=60000)
        D = [(1, 0), (-0.7, -0.7), (0, 1)]; M = Image.new('RGB', (704 * 3, 444 * len(D) * 2))
        for n, (dx, dy) in enumerate(D):
            R = await pg.evaluate("""([dx,dy,T])=>{const G=__G,P=G.P; for(let i=0;i<150;i++)G.tick(1/60); G.enemies.length=0; G.pfxs.length=0; for(let i=0;i<9;i++)G.spawnEnemy(); G.enemies.forEach((e,i)=>{e.hp=e.max=1e6;const d=150+i*62,s=(i%3-1)*52;e.x=P.x+dx*d-dy*s;e.y=P.y+dy*d+dx*s;});
              P.lastX=dx;P.lastY=dy;P.skT=0;P.hp=P.max;G.cast(); const out=[]; let t=0; const cv=document.querySelector('canvas'); for(const w of T){ while(t<w){G.tick(1/60);t+=1/60;} G.render(); out.push(cv.toDataURL('image/jpeg',0.92)); } return out;}""", [dx, dy, T])
            for i, u in enumerate(R):
                im = Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); im = im.resize((1280, 720)) if im.width != 1280 else im
                M.paste(im.crop((290, 140, 990, 580)), (i % 3 * 704, (n * 2 + i // 3) * 444))
        M.save('build/pfx/fw1125.png'); print('errors', pg.errs[:5]); await b.close()
asyncio.run(main())
