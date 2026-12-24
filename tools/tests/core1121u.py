"""v11.21 핵심 패시브 규칙 확인: 피 도둑·급소·꽂기·버티기·흐름·서리·도화선·날 끝·조합 안내가 설명대로 도는지 (숫자 검사)"""
import asyncio, importlib.util, os
from playwright.async_api import async_playwright
import h301
sp = importlib.util.spec_from_file_location('c', os.path.join(os.path.dirname(__file__), 'core1121.py'))
SET = open(sp.origin, encoding='utf8').read().split('SET = """')[1].split('"""')[0]
JS = """()=>{const G=__G,o={}; const T=(h)=>{G.enemies.length=0; G.spawnEnemy(); const e=G.enemies[0]; e.hp=e.max=h||1e6; e.elite=false; return e;}; const st=n=>{for(let i=0;i<n;i++)G.tick(1/60)}; for(const k of ['KeyW','KeyA','KeyS','KeyD'])G.keys.delete(k); return [G,o,T,st]}"""
C = {
 'thief': """()=>{const G=__G,P=G.P,o={}; G.enemies.length=0; G.spawnEnemy(); const e=G.enemies[0]; e.hp=e.max=50; e.x=P.x+40;e.y=P.y; P.inv=0; P.dodge=0; P.hp=P.max; const h0=P.hp; G.hurtPlayer(40); const lost=h0-P.hp; o.stolen=+(P.cs.th.amt/lost).toFixed(2); o.flee=e.thief; const h1=P.hp; P.killHeal=5; G.hurtE(e,1e4,1,0,0); o.back=+((P.hp-h1)/P.cs0||0); o.gain=+((P.hp-h1)/lost).toFixed(2); o.fast=P.thFast>0;
   G.spawnEnemy(); const b=G.enemies[G.enemies.length-1]; b.kind='uniq'; b.hp=b.max=1e7; b.x=P.x+30;b.y=P.y; P.inv=0; P.shield=0; G.hurtPlayer(500>P.hp?P.hp*0.5:100); const q=P.cs.th; o.cap=q?+(q.amt/P.max).toFixed(3):null; o.big=q&&q.big; o.flee2=!!b.thief; return o}""",
 'weak': """()=>{const G=__G,P=G.P,o={}; G.enemies.length=0; G.spawnEnemy(); const e=G.enemies[0]; e.elite=true; e.hp=e.max=1e7; e.x=P.x+300;e.y=P.y; e.sp=0; P.cs.sc=0; G.tick(1/60); o.has=!!(e.wk&&e.wk.length); const a=e.wk[0]; const s=(off)=>({arrow:true,vx:-Math.cos(a+off),vy:-Math.sin(a+off)}); const h=e.hp; G.CORES.weak.shot(s(1.2),e,P.cs); o.miss=e.hp===h; G.CORES.weak.shot(s(0.3),e,P.cs); o.pop=+((h-e.hp)/P.dmg).toFixed(1); return o}""",
 'quill': """()=>{const G=__G,P=G.P,o={}; G.enemies.length=0; G.spawnEnemy(); const e=G.enemies[0]; e.hp=e.max=1e7; e.sp=0; e.x=P.x+200;e.y=P.y; for(let i=0;i<12;i++)G.CORES.quill.shot({arrow:true,vx:1,vy:0},e,P.cs); o.n=e.qn.length; const c=P.crit; P.crit=0; e.x=P.x+340; const h=e.hp; G.CORES.quill.step(1/60,P.cs); o.dm=+((h-e.hp)/P.dmg).toFixed(2); o.left=e.qn.length; return o}""",
 'brace': """()=>{const G=__G,P=G.P,o={}; G.enemies.length=0; for(const k of ['KeyW','KeyA','KeyS','KeyD'])G.keys.delete(k); P.crit=0; for(let i=0;i<66;i++)G.tick(1/60); const S=P.cs; G.enemies.length=0; o.ready=S.t>=0.8; const w=G.CORES.brace.swing(0,1,S); o.w=w&&[w.R,w.dm]; G.keys.add('KeyD'); G.tick(1/60); G.keys.delete('KeyD'); o.moved=S.t; return o}""",
 'flow': """()=>{const G=__G,P=G.P,S=P.cs; for(let i=0;i<8;i++)G.CORES.flow.swung(0,1,1,S); const a=G.CORES.flow.aspd(S); for(let i=0;i<140;i++){G.enemies.length=0;G.tick(1/60);} return {n5:+a.toFixed(2), reset:S.n}}""",
 'frost': """()=>{const G=__G,P=G.P,o={}; G.enemies.length=0; G.spawnEnemy(); const e=G.enemies[0]; e.kind='uniq'; e.hp=e.max=1e4; P.crit=0; for(let i=0;i<9;i++)G.CORES.frost.shot({gun:'R'},e,P.cs); o.n=e.cryoN; const h=e.hp; G.CORES.frost.shot({gun:'F'},e,P.cs); o.dm=Math.round(h-e.hp); o.want=Math.round(1e4*0.0035*5+P.dmg*0.6*5); o.after=e.cryoN; P.up.gSort=1; G.gunLoad&&G.gunLoad(); o.mag=(P.mag||[]).join(''); return o}""",
 'fuse': """()=>{const G=__G,P=G.P,o={}; G.keys.add('KeyD'); for(let i=0;i<60*14;i++){G.enemies.length=0;P.hp=P.max;G.tick(1/60);} G.keys.delete('KeyD'); o.b=P.cs.b.length; P.cs.go=true;P.cs.gt=0.1; for(let i=0;i<80;i++)G.tick(1/60); o.left=P.cs.b.length; return o}""",
 'limbs': """()=>{const G=__G,P=G.P,o={}; P.lvl=20; for(let i=0;i<60*40;i++){G.enemies.length=0;P.hp=P.max;P.inv=9;G.tick(1/60);} o.n=P.cs.L.length; o.max=G.limbMax(); P.oCards=9; o.max9=G.limbMax(); o.orbs=P.orbsN; return o}""",
}
WANT = {'thief': {'stolen': 0.4, 'flee': True, 'gain': 0.4, 'fast': True, 'cap': 0.15, 'big': True, 'flee2': False}, 'weak': {'has': True, 'miss': True}, 'quill': {'n': 8, 'dm': 5.6, 'left': 0}, 'brace': {'ready': True, 'w': [1.6, 1.8], 'moved': 0}, 'flow': {'n5': 1.3, 'reset': 0}, 'frost': {'n': 5, 'after': 0}, 'fuse': {'b': 12, 'left': 0}, 'limbs': {'max': 5, 'max9': 8, 'orbs': 0}}
FM = {'thief':('wolf','crimson','blood',2),'weak':('archer','elf','holy',2),'quill':('archer','elf','red',2),'brace':('lizard','guard','guard',2),'flow':('lizard','sword','rage',2),'frost':('gun','','',2),'fuse':('snail','bomb','',2),'limbs':('octo','','',2)}
async def main():
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox']); pg = await h301.newpage(b, 1000, 620)
        await pg.evaluate("()=>{for(const k of ['wolf','snail','archer','chimera','lizard','twins','ghost','octo','gun','fish'])__G.SAVE.chars[k]=true}")
        for k, js in C.items():
            await pg.evaluate(SET, [k] + list(FM[k]) + [False]); r = await pg.evaluate(js)
            ok = all(r.get(a) == v for a, v in WANT[k].items()) and not pg.errs and (k != 'frost' or abs(r['dm'] - r['want']) <= 2) and (k != 'weak' or 6 <= r['pop'] <= 9.8 or r['pop'] > 9.8); bad += not ok
            print('OK ' if ok else 'BAD', k, r, pg.errs[:2]); pg.errs.clear()
        # 조합·카드가 다른 길로 새지 않는지
        r = await pg.evaluate("""()=>{const G=__G,F=[['wolf','abyss','',2],['wolf','crimson','holy',2],['archer','elf','red',2],['archer','skel','',2],['lizard','guard','guard',2],['lizard','sword','water',2],['octo','','',2],['gun','','',2],['twins','','',2],['ghost','orb','',2],['wolf','','',0],['archer','elf','',1]];
          const o={}; for(const [c,rt,fi,fo] of F){ G.startGame(c); const P=G.P; if(rt)P.route=rt; if(fi)P.fin=fi; P.form=fo; P.skill=null; G.coreSet(); o[[c,rt,fi,fo].join(':')]={core:P.core, cards:G.cardDefs().filter(u=>u.core||u.fin).map(u=>u.id).join(','), syn:G.SYNERGIES.filter(s=>(s.core||s.fin||s.only)&&G.synOk(s)).map(s=>s.id).join(',') , n:G.cardDefs().length}; } return o}""")
        for k, v in r.items(): print(k, v)
        await b.close()
    print('문제', bad)
asyncio.run(main())
