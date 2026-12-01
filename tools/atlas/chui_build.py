"""v10.72 챌린지 입장 창 도트 UI 조각 (코드로 찍은 도트 — 받은 시트가 아니라 새로 만든 것).
시작 화면 UI(카드·막대·버튼)와 같은 뼈색 · 검붉은 팔레트. 모두 1배 도트이고 게임은 ×2 nearest로만 늘린다.
출력 src/assets/ui/ : chwin(창 틀 9분할) · chpnl / chpnlg / chpnlr(칸 틀 9분할 — 기본 · 금 · 붉음) · chgau(게이지 틀 3분할) · chfill / chfillg(게이지 채움) · chtex(바닥 무늬)
미리보기 build/chui_prev.png.   사용: python3 tools/atlas/chui_build.py"""
import os
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(R, 'src', 'assets', 'ui')
def H(s): s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
K, K2 = H('0b0506'), H('1c0d0f')
LO, HI, MID, MID2, SH = H('7a6048'), H('f3e4c2'), H('dec79c'), H('cdb48a'), H('6a5240')
RED, DRED, GEM, GEMH, GEMD = H('5c1824'), H('34101a'), H('d6262f'), H('ff8a7a'), H('7a101e')
GOLD, GOLDH, GOLDD = H('e8b850'), H('fff0a0'), H('966022')
T = (0, 0, 0, 0)
FILL = H('1c1215')   # 창 바탕(띠 안쪽) — 9분할의 가운데·가장자리 빈 줄까지 불투명하게 채워 CSS 배경이 필요 없다

# 창 틀 띠 단면: 바깥 → 안 (9줄)
BAND = [K, LO, HI, MID, MID2, SH, K2, RED, DRED]
BW = len(BAND)

def new(w, h, c=T): return Image.new('RGBA', (w, h), c)
def flipx(im): return im.transpose(Image.FLIP_LEFT_RIGHT)
def flipy(im): return im.transpose(Image.FLIP_TOP_BOTTOM)

GEM7 = ["...K...", "..KGK..", ".KGHGK.", "KGGGGGK", ".KdGdK.", "..KdK..", "...K..."]
def stamp_gem(im, cx, cy, big=True):
    pal = {'K': K, 'G': GEM, 'H': GEMH, 'd': GEMD}
    for y, row in enumerate(GEM7):
        for x, c in enumerate(row):
            if c != '.': im.putpixel((cx - 3 + x, cy - 3 + y), pal[c])
RIV = ["KK.", "KGK", ".KK"]
def stamp_rivet(im, x, y):
    im.putpixel((x, y), GOLDH); im.putpixel((x + 1, y), GOLD); im.putpixel((x, y + 1), GOLD); im.putpixel((x + 1, y + 1), GOLDD)

GEM5 = ["..g..", ".gGG.", "gGGGd", ".GGd.", "..d.."]
def corner_tl(n=20):
    """왼쪽 위 모서리 20×20 — 띠가 14×14 뼈 마디로 두꺼워지고, 마디 안에 붉은 보석 · 안쪽 모서리를 붉은 줄이 감싼다"""
    im = new(n, n, FILL)
    for i, c in enumerate(BAND):
        for x in range(n): im.putpixel((x, i), c)
        for y in range(n): im.putpixel((i, y), c)
    S = 14
    for y in range(S):
        for x in range(S): im.putpixel((x, y), MID)
    # 위·왼 하이라이트 (띠와 같은 단면)
    for i in range(S):
        im.putpixel((i, 0), K); im.putpixel((0, i), K)
        im.putpixel((i, 1), LO); im.putpixel((1, i), LO)
        im.putpixel((i, 2), HI); im.putpixel((2, i), HI)
    # 아래·오른 가장자리(띠 밖에 나온 부분): 밝은 줄 → 그림자 → 윤곽
    for i in range(9, S):
        for (x, y) in ((11, i), (i, 11)): im.putpixel((x, y), LO)
        for (x, y) in ((12, i), (i, 12)): im.putpixel((x, y), SH)
        for (x, y) in ((13, i), (i, 13)): im.putpixel((x, y), K2)
    im.putpixel((13, 13), K)
    # 바깥 모서리 깎기
    for (x, y) in ((0, 0), (1, 0), (0, 1)): im.putpixel((x, y), T)
    for (x, y) in ((2, 0), (0, 2), (1, 1)): im.putpixel((x, y), K)
    # 보석 자리 7×7 + 보석 5×5
    for y in range(3, 10):
        for x in range(3, 10): im.putpixel((x, y), K2)
    pal = {'g': GEMH, 'G': GEM, 'd': GEMD}
    for y, row in enumerate(GEM5):
        for x, c in enumerate(row):
            if c != '.': im.putpixel((4 + x, 4 + y), pal[c])
    # 안쪽 모서리를 감싸는 붉은 줄
    for i in range(9, 15):
        im.putpixel((14, i), RED); im.putpixel((i, 14), RED)
    for i in range(9, 16):
        im.putpixel((15, i), DRED); im.putpixel((i, 15), DRED)
    im.putpixel((14, 14), RED); im.putpixel((15, 14), DRED); im.putpixel((14, 15), DRED)
    # 못 (오른쪽 아래 모서리 근처)
    pass
    return im

def band_edge(vertical=False, length=20):
    im = new(length, BW) if not vertical else new(BW, length)
    for i, c in enumerate(BAND):
        for t in range(length):
            im.putpixel((t, i) if not vertical else (i, t), c)
    return im

def make_window():
    n = 60; C = 20
    im = new(n, n, FILL)
    # 위 · 아래 · 왼 · 오른 띠
    top = band_edge(False, n); im.alpha_composite(top, (0, 0)); im.alpha_composite(flipy(top), (0, n - BW))
    left = band_edge(True, n); im.alpha_composite(left, (0, 0)); im.alpha_composite(flipx(left), (n - BW, 0))
    # 안쪽 채움(가운데) — 어두운 바탕은 CSS가 깐다. 9분할 가운데는 투명으로 둔다.
    tl = corner_tl(C)
    im.alpha_composite(tl, (0, 0)); im.alpha_composite(flipx(tl), (n - C, 0))
    im.alpha_composite(flipy(tl), (0, n - C)); im.alpha_composite(flipx(flipy(tl)), (n - C, n - C))
    # 가장자리 칼날 무늬: 위·아래 띠 가운데에 가는 못 자국은 늘어나서 뭉개지므로 넣지 않는다.
    return im

# ---- 칸 틀 (패널) 24×24 · 모서리 7 ----
def make_panel(line, lineh, stud, studh, fill, shade):
    n = 24; C = 5
    im = new(n, n, fill)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, n - 1, n - 1], outline=K)
    d.rectangle([1, 1, n - 2, n - 2], outline=line)
    d.rectangle([2, 2, n - 3, n - 3], outline=shade)
    # 윗줄 · 왼줄에 하이라이트
    for i in range(2, n - 2): im.putpixel((i, 1), lineh); im.putpixel((1, i), lineh)
    # 모서리 깎기
    for (x, y) in ((0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)): im.putpixel((x, y), T)
    for (x, y) in ((1, 1), (n - 2, 1), (1, n - 2), (n - 2, n - 2)): im.putpixel((x, y), K)
    # 왼위 · 오른아래 못
    for (ox, oy) in ((3, 3), (n - 5, n - 5)):
        im.putpixel((ox, oy), studh); im.putpixel((ox + 1, oy), stud); im.putpixel((ox, oy + 1), stud); im.putpixel((ox + 1, oy + 1), K)
    return im

# ---- 게이지 틀 3분할 24×10 (양끝 6) ----
def make_gauge():
    w, h = 24, 10
    im = new(w, h, K2)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=K)
    d.rectangle([1, 1, w - 2, h - 2], outline=LO)
    for i in range(1, w - 1): im.putpixel((i, 1), HI)
    for i in range(1, w - 1): im.putpixel((i, h - 2), SH)
    for x in range(2, w - 2):
        for y in range(2, h - 2): im.putpixel((x, y), H('150b0d'))
    for (x, y) in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)): im.putpixel((x, y), T)
    # 양끝 못
    for (x, y) in ((2, 4), (w - 3, 4)): im.putpixel((x, y), GOLD); im.putpixel((x, y + 1), GOLDD)
    return im

def make_fill(top, a, b, c, bot, gap=H('150b0d')):
    """채움 타일 6칸 폭(칸 5 + 틈 1) × 6줄"""
    im = new(6, 6)
    cols = [top, a, a, b, c, bot]
    for y, col in enumerate(cols):
        for x in range(5): im.putpixel((x, y), col)
        im.putpixel((5, y), gap)
    im.putpixel((0, 0), top)
    return im

def make_button(fill, line, lineh, base, shade2):
    """작은 버튼 16×16 · 모서리 4 (9분할). 위는 밝은 줄, 아래는 어두운 두 줄(눌린 맛)"""
    n = 16
    im = new(n, n, fill)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, n - 1, n - 1], outline=K)
    d.rectangle([1, 1, n - 2, n - 2], outline=line)
    for i in range(1, n - 1): im.putpixel((i, 1), lineh); im.putpixel((1, i), lineh)
    for i in range(1, n - 1):
        im.putpixel((i, n - 2), base); im.putpixel((n - 2, i), base)
        im.putpixel((i, n - 3), shade2); im.putpixel((n - 3, i), shade2)
    im.putpixel((1, n - 2), base); im.putpixel((n - 2, 1), base)
    for (x, y) in ((0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)): im.putpixel((x, y), T)
    for (x, y) in ((1, 1), (n - 2, 1), (1, n - 2), (n - 2, n - 2)): im.putpixel((x, y), K)
    return im

def make_tex():
    im = new(8, 8, H('1c1215'))
    for (x, y, c) in ((1, 1, '211619'), (5, 2, '1a1013'), (3, 5, '211619'), (7, 6, '1a1013'), (6, 0, '221719'), (0, 4, '1a1013')):
        im.putpixel((x, y), H(c))
    return im

def nine(src, sl, w, h, k=2):
    """미리보기용 9분할 (정수 배율)"""
    sw, sh_ = src.size; out = new(w, h)
    tw, th = w // k, h // k; base = new(tw, th)
    def cp(box, to): base.paste(src.crop(box), to)
    L = sl
    cp((0, 0, L, L), (0, 0)); cp((sw - L, 0, sw, L), (tw - L, 0)); cp((0, sh_ - L, L, sh_), (0, th - L)); cp((sw - L, sh_ - L, sw, sh_), (tw - L, th - L))
    for x in range(L, tw - L): base.paste(src.crop((L, 0, L + 1, L)), (x, 0)); base.paste(src.crop((L, sh_ - L, L + 1, sh_)), (x, th - L))
    for y in range(L, th - L): base.paste(src.crop((0, L, L, L + 1)), (0, y)); base.paste(src.crop((sw - L, L, sw, L + 1)), (tw - L, y))
    return base.resize((w, h), Image.NEAREST)

def main():
    os.makedirs(OUT, exist_ok=True)
    files = {
        'chwin': make_window(),
        'chpnl': make_panel(H('7a604a'), H('b89a74'), GEM, GEMH, H('261719'), H('3a2a26')),
        'chpnlg': make_panel(H('b8883a'), H('f0cc7a'), GOLD, GOLDH, H('2e2012'), H('5a4020')),
        'chpnlr': make_panel(H('8a2a34'), H('d8606a'), GEM, GEMH, H('2a1115'), H('4a1a22')),
        'chgau': make_gauge(),
        'chfill': make_fill(H('ff9a7a'), H('d8483a'), H('b0342c'), H('8a2428'), H('5a1620')),
        'chfillg': make_fill(H('fff0a0'), H('f0c050'), H('d89a30'), H('a8701e'), H('6a4414')),
        'chtex': make_tex(),
        'chbtn': make_button(H('2c1c1e'), H('8a6e52'), H('cdb48a'), H('5a4430'), H('20131a')),
        'chbtnr': make_button(H('6a2230'), H('c8884a'), H('f0c88a'), H('7a4a28'), H('4a1620')),
    }
    for n, im in files.items(): im.save(os.path.join(OUT, n + '.png'))
    # 미리보기
    bg = new(900, 560, H('0e0709'))
    bg.alpha_composite(nine(files['chwin'], 20, 520, 340), (10, 10))
    bg.alpha_composite(nine(files['chpnl'], 5, 200, 100), (550, 10)); bg.alpha_composite(nine(files['chpnlg'], 5, 200, 100), (550, 120)); bg.alpha_composite(nine(files['chpnlr'], 5, 200, 100), (550, 230))
    g = nine(files['chgau'], 6, 300, 20, 2); bg.alpha_composite(g, (550, 350))
    bg.alpha_composite(files['chfill'].resize((12, 12), Image.NEAREST), (560, 400))
    bg.alpha_composite(files['chfillg'].resize((12, 12), Image.NEAREST), (600, 400))
    os.makedirs(os.path.join(R, 'build'), exist_ok=True)
    bg.save(os.path.join(R, 'build', 'chui_prev.png')); print('ok', list(files))
if __name__ == '__main__': main()
