"""v11.21 핵심 패시브 확인: 길마다 패시브가 켜지고 갈고리·전용 카드·조합·딜 미터기 이름이 도는지 + 스크린샷(build/core/)
사용: PYTHONPATH=tools python3 tools/tests/core1121.py [패시브 id …]"""
import asyncio, os, sys
from playwright.async_api import async_playwright
import h301
os.makedirs('build/core', exist_ok=True)
FORMS = [('thief','wolf','crimson','blood',2),('shades','wolf','abyss','',2),('heads','wolf','twin','',2),('moon','wolf','crimson','holy',2),('tribute','wolf','crimson','fallen',2),
 ('weak','archer','elf','holy',2),('quill','archer','elf','red',2),('boomer','archer','skel','',2),('limbs','octo','','',2),('frost','gun','','',2),('fuse','snail','bomb','',2),
 ('brace','lizard','guard','guard',2),('flow','lizard','sword','rage',2),('pool','lizard','sword','water',2),('tipwhip','twins','','',2),
 ('scatter','ghost','orb','',2),('sabre','ghost','knight','',2),('slime','snail','venom','',2),('magma','snail','lava','',3),('gale','chimera','wind','',2),('blaze','chimera','flame','',2),('tendril','chimera','dream','',2),('aqua','fish','','',2)]
SET = """([id,ch,rt,fin,form,cards])=>{const G=__G,P0=G.SAVE; G.startGame(ch); const P=G.P; P.lvl=20; P.need=1e12; if(rt)P.route=rt; if(fin)P.fin=fin; for(let f=1;f<=form;f++){P.form=f;G.applyEvo(f);} G.coreSet(); P.hp=P.max; P.miniDone=true;
  G.tick(1/60); const uq=G.uniqueSkills?G.uniqueSkills():[]; if(uq.length){P.skill=uq[0];P.skT=0;}
  if(cards){ const all=G.cardDefs().filter(u=>u.core||['edge','yank','deepRoot','sprout','inkPool','uproot','gSort','gBarrel','gBluff','gRico','hotBlood','thirst','smash'].includes(u.id)); for(const u of all) for(let i=0;i<(u.max||5);i++){u.apply(P);P.up[u.id]=(P.up[u.id]||0)+1;}
    for(const sy of G.SYNERGIES) if(G.fits(sy)&&(sy.core||['gallows','allSlam','blackSea','blitz'].includes(sy.id))){P.syn[sy.id]=true;P.up[sy.id]=1;} }
  return {core:P.core, cards:G.cardDefs().map(u=>u.id), own:Object.keys(P.up).filter(k=>P.up[k]), syn:Object.keys(P.syn).filter(k=>P.syn[k])}}"""
RUN = """([id,sec,shotAt])=>{const G=__G,P=G.P; window.__k=window.__k||0; const S=window.__S||(window.__S={t:0,mx:{}});
  for(let i=0;i<sec*60;i++){ S.t+=1/60; P.hp=Math.max(P.hp,P.max*0.45); P.inv=Math.min(P.inv,0.2);
    const a=S.t*0.9; const mv = id==='brace' ? (S.t%3<0.5) : true; for(const k of ['KeyW','KeyA','KeyS','KeyD'])G.keys.delete(k);
    if(mv){ if(Math.cos(a)>0.38)G.keys.add('KeyD'); if(Math.cos(a)<-0.38)G.keys.add('KeyA'); if(Math.sin(a)>0.38)G.keys.add('KeyS'); if(Math.sin(a)<-0.38)G.keys.add('KeyW'); }
    if(i%240===10&&P.skill&&P.skT<=0)G.castSkill(); G.tick(1/60); if(G.state==='levelup')G.pick(0);
    const cs=P.cs; S.mx.q=Math.max(S.mx.q||0,G.coQ.length); S.mx.fx=Math.max(S.mx.fx||0,G.coFx.length); }
  return {state:G.state, mx:S.mx, core:P.core, dm:Object.fromEntries(Object.entries(G.DMETER).map(([k,v])=>[G.dmName(k)+'|'+k,Math.round(v)]))}}"""
async def main():
    pick = sys.argv[1:]; bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox'])
        pg = await h301.newpage(b, 1280, 720)
        await pg.evaluate("()=>{for(const k of ['wolf','snail','archer','chimera','lizard','twins','ghost','octo','gun','fish'])__G.SAVE.chars[k]=true}")
        for f in FORMS:
            if pick and f[0] not in pick: continue
            r = await pg.evaluate(SET, list(f) + [True]); await pg.evaluate("()=>{window.__S=null}")
            await pg.evaluate("""([id])=>{const G=__G,P=G.P; for(let i=0;i<14;i++)G.spawnEnemy(); G.enemies.slice(0,7).forEach((e,i)=>{e.hp=e.max=e.max*40; if(id==='weak'&&i<3)e.elite=true; const a=i*0.9; e.x=P.x+Math.cos(a)*200; e.y=P.y+Math.sin(a)*160;}); }""", [f[0]])
            o = await pg.evaluate(RUN, [f[0], 14, 0]); await pg.evaluate("()=>__G.render&&__G.render()"); await pg.screenshot(path=f'build/core/{f[0]}.png')
            o = await pg.evaluate(RUN, [f[0], 8.4, 0]); await pg.evaluate("()=>__G.render&&__G.render()"); await pg.screenshot(path=f'build/core/{f[0]}2.png')
            names = list(o['dm']); und = [n for n in names if 'undefined' in n or n.split('|')[0] == n.split('|')[1]]
            ok = r['core'] == f[0] and not und and not pg.errs; bad += not ok
            print('OK ' if ok else 'BAD', f[0], '| 조합', r['syn'], '| own', r['own'], '\n    ', o['mx'], o['state'], {n.split('|')[0]: v for n, v in o['dm'].items()}, und, pg.errs[:3]); pg.errs.clear()
        await b.close()
    print('문제', bad)
if __name__ == "__main__": asyncio.run(main())
