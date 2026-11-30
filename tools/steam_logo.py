"""영문 로고 'FROM PREY TO DEMON LORD' — 갈무리 11 Bold를 네이티브 크기로 그린 뒤 정수 배율 nearest로 키운다. 결과 build/steam/logo/logo_en.png (투명)"""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'build', 'steam', 'logo')
F = ImageFont.truetype(os.path.join(D, 'Galmuri11-Bold.ttf'), 11)
CREAM = (243, 214, 178, 255); RED = (214, 38, 48, 255); INK = (16, 0, 16, 255); SH = (60, 8, 20, 255)
def line(txt, fill, out=1):
    w = int(F.getlength(txt)) + out * 2 + 2; h = 11 + out * 2 + 2
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((out + 1, out + 2), txt, font=F, fill=SH, stroke_width=out, stroke_fill=SH)   # 아래로 1칸 밀린 그림자
    d.text((out + 1, out + 1), txt, font=F, fill=fill, stroke_width=out, stroke_fill=INK)
    im = im.point(lambda v: 255 if v > 127 else 0, 'A') if False else im
    return im
def hard(im):   # 글자 가장자리 반투명을 없애 도트처럼 딱 떨어지게
    r, g, b, a = im.split(); a = a.point(lambda v: 255 if v > 110 else 0); return Image.merge('RGBA', (r, g, b, a))
top = hard(line('FROM PREY TO', CREAM)); big = hard(line('DEMON LORD', RED, 2)); 
# 큰 줄은 크림색 안쪽 선 한 겹 더 (빨강 글자가 어두운 배경에서 읽히게)
def big_rim():
    w = int(F.getlength('DEMON LORD')) + 8; h = 11 + 8
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((4, 5), 'DEMON LORD', font=F, fill=SH, stroke_width=2, stroke_fill=SH)
    d.text((4, 4), 'DEMON LORD', font=F, fill=INK, stroke_width=2, stroke_fill=INK)
    d.text((4, 4), 'DEMON LORD', font=F, fill=CREAM, stroke_width=1, stroke_fill=CREAM)
    d.text((4, 4), 'DEMON LORD', font=F, fill=RED, stroke_width=0)
    return hard(im)
big = big_rim()
def make(K1=4, K2=8):
    a = top.resize((top.width * K1, top.height * K1), Image.NEAREST); b = big.resize((big.width * K2, big.height * K2), Image.NEAREST)
    W = max(a.width, b.width); ov = max(2, K1 * 3)
    H = a.height + b.height - ov
    lg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lg.alpha_composite(a, ((W - a.width) // 2, 0)); lg.alpha_composite(b, ((W - b.width) // 2, a.height - ov))
    return lg
if __name__ == '__main__':
    lg = make(); lg.save(os.path.join(D, 'logo_en.png')); print('logo', lg.size)
