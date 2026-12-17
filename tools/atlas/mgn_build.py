"""v11.03 만균의 어머니 도트 → 아틀라스 (자르기 · 초록 배경 제거 · 배율만 — 색은 건드리지 않는다)

사용: python3 tools/atlas/mgn_build.py <시트1> <시트2> <시트3> <시트4> <시트5> <시트6> [--down 2] [--top 0.9]
  시트 = 1536×1024, 6열×4줄, 칸 256×256, 배경 #00FF00 (도트 프롬프트 그대로)
  1 상반신 A: 솟아오름 rise 6 / 대기 idle 6 / 충전·발사 cast 6 / 뿌리 채찍 lash 6
  2 상반신 B: 포자 뿌리기 spore 6 / 피격 hit 3 + 튕겨 나옴 eject 3 / 경직 stagger 4 / (빈 줄)
  3 전신 A:   부상 up 6 / 전신 대기 fidle 6 / 흡입 suck 6 / 방출 burst 6
  4 전신 B:   전신 뿌리 채찍 flash 6 / 피격 fhit 3 + 경직 fstag 3 / 사망 death 6 / 사망 death +2
  5 기둥:     자라남 grow 6 / 대기 idle 3 + 충전 charge 3 / 부서짐 break 5 + 그루터기 stump 1 / 싹 자라남 sgrow 4 + 싹 대기 sidle 2
  6 이펙트:   포자 낭종 pod 6 / 기둥 포자 폭발 boom 6 / 균사 가시 spike 6 / 뿌리 솟음 root 6
결과: src/assets/mgn/mgn.webp(몸, 시트 1~4) · mgnp.webp(기둥) · mgnfx.webp(이펙트) + build/mgn/mgn_tables.js (템플릿에 붙일 MGNF·MGPF·MGXF 표)
기준점: 상반신 = 칸 바닥에서 24px 위(기둥에 박힌 선) · 전신 = 칸 바닥에서 16px 위(뿌리 밑) · 기둥·가시·뿌리 = 그림의 맨 아래 · 낭종·폭발 = 칸 가운데 아래쪽
게임은 ×MGN_K(3) nearest — --down 2 로 절반으로 줄이면 칸 128 → 화면 384
템플릿에 붙일 때: SRC에 mgn·mgnp·mgnfx 경로(토큰) · LAZY_IMG · BR_IMGS.mgn · enterArena 대기 목록에 같이 넣는다"""
import sys, os, json
from PIL import Image
args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = {sys.argv[i][2:]: sys.argv[i + 1] for i in range(1, len(sys.argv) - 1) if sys.argv[i].startswith('--')}
args = [a for a in args if a not in opt.values()]
assert len(args) == 6, __doc__
DOWN = int(opt.get('down', 2)); TOP = float(opt.get('top', 0.9)); C = 256; c = C // DOWN
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'src', 'assets', 'mgn'); os.makedirs(OUT, exist_ok=True); os.makedirs(os.path.join(ROOT, 'build', 'mgn'), exist_ok=True)
ROWS = {   # 시트 번호: [(줄, [(키, 칸 수), …]), …]
  0: [(0, [('rise', 6)]), (1, [('idle', 6)]), (2, [('cast', 6)]), (3, [('lash', 6)])],
  1: [(0, [('spore', 6)]), (1, [('hit', 3), ('eject', 3)]), (2, [('stagger', 4)])],
  2: [(0, [('up', 6)]), (1, [('fidle', 6)]), (2, [('suck', 6)]), (3, [('burst', 6)])],
  3: [(0, [('flash', 6)]), (1, [('fhit', 3), ('fstag', 3)]), (2, [('death', 6)]), (3, [('death', 2)])],
  4: [(0, [('grow', 6)]), (1, [('idle', 3), ('charge', 3)]), (2, [('break', 5), ('stump', 1)]), (3, [('sgrow', 4), ('sidle', 2)])],
  5: [(0, [('pod', 6)]), (1, [('boom', 6)]), (2, [('spike', 6)]), (3, [('root', 6)])],
}
FULL = {'up', 'fidle', 'suck', 'burst', 'flash', 'fhit', 'fstag', 'death'}
UPPER = {'rise', 'cast', 'lash', 'spore', 'hit', 'eject', 'stagger'}   # + 몸 시트의 idle

def key_green(im):   # 배경 #00FF00 만 투명으로 (초록이 가장 센 픽셀) — 그림 색은 그대로
  im = im.convert('RGBA'); px = im.load(); w, h = im.size
  for y in range(h):
    for x in range(w):
      r, g, b, a = px[x, y]
      if g > 150 and g - max(r, b) > 90: px[x, y] = (0, 0, 0, 0)
  return im

def load(i):
  im = Image.open(args[i]); assert im.size == (C * 6, C * 4), f'{args[i]}: {im.size} (1536×1024 이어야 함)'
  im = key_green(im)
  return im.resize((im.width // DOWN, im.height // DOWN), Image.NEAREST) if DOWN > 1 else im

def anchor(cell, k):   # 칸 안 기준점 (DOWN 배율 적용 뒤)
  if k in FULL: return c // 2, c - 16 // DOWN
  if k in UPPER: return c // 2, c - 24 // DOWN
  if k in ('pod', 'boom'): return c // 2, int(c * 0.7)
  bb = cell.getbbox(); return c // 2, (bb[3] if bb else c)   # 기둥·가시·뿌리: 그림 맨 아래

def atlas(sheets, name, F):
  ims = [load(i) for i in sheets]; W = max(m.width for m in ims); H = sum(m.height for m in ims)
  A = Image.new('RGBA', (W, H)); oy = 0
  for si, m in zip(sheets, ims):
    A.paste(m, (0, oy))
    for row, groups in ROWS[si]:
      col = 0
      for k, n in groups:
        for j in range(n):
          x, y = (col + j) * c, oy + row * c; cell = m.crop((x, y - oy, x + c, y - oy + c))
          if cell.getbbox() is None: continue
          ax, ay = anchor(cell, 'rise' if (name == 'mgn' and k == 'idle') else k)
          F.setdefault(k, []).append([x, y, c, c, ax, ay])
        col += n
    oy += m.height
  A.save(os.path.join(OUT, name + '.webp'), lossless=True); return A

MGNF, MGPF, MGXF = {}, {}, {}
atlas([0, 1, 2, 3], 'mgn', MGNF); P = atlas([4], 'mgnp', MGPF); atlas([5], 'mgnfx', MGXF)
f = MGPF['idle'][0]; bb = P.crop((f[0], f[1], f[0] + f[2], f[1] + f[3])).getbbox()
MGPF['top'] = round((f[5] - bb[1]) * TOP) if bb else 60   # 기둥 맨 아래에서 상반신이 박히는 선까지 (1배 픽셀)
js = 'let MGNF = ' + json.dumps(MGNF, separators=(',', ':')) + ', MGPF = ' + json.dumps(MGPF, separators=(',', ':')) + ', MGXF = ' + json.dumps(MGXF, separators=(',', ':')) + ';'
open(os.path.join(ROOT, 'build', 'mgn', 'mgn_tables.js'), 'w').write(js + '\n')
print('ok', {k: len(v) for k, v in MGNF.items()}, {k: (len(v) if isinstance(v, list) else v) for k, v in MGPF.items()}, {k: len(v) for k, v in MGXF.items()})
