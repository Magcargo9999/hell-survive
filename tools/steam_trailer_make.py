"""트레일러 조립: 캡처 프레임(a·b) + 도트 자막 + 엔딩 카드 → build/steam/trailer/out/*.jpg → ffmpeg → build/steam/trailer_1080p.mp4 (30fps, 소리 없음).
자막·로고는 갈무리(Galmuri11) 11px 글꼴을 정수 배율 nearest로 키운 것. 게임 화면은 건드리지 않고 페이드·어둡게만 한다."""
import os, sys, shutil, subprocess
from PIL import Image, ImageFont, ImageDraw, ImageFilter, ImageStat
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import steam_logo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, 'build', 'steam'); T = os.path.join(S, 'trailer'); O = os.path.join(T, 'out')
F = ImageFont.truetype(os.path.join(S, 'logo', 'Galmuri11-Bold.ttf'), 11)
CREAM = (243, 214, 178); INK = (16, 0, 16)
def pix_text(txt, K, col=CREAM):
    w = int(F.getlength(txt)) + 8; im = Image.new('L', (w, 20), 0); ImageDraw.Draw(im).text((4, 3), txt, font=F, fill=255)
    a = im.point(lambda v: 255 if v > 110 else 0); box = a.getbbox(); a = a.crop(box)
    pad = 2; big = Image.new('L', (a.width + pad * 2, a.height + pad * 2), 0); big.paste(a, (pad, pad))
    ol = big.filter(ImageFilter.MaxFilter(3)).point(lambda v: 255 if v > 0 else 0)
    out = Image.new('RGBA', big.size, (0, 0, 0, 0)); out.paste(Image.new('RGBA', big.size, INK + (255,)), mask=ol); out.paste(Image.new('RGBA', big.size, col + (255,)), mask=big)
    return out.resize((out.width * K, out.height * K), Image.NEAREST)
def fade(im, a):  # 알파만 곱한다
    im = im.copy(); al = im.getchannel('A').point(lambda v: int(v * a)); im.putalpha(al); return im
def cap(frame, img, a, y=830):
    frame.alpha_composite(fade(img, a), ((1920 - img.width) // 2, y))
def ramp(i, a, b, f=8):  # a~b 구간 안에서 앞뒤 f프레임 페이드
    if i < a or i > b: return 0
    return min(1, (i - a) / f, (b - i) / f)
# ---- 프레임 목록 ----
a_all = list(range(1000)); b_all = list(range(450))
def dark_spans(seg, n):
    v = [ImageStat.Stat(Image.open(os.path.join(T, seg, f'{i:05d}.jpg')).convert('L').resize((48, 27))).mean[0] for i in range(n)]
    sp = []; s = None
    for i, x in enumerate(v):
        if x < 22 and s is None: s = i
        if x >= 22 and s is not None: sp.append((s, i - 1)); s = None
    return sp
sp = dark_spans('a', 1000); print('카드·갈림길 구간', sp)
drop = set()
for (s, e) in sp[1:3]: drop |= set(range(s - 1, e + 4))     # 첫 카드는 남기고 둘째·셋째 카드 화면은 뺀다
a_keep = [i for i in a_all if i not in drop]
print('a', len(a_keep), 'b', len(b_all))
shutil.rmtree(O, ignore_errors=True); os.makedirs(O)
CAP1 = pix_text('YOU ARE THE PREY.', 6); CAP2 = pix_text('EAT.  EVOLVE.', 6); CAP3 = pix_text('DEVOUR THE DEMON LORDS.', 6)
n = 0; seq = []
for k, src in enumerate(a_keep): seq.append(('a', src, k))
for k, src in enumerate(b_all): seq.append(('b', src, k))
def load(seg, i): return Image.open(os.path.join(T, seg, f'{i:05d}.jpg')).convert('RGBA')
na = len(a_keep)
# a의 자막 위치 (원본 프레임 번호로 지정 → 출력 번호로 변환)
pos = {src: k for k, src in enumerate(a_keep)}
def near(src):
    return pos[min(pos, key=lambda x: abs(x - src))]
c1 = (near(10), near(110)); c2 = (near(470), near(610))
for seg, src, k in seq:
    fr = load(seg, src)
    if seg == 'a':
        if ramp(k, *c1) : cap(fr, CAP1, ramp(k, *c1))
        if ramp(k, *c2) : cap(fr, CAP2, ramp(k, *c2))
        if k > na - 10:   # 구간 끝 검정 페이드 아웃
            fr = Image.blend(fr, Image.new('RGBA', fr.size, (0, 0, 0, 255)), (k - (na - 10)) / 10)
    else:
        if k < 10: fr = Image.blend(Image.new('RGBA', fr.size, (0, 0, 0, 255)), fr, k / 10)
        if ramp(k, 20, 170): cap(fr, CAP3, ramp(k, 20, 170))
    fr.convert('RGB').save(os.path.join(O, f'{n:05d}.jpg'), quality=95); n += 1
# ---- 엔딩 카드 (마지막 장면을 어둡게 눌러 놓고 로고·위시리스트) ----
bg = Image.open(os.path.join(S, 'ka_arena250.png')).convert('RGBA')
dark = Image.new('RGBA', bg.size, (11, 6, 16, 190)); card = bg.copy(); card.alpha_composite(dark)
lg = steam_logo.make(6, 12); card.alpha_composite(lg, ((1920 - lg.width) // 2, 300))
wl = pix_text('WISHLIST NOW ON STEAM', 6); card.alpha_composite(wl, ((1920 - wl.width) // 2, 300 + lg.height + 90))
last = load('b', 449)
for k in range(180):
    if k < 24: fr = Image.blend(last, card, k / 24)
    elif k > 168: fr = Image.blend(card, Image.new('RGBA', card.size, (0, 0, 0, 255)), (k - 168) / 11)
    else: fr = card
    fr.convert('RGB').save(os.path.join(O, f'{n:05d}.jpg'), quality=95); n += 1
print('총 프레임', n, '길이', round(n / 30, 1), '초')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(O, '%05d.jpg'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(S, 'trailer_1080p.mp4')], check=True)
print(os.path.getsize(os.path.join(S, 'trailer_1080p.mp4')) // 1024, 'KB')
