"""스팀 상점 에셋 2차: 마왕방(타락천사) 대치 장면 + 영문 도트 로고. 게임 화면은 1:1 또는 정수 2배 nearest로만 쓴다. 결과 build/steam/out2/"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import steam_logo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, 'build', 'steam'); O = os.path.join(S, 'out2'); os.makedirs(O, exist_ok=True)
INK = (11, 6, 16)
def ka(n): return Image.open(os.path.join(S, f'ka_{n}.png')).convert('RGBA')
def crop(im, x, y, w, h): return im.crop((x, y, x + w, y + h))
def shade(w, h, y0, y1, a1=235, a0=0, x0=None, x1=None):
    g = Image.new('RGBA', (w, h), INK + (0,)); px = g.load()
    for y in range(h):
        t = 0 if y <= y0 else 1 if y >= y1 else (y - y0) / (y1 - y0)
        for x in range(w): px[x, y] = INK + (int(a0 + (a1 - a0) * t),)
    return g
def side(w, h, x_end, a=205):   # 왼쪽 로고 칸을 어둡게 (오른쪽으로 갈수록 투명)
    g = Image.new('RGBA', (w, h), INK + (0,)); px = g.load()
    for x in range(w):
        t = 1 - min(1, x / x_end); 
        for y in range(h): px[x, y] = INK + (int(a * t),)
    return g
def put(base, lg, x, y): base.alpha_composite(lg, (x, y)); return base
def vign(im, a=120):
    w, h = im.size; v = Image.new('RGBA', (w, h), INK + (0,)); px = v.load()
    for y in range(h):
        for x in range(w):
            dx = abs(x - w / 2) / (w / 2); dy = abs(y - h / 2) / (h / 2); t = max(0, max(dx, dy) - 0.55) / 0.45
            px[x, y] = INK + (int(a * t * t),)
    im.alpha_composite(v); return im
def save(im, name): im.convert('RGB').save(os.path.join(O, name), 'PNG')
A190, A250 = ka('arena190'), ka('arena250')
# 헤더 920x430 (왼쪽 로고, 오른쪽 마왕 대치)
h = crop(A190, 320, 150, 920, 430); h.alpha_composite(side(920, 430, 470, 215)); vign(h, 90)
lg = steam_logo.make(3, 5); put(h, lg, 38, (430 - lg.height) // 2); save(h, 'header_920x430.png'); save(h, 'library_header_920x430.png')
# 작은 캡슐 462x174 (로고가 거의 가득) — 어둡게 가린 마왕방 위에 로고
s = crop(A190, 760, 250, 462, 174); s.alpha_composite(shade(462, 174, 0, 1, 170, 170)); lg = steam_logo.make(3, 5); put(s, lg, (462 - lg.width) // 2, (174 - lg.height) // 2); save(s, 'small_462x174.png')
# 메인 캡슐 1232x706 : 위 마왕, 가운데 늑대, 아래 로고
m = crop(A250, 344, 110, 1232, 706); m.alpha_composite(shade(1232, 706, 430, 640, 235)); vign(m, 80)
lg = steam_logo.make(4, 7); put(m, lg, (1232 - lg.width) // 2, 706 - lg.height - 30); save(m, 'main_1232x706.png')
# 세로 캡슐 748x896 / 라이브러리 캡슐 600x900
def vert(w, h, name, k1, k2, x0):
    im = crop(A250, x0, 40, w, h); im.alpha_composite(shade(w, h, int(h * 0.60), int(h * 0.80), 240)); vign(im, 70)
    lg = steam_logo.make(k1, k2); put(im, lg, (w - lg.width) // 2, h - lg.height - 36); save(im, name)
vert(748, 896, 'vertical_748x896.png', 3, 6, 586); vert(600, 900, 'library_capsule_600x900.png', 3, 5, 660)
# 라이브러리 히어로 3840x1240 (글자 없음, 정수 2배)
save(crop(A250, 0, 20, 1920, 620).resize((3840, 1240), Image.NEAREST), 'library_hero_3840x1240.png')
# 라이브러리 로고 1280x720 투명
lg = steam_logo.make(8, 16); c = Image.new('RGBA', (1280, 720), (0, 0, 0, 0)); c.alpha_composite(lg, ((1280 - lg.width) // 2, (720 - lg.height) // 2)); c.save(os.path.join(O, 'library_logo_1280x720.png'))
# 확인용: 작은 캡슐 120x45 / 184x69 축소 보기
sm = Image.open(os.path.join(O, 'small_462x174.png')); sm.resize((184, 69), Image.LANCZOS).save(os.path.join(S, 'small_184.png')); sm.resize((120, 45), Image.LANCZOS).save(os.path.join(S, 'small_120.png'))
for f in sorted(os.listdir(O)): print(f, Image.open(os.path.join(O, f)).size)
