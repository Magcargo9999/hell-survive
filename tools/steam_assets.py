"""스팀 상점 에셋 시안: build/steam/shot_*.png 를 1:1로 잘라 쓰고 로고(title.webp)만 올린다. 결과: build/steam/out/"""
import os, shutil
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(R, 'build', 'steam'); O = os.path.join(S, 'out'); os.makedirs(O, exist_ok=True)
LOGO = Image.open(os.path.join(R, 'src', 'assets', 'title', 'title.webp')).convert('RGBA')
BG = (11, 6, 16)
def shot(n): return Image.open(os.path.join(S, f'shot_{n}.png')).convert('RGBA')
def logo(w): return LOGO.resize((w, round(LOGO.height * w / LOGO.width)), Image.LANCZOS)
def grad(w, h, y0, a0=0, a1=235):
    g = Image.new('RGBA', (w, h), BG + (0,)); px = g.load()
    for y in range(h):
        a = 0 if y < y0 else int(a0 + (a1 - a0) * (y - y0) / max(1, h - y0 - 1))
        for x in range(w): px[x, y] = BG + (a,)
    return g
def crop(im, x, y, w, h): return im.crop((x, y, x + w, y + h))
def paste_logo(base, w, cx, y):
    l = logo(w); base.alpha_composite(l, (cx - l.width // 2, y)); return base
def save(im, name): im.convert('RGB').save(os.path.join(O, name), 'PNG')
W = shot('wolf'); B = shot('boss')
# 헤더 920x430 · 라이브러리 헤더 920x430
h = crop(W, 500, 280, 920, 430); h.alpha_composite(grad(920, 430, 150, 0, 215)); paste_logo(h, 600, 460, 215); save(h, 'header_920x430.png'); save(h, 'library_header_920x430.png')
# 작은 캡슐 462x174 (로고는 왼쪽 위에 두지 않음)
s = crop(W, 750, 400, 462, 174); s.alpha_composite(grad(462, 174, 20, 60, 215)); paste_logo(s, 330, 231, 40); save(s, 'small_462x174.png')
# 메인 캡슐 1232x706
m = crop(W, 344, 190, 1232, 706); m.alpha_composite(grad(1232, 706, 300, 0, 220)); paste_logo(m, 820, 616, 440); save(m, 'main_1232x706.png')
# 세로 캡슐 748x896 / 라이브러리 캡슐 600x900 : 위는 게임 화면, 아래는 로고 칸
def vert(w, h, name, lw):
    top = h - 330; im = Image.new('RGBA', (w, h), BG + (255,)); c = crop(W, 960 - w // 2, 330, w, top); im.alpha_composite(c, (0, 0))
    im.alpha_composite(grad(w, h, top - 190, 0, 255)); paste_logo(im, lw, w // 2, top + 20); save(im, name)
vert(748, 896, 'vertical_748x896.png', 640); vert(600, 900, 'library_capsule_600x900.png', 520)
# 라이브러리 히어로 3840x1240: 1920x620 조각을 정수 2배(nearest). 글자 없음
hero = crop(W, 0, 190, 1920, 620).resize((3840, 1240), Image.NEAREST); save(hero, 'library_hero_3840x1240.png')
# 라이브러리 로고 1280x720 투명 (제목만)
lg = Image.new('RGBA', (1280, 720), (0, 0, 0, 0)); l = logo(1280); lg.alpha_composite(l, (0, (720 - l.height) // 2)); lg.save(os.path.join(O, 'library_logo_1280x720.png'))
# 스크린샷 1920x1080
sd = os.path.join(O, 'screenshots'); os.makedirs(sd, exist_ok=True)
for n in ('wolf', 'snail', 'boss', 'start'):
    p = os.path.join(S, f'shot_{n}.png')
    if os.path.exists(p): shutil.copy(p, os.path.join(sd, f'screenshot_{n}_1920x1080.png'))
for f in sorted(os.listdir(O)):
    p = os.path.join(O, f)
    if os.path.isfile(p): print(f, Image.open(p).size)
