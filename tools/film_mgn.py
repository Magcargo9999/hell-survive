"""만균의 어머니 홍보 클립 촬영 — 시계를 직접 넘기며 캔버스를 JPEG로 저장 (30fps)
사용: python3 tools/film_mgn.py <도트확인 빌드 html> <출력 폴더> [가로 세로]
같은 대본(패턴을 정해진 시각에 직접 시작)이라 코드 그림판·도트판 두 번 찍어 나란히 놓을 수 있다."""
import asyncio, os, sys, base64
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
SRC, OUT = sys.argv[1], sys.argv[2]
VW, VH = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1500, 1200)
os.makedirs(OUT, exist_ok=True)
FPS = 30
# 대본: (시작 초, JS) — e = boss, A = mgn, W = MGW
SCRIPT = [
  (0.0, "e.st='Intro';A.seen=false;e.t=0;P.y=W.cy+380;"),
  (2.3, "A.k=1;A.enterA();"),
  (5.0, "e.hp=e.max*0.62;A.k=1;P.x=W.cx-150;P.y=W.cy+190;A.enterE();"),
  (6.9, "P.x=W.cx;P.y=W.cy+380;G.mgnBreak(W.nodes[A.occ]);"),
  (9.6, "e.hp=e.max*0.39;"),
  (12.0, "A.k=1;A.enterF();"),
]
DUR = 15.0
JS_STEP = """(a)=>{const G=__G,P=G.P,e=G.boss,A=G.mgn,W=G.MGW;
  if(a.js){(new Function('G','P','e','A','W',a.js))(G,P,e,A,W);}
  P.inv=9;P.hp=P.max;if(A){A.shiftT=99;A.lashCd=99;if(e.st==='Idle'&&e.stT<50)e.stT=99;}
  G.tick(1/30);
  G.cam.x=W.cx;G.cam.y=W.cy-(e.ph>=2?150:90);
  G.render();return document.querySelector('canvas').toDataURL('image/jpeg',0.9).slice(23);}"""
async def main():
  async with async_playwright() as pw:
    b = await pw.chromium.launch()
    pg = await b.new_page(viewport={'width': VW, 'height': VH})
    await pg.goto('file://' + os.path.abspath(SRC))
    await pg.wait_for_function("window.__G && __G.ready", timeout=60000)
    await pg.wait_for_function("!__G.allImgs || __G.allImgs()", timeout=120000, polling=500)
    await pg.evaluate("document.querySelector(`#broPanel .broB[data-b='mgn']`).click()")
    await pg.wait_for_function("__G.state==='play' && __G.boss && __G.boss.bk==='mgn' && __G.mgn", timeout=60000)
    await pg.evaluate("window.requestAnimationFrame=()=>0")   # 게임 루프를 멈추고 직접 넘긴다
    await pg.wait_for_timeout(300)
    await pg.evaluate("(()=>{const G=__G;G.P.x=G.MGW.cx;G.P.y=G.MGW.cy+380;for(let i=0;i<6;i++){G.P.inv=9;G.tick(1/30)}})()")
    q = list(SCRIPT); n = int(DUR * FPS)
    for i in range(n):
      t = i / FPS; js = ''
      while q and q[0][0] <= t + 1e-6: js += q.pop(0)[1]
      d = await pg.evaluate(JS_STEP, {'js': js})
      open(os.path.join(OUT, f'f{i:04d}.jpg'), 'wb').write(base64.b64decode(d))
    print('frames', n, 'errs?')
    await b.close()
asyncio.run(main())
