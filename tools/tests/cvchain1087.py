"""v10.87 화염죄수 쇠사슬 회피 봇: keep(그대로 걷기) = 맞아야 하고, rev(고정되는 순간 반대로) = 대부분 피해야 한다 (도트 확인 빌드 필요: python3 src/build.py --dotcheck)"""
import asyncio,json
from playwright.async_api import async_playwright
BOT = r"""(cfg)=>new Promise(res=>{const G=__G,P=G.P,W=G.CVW,b=G.boss;let out=[],trial=0,phase='setup',dir=1,sw=false,t0=0,cur=null;
 const keysSet=k=>{G.keys.clear();if(k)G.keys.add(k)};
 function setup(){W.chain=null;W.tether=null;P.cvTetImm=0;P.x=b.x-cfg.d;P.y=b.y-200;dir=1;sw=false;cur=null;phase='walk';t0=performance.now();}
 function step(){ if(trial>=cfg.n){keysSet(null);res(out);return;}
  P.spd=cfg.v;P.slowT=0;P.hp=P.max;b.x=cfg.bx;b.y=cfg.by;
  if(phase==='setup'){setup();}
  if(phase==='walk'&&performance.now()-t0>7000){out.push({hit:0,to:1});trial++;phase='setup';}
  if(phase==='walk'){ if(performance.now()-t0>400 && !W.chain && !cur){G.cvChainStart(b);} 
    const c=W.chain; if(c&&c!==cur){cur=c;sw=false;}
    let k=dir>0?'ArrowDown':'ArrowUp';
    if(c&&c.ph==='warn'&&c.t>=c.a&&!sw){sw=true; if(cfg.s==='rev')dir=-dir; if(cfg.s==='stop')dir=0;}
    if(c&&c.ph!=='warn'&&cfg.s!=='keep'&&sw===true){} 
    if(c&&c.ph==='warn'&&c.t<c.a&&cfg.s==='stop')dir=dir||1;
    keysSet(dir===0?null:(dir>0?'ArrowDown':'ArrowUp'));
    if(W.tether){out.push({hit:1,n:cur?cur.n:-1});trial++;phase='setup';}
    else if(!W.chain&&cur&&cur.n===1){out.push({hit:0});trial++;phase='setup';}
  }
  requestAnimationFrame(step);}
 requestAnimationFrame(step);})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':720})
        await pg.goto('file:///home/claude/hell-survive/build/hell_survive_dotcheck.html',timeout=180000); await pg.wait_for_function('!!(window.__G&&__G.dotGo)',timeout=180000)
        await pg.evaluate("__G.dotGo('cvt')"); await pg.wait_for_function("__G.boss&&__G.boss.bk==='cvt'&&__G.state==='play'",timeout=90000); await pg.wait_for_timeout(3500)
        bx,by=await pg.evaluate("[__G.boss.x,__G.boss.y]")
        bx+=250
        for s in ['keep','rev']:
            for v in [150,320]:
                for d in [180,400]:
                    r=await pg.evaluate(BOT,{'s':s,'v':v,'d':d,'n':3,'bx':bx,'by':by})
                    print(s,v,d,'맞음',sum(x['hit'] for x in r),'/',len(r),[x.get('n') for x in r if x['hit']],'시간초과',sum(x.get('to',0) for x in r),flush=True)
        await b.close()
asyncio.run(main())
