"""게임 빌드: src/game_template.html 의 '__XXX__' 토큰을 src/assets 이미지(base64)로 바꿔 build/hell_survive.html 을 만든다.
사용: python3 src/build.py            → build/hell_survive.html (그림 포함 단일 파일 · 공유용)
      python3 src/build.py --split    → index.html (그림은 src/assets/ 를 따로 불러옴 · GitHub Pages 배포용, v8.14)
      python3 src/build.py [출력경로] (단일 파일, 경로 지정)
      --mobile 을 붙이면 📱 모바일 전용 빌드(v10.50): build/hell_survive_mobile.html (넓은 시야 · 터치 조작 · 모든 층·캐릭터 열림 · 영혼 조각 무한)
      --dotcheck 를 붙이면 도트 확인용 빌드(v10.76): build/hell_survive_dotcheck.html (마왕 목록 → 바로 마왕전 · 체력 무한)
      --bossrush 를 붙이면 ⚔ 보스 러시 전용 빌드(v10.27): build/hell_survive_bossrush.html · --split 과 함께면 bossrush.html"""
import re, base64, hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ASSETS = {
    '__ATLAS__': 'opt/atlas.webp',
    '__WDOT__': 'wolf/wdot.webp',
    '__PUP__': 'opt/pup.webp',
    '__DARK__': 'final/dark.webp',
    '__TWIN__': 'final/twin.webp',
    '__TRIPLE__': 'opt/triple.webp',
    '__BUG__': 'evo/bug_q.png',
    '__SNAIL__': 'snail/snail_q.png',
    '__FLOOR__': 'opt/floor.webp',
    '__PROPS__': 'opt/props.webp',
    '__CASTLE__': 'castle/castle_q.png',
    '__ARENA__': 'opt/arena.webp',
    '__BOSS__': 'opt/boss.webp',
    '__MOBS__': 'opt/mobs.webp',
    '__BLOOD__': 'opt/blood.webp',
    '__BLOOD2__': 'final/blood2.webp',
    '__HOLY__': 'opt/holy.webp',
    '__ITEMS__': 'final/items.webp',
    '__DROPHB__': 'final/drop_hb.webp',
    '__DROPPO__': 'final/drop_po.webp',
    '__ELF0__': 'opt/elf0.webp',
    '__ELF1__': 'v401/n_elf.webp',
    '__SKEL__': 'v401/n_skel.webp',
    '__LAVASN__': 'opt/lavasn.webp',
    '__LAVAFX__': 'opt/lavafx.webp',
    '__VENOM2__': 'opt/venom2.webp',
    '__VENOM3__': 'final/venom3.webp',
    '__VENOMFX__': 'final/venomfx.webp',
    '__MINI__': 'opt/mini.webp',
    '__CHIM0__': 'v401/n_chimw.webp',
    '__CHIM1__': 'v401/n_chim1.webp',
    '__CHIM2__': 'opt/chim2.webp',
    '__CHIMFX__': 'opt/chimfx.webp',
    '__FLM1__': 'opt/flm1.webp',
    '__FLM2__': 'final/flm2.webp',
    '__FLMFX__': 'opt/flmfx_c.webp',
    '__DRM1__': 'v401/n_drm1.webp',
    '__DRM2__': 'v401/n_drm2.webp',
    '__DRFX__': 'final/drfx.webp',
    '__ARCR__': 'opt/arcr.webp',
    '__ARCH__': 'opt/arch.webp',
    '__ARFX__': 'final/arfx.webp',
    '__HLFX__': 'final/hlfx.webp',
    '__SLOT__': 'opt/slot.webp',
    '__UNIQ__': 'opt/uniq.webp',
    '__EYEM__': 'final/eyem.webp',
    '__RELIC__': 'final/relic.webp',
    '__LIZ0__': 'v401/n_liz0.webp',
    '__LIZ1__': 'v401/n_liz1.webp',
    '__LIZ2__': 'v401/n_liz2.webp',
    '__LIZ3__': 'final/liz3.webp',
    '__TW0__': 'cd/cd1.webp',
    '__TW1__': 'cd/cd2.webp',
    '__TW2__': 'cd/cd3.webp',
    '__FWB__': 'v404/fwb.webp',
    '__FWP__': 'v404/fwp.webp',
    '__FWFX__': 'v404/fwfx.webp',
    '__BMAP__': 'v404/bmap.webp',
    '__GH__': 'gh/gh.webp',
    '__GRN__': 'grn/grn.webp',
    '__GG__': 'gg/gg_c.webp',
    '__OC__': 'oc/oc.webp',
    '__LG__': 'lg/lg.webp',
    '__BS__': 'bs/bs.webp',
    '__SKB__': 'sk/skb.webp',
    '__SKW__': 'sk/skw.webp',
    '__CM__': 'ch/cm.webp',
    '__AB__': 'ch/ab.webp',
    '__AN__': 'an/an.webp',
    '__ANFX__': 'an/anfx.webp',
    '__AMAP__': 'an/amap.webp',
    '__GUN__': 'gun/gun.webp',
    '__FISH__': 'fish/fish.webp',
    '__FISH1__': 'fish/fish1.webp',
    '__FISH2__': 'fish/fish2.webp',
    '__MFLOOR__': 'mush/mfloor.webp',
    '__MPROPS__': 'mush/mprops.webp',
    '__MMOB__': 'mush/mmob.webp',
    '__MMAP__': 'mush/mmap.webp',
    '__MGN__': 'mgn/phase1_a.png',
    '__MGNB__': 'mgn/phase1_b.png',
    '__MGN2__': 'mgn/phase2_a.png',
    '__MGN2B__': 'mgn/phase2_b.png',
    '__MGNP__': 'mgn/pillar.png',
    '__MGNFX__': 'mgn/fx.png',
    '__GFLOOR__': 'gard/gfloor.webp',
    '__FMOB__': 'fire/fmob.webp', '__FFLOOR__': 'fire/ffloor.webp', '__FPROPS__': 'fire/fprops.webp',
    '__DMOB__': 'dosan/dmob.webp', '__DFLOOR__': 'dosan/dfloor.webp', '__DPROPS__': 'dosan/dprops.webp',
    '__IFLOOR__': 'ice/ifloor.webp', '__IPROPS__': 'ice/iprops.webp', '__IMOB__': 'ice/imob.webp',
    '__GPROPS__': 'gard/gprops.webp',
    '__GMAP__': 'gard/gmap.webp',
    '__SFLOOR__': 'sea/sfloor.webp',
    '__SPROPS__': 'sea/sprops.webp',
    '__SMOB__': 'sea/smob.webp',
    '__SMAP__': 'sea/smap.webp',
    '__HORSE__': 'horse/horse.webp',
    '__AN2__': 'an/an2.webp',
    '__SHK__': 'shk/shk.webp',
    '__STATUE__': 'statue/statue.webp',
    '__SKGUNH__': 'skin/gunH.webp',
    '__SKGUNE__': 'skin/gunE.webp',
    '__HEART__': 'heart/heart.webp',
    '__HDOK__': 'heart/dok_heart.webp',
    '__HFUSE__': 'heart/hfuse.webp',
    '__HFUSE3__': 'heart/hfuse3.webp',
    '__RELMASK__': 'final/relmask.webp',
    '__IMP__': 'imp/imp.webp',
    '__CVT__': 'cvt/cvt.webp',
    '__SNK__': 'snk/snk.webp',
    '__TIG__': 'tig/tig.webp',
    '__WHL__': 'whl/whl.webp',
    '__WHLFX__': 'whlfx/whlfx.webp',
    '__TIGFX__': 'tig/tigfx.webp',
    '__RUD__': 'rud/rud.webp',
    '__RUDFX__': 'rud/rudfx.webp',
    '__FRW__': 'frw/frw.webp',
    '__LAD__': 'lad/lad.webp',
    '__FMAP__': 'fmap/fmap.webp',
    '__DMAP__': 'dmap/dmap.webp',
    '__IMAP__': 'imap/imap.webp',
    '__BEAR__': 'bear/bear.webp',
    '__BEARFX__': 'bear/bearfx.webp',
    '__LIL__': 'lil/lil.webp',
    '__LILFX__': 'lil/lilfx.webp',
    '__RELKEY__': 'final/relkey.webp', '__RELPHOENIX__': 'final/relphoenix.webp', '__RELFANG__': 'final/relfang.webp',
    '__HFW__': 'heart/hfw.webp',
    '__DK__': 'dk/dk.webp',
    '__STL__': 'stl/stl.webp',
    '__GOLDR__': 'gold/gold.webp', '__CHFLOOR__': 'chmap/chfloor.webp', '__CHDOT__': 'chmap/chdot.webp', '__CHSQ__': 'chmap/chsq.webp', '__TRI__': 'tri/tri.webp', '__CHPROPS__': 'chmap/chprops.webp', '__TMOB__': 'tar/tmob.webp', '__PMOB__': 'pan/pmob.webp', '__TTN__': 'tar/ttn.webp', '__HNT__': 'hnt/hnt.webp', '__PFLOOR__': 'pan/pfloor.webp', '__PPROPS__': 'pan/pprops.webp', '__PMAP__': 'pan/pmap.webp', '__TMAP__': 'tar/tmap.webp', '__TMAP2__': 'tar/tmap2.webp', '__SLM__': 'slm/slm.webp', '__SLMFX__': 'slm/slmfx.webp', '__TFLOOR__': 'tar/tfloor.webp', '__TPROPSI__': 'tar/tprops.webp',
    '__BYU__': 'bny/bny.webp',
    '__DOK__': 'dok/dok.webp',
    '__DOKFX__': 'dokfx/dokfx.webp',
    '__SKWOLFE__': 'skin/wolfE.webp',
    '__TOX__': 'tox/tox.webp',
    '__KNG__': 'kng/kng.webp', '__VFT__': 'vft/vft.webp', '__QN__': 'qn/qn.webp', '__ADM__': 'adm/adm.webp', '__ZOM__': 'zom/zom.webp', '__GMOB__': 'gard/gmob.webp', '__GNM__': 'gard/gnm.webp',
    '__SKELF__': 'skin/skelF.webp',
    '__SKELFA__': 'skin/skelF_arrow_c.webp',
    '__SKTWS__': 'skin/twS.webp',
    '__SKATWS__': 'skin/twS_art.webp',
    '__SKGHOSTG__': 'skin/ghostG.webp',
    '__SKAGHOSTG__': 'skin/ghostG_art.webp',
    '__SKLIZG__': 'skin/lizG.webp',
    '__SKALIZG__': 'skin/lizG_art.webp',
    '__SKAGUNH__': 'skin/gunH_art.webp',
    '__SKAGUNE__': 'skin/gunE_art.webp',
    '__SKAWOLFE__': 'skin/wolfE_art.webp',
    '__SKWOLFB__': 'skin/wolfB.webp',
    '__SKGHOSTU__': 'skin/ghostU.webp',
    '__SKAGHOSTU__': 'skin/ghostU_art.webp',
    '__SKAWOLFB__': 'skin/wolfB_art.webp',
    '__SH__': 'mush/sh.webp',
    '__MIMIC__': 'mimic/mimic.webp',
    '__UICARD__': 'ui/card.webp',
    '__UICARDS__': 'ui/cardsel.webp',
    '__UICARDL__': 'ui/cardlock.webp',
    '__UIBAR__': 'ui/bar.webp',
    '__UIBARR__': 'ui/barred.webp',
    '__UIBARD__': 'ui/bardeep.webp',
    '__UIBTN__': 'ui/btn.webp',
    '__UIBTNR__': 'ui/btnred.webp',
    '__UIARL__': 'ui/arl.webp',
    '__UIARR__': 'ui/arr.webp',
    '__UIICON__': 'ui/icons.png',
    '__UIICONC__': 'ui/icons.png',
    '__CHWIN__': 'ui/chwin.png', '__CHPNL__': 'ui/chpnl.png', '__CHPNLG__': 'ui/chpnlg.png', '__CHPNLR__': 'ui/chpnlr.png', '__CHGAU__': 'ui/chgau.png', '__CHFILL__': 'ui/chfill.png', '__CHFILLG__': 'ui/chfillg.png', '__CHTEX__': 'ui/chtex.png',
    '__CHBTN__': 'ui/chbtn.png',
    '__CHBTNR__': 'ui/chbtnr.png',
    '__TITLE__': 'title/title.webp',
    '__PFX__': 'pfx/pfx.webp', '__PFXB__': 'pfx/pfxb.webp', '__PFXL__': 'pfx/pfxl.webp', '__PFXC__': 'pfx/pfxc.webp', '__PFXF__': 'pfx/pfxf.webp', '__PFXM__': 'pfx/pfxm.webp', '__PFXS__': 'pfx/pfxs.webp', '__PFXT__': 'pfx/pfxt.webp', '__PFXU__': 'pfx/pfxu.webp', '__PFXP__': 'pfx/pfxp.webp', '__PFXQ__': 'pfx/pfxq.webp', '__PFXR__': 'pfx/pfxr.webp', '__PFXX__': 'pfx/pfxx.webp', '__FONT_GAL__': 'font/Galmuri11-Bold.woff2', '__SFXPK__': 'sfx/sfx.ogg', '__SFXPKB__': 'sfx/sfxb.ogg', '__TWA__': 'twa/twa.webp', '__TWAFX__': 'twa/twafx.webp', '__AMK__': 'amk/amk.webp', '__AMKFX__': 'amk/amkfx.webp', '__AN3__': 'an3/an3.webp', '__AN3FX__': 'an3/an3fx.webp',
    '__SKTW__': 'sk/sktower.webp',
    '__CHRSHEET__': 'chr/chr.webp',
    '__CATHTOP__': 'pan/cathedral-top.webp',
    '__CATHARENA__': 'pan/cathedral-arena.webp',
    '__FMAPUL__': 'fmap/fmap-upper-l.webp',
    '__FMAPUR__': 'fmap/fmap-upper-r.webp',
    '__FMAPLL__': 'fmap/fmap-lower-l.webp',
    '__FMAPLR__': 'fmap/fmap-lower-r.webp',
    '__SMAPU__': 'sea/smap-upper.webp',
    '__SMAPL__': 'sea/smap-lower.webp',
}
def b64(p): return ('data:font/woff2' if p.endswith('.woff2') else 'data:audio/ogg' if p.endswith('.ogg') else 'data:image/' + ('webp' if p.endswith('.webp') else 'png')) + ';base64,' + base64.b64encode(open(os.path.join(HERE, 'assets', p), 'rb').read()).decode()
DEMO = '--demo' in sys.argv or '--demo-min' in sys.argv   # v10.78 웹 데모: --split + --release를 포함, 결과는 demo/ 폴더 + build/hell survive demo v.N.NN.zip
DEMO_URL = 'https://preytodemonlord.org/'   # 데모 주소(og:url · og:image). 빈칸이면 og:url 줄을 빼고 빌드한다
DEMO_MIN = '--demo-min' in sys.argv   # 인라인 스크립트를 terser로 압축 (검증을 모두 통과할 때만 기본값으로 쓴다 — 지금은 선택)
if DEMO: sys.argv += ['--split', '--release']
SPLIT = '--split' in sys.argv; DOTC = '--dotcheck' in sys.argv; BRO = '--bossrush' in sys.argv; MOBILE = '--mobile' in sys.argv; args = [a for a in sys.argv[1:] if not a.startswith('--')]
DEMO_DROP = set('''PFXF PFXL GFLOOR GPROPS GMAP GMOB GNM SFLOOR SPROPS SMOB SMAP IFLOOR IPROPS IMOB FMOB FFLOOR FPROPS DMOB DFLOOR DPROPS FMAP DMAP IMAP
  TMOB PMOB TTN HNT PFLOOR PPROPS PMAP TMAP TMAP2 TFLOOR TPROPSI BYU DOK DOKFX KNG VFT QN ADM ZOM IMP CVT SNK TIG TIGFX WHL WHLFX RUD RUDFX FRW LAD
  BEAR BEARFX LIL LILFX STL TWA TWAFX AMK AMKFX AN3 AN3FX GRN HDOK CHRSHEET CATHTOP CATHARENA FMAPUL FMAPUR FMAPLL FMAPLR SMAPU SMAPL'''.split()) if DEMO and '--demo-all' not in sys.argv else set()
BLANK = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=='
def url(p):   # 분리 배포: 내용 해시를 붙여 그림이 바뀌면 브라우저 캐시도 자동으로 새로 받는다
    h = hashlib.md5(open(os.path.join(HERE, 'assets', p), 'rb').read()).hexdigest()[:8]
    return 'src/assets/' + p + '?v=' + h
s = open(os.path.join(HERE, 'game_template.html'), encoding='utf8').read()
for k in ASSETS: assert s.count("'" + k + "'") == 1, k
def put_assets(s):   # v11.17 한 번에 바꾼다 — 그림마다 200MB 문자열을 통째로 다시 쓰느라 단일 파일 빌드가 몇 분씩 걸렸다
    return re.sub(r"'(__[A-Z0-9_]+__)'", lambda m: "'" + (BLANK if m[1].strip('_') in DEMO_DROP else url(ASSETS[m[1]]) if SPLIT else b64(ASSETS[m[1]])) + "'" if m[1] in ASSETS else m[0], s)
if DEMO: s = put_assets(s)
if '--release' in sys.argv:   # v10.66 출시 빌드: 개발 흔적(패치노트·쿠폰·마왕전 체험) 숨김
    assert s.count('const REL = false;') == 1
    s = s.replace('const REL = false;', 'const REL = true;')
if DOTC:   # v10.76 도트 확인용 빌드: 플래그와 제목만 바꾼다 (마왕 목록 → 바로 마왕전, 그림은 본 게임 그대로)
    assert s.count('const DOTC = false;') == 1 and s.count('<title>먹이에서 마왕까지</title>') == 1
    s = s.replace('const DOTC = false;', 'const DOTC = true;').replace('<title>먹이에서 마왕까지</title>', '<title>먹이에서 마왕까지 — 도트 확인</title>')
if BRO:   # 보스 러시 전용 빌드: 플래그와 제목만 바꾼다
    assert s.count('const BRO = false;') == 1 and s.count('<title>먹이에서 마왕까지</title>') == 1
    s = s.replace('const BRO = false;', 'const BRO = true;').replace('<title>먹이에서 마왕까지</title>', '<title>먹이에서 마왕까지 — 보스 러시</title>')
if MOBILE:   # v10.50 📱 모바일 전용 빌드: 플래그 · 제목 · 뷰포트(확대 막기)만 바꾼다
    assert s.count('const MBL = false;') == 1 and s.count('<title>먹이에서 마왕까지</title>') == 1 and s.count('<meta name="viewport" content="width=device-width, initial-scale=1.0">') == 1
    s = s.replace('const MBL = false;', 'const MBL = true;').replace('<title>먹이에서 마왕까지</title>', '<title>먹이에서 마왕까지 — 모바일</title>').replace('<meta name="viewport" content="width=device-width, initial-scale=1.0">', '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">')
if DEMO:   # v10.78 웹 데모: 플래그 · 범위(지하 10층) · 정식판 잠금 · 의견·후원 창. 데모 전용 코드는 src/demo/에 두고 여기서만 끼워 넣는다
    import demo_build
    s = demo_build.patch(s, HERE, DEMO_URL)
    if DEMO_MIN: s = demo_build.minify(s)
    demo_build.write(s, ROOT, HERE, DEMO_DROP, ASSETS)
    sys.exit(0)
out = os.path.join(ROOT, 'dotcheck.html' if DOTC else 'mobile.html' if MOBILE else 'bossrush.html' if BRO else 'index.html') if SPLIT else (args[0] if args else os.path.join(ROOT, 'build', 'hell_survive_dotcheck.html' if DOTC else 'hell_survive_mobile.html' if MOBILE else 'hell_survive_bossrush.html' if BRO else 'hell_survive.html'))
os.makedirs(os.path.dirname(out), exist_ok=True)
s = put_assets(s); assert not [k for k in ASSETS if "'" + k + "'" in s]
open(out, 'w', encoding='utf8').write(s)
print(out, len(s) // 1024, 'KB', '(분리)' if SPLIT else '(단일 파일)')
