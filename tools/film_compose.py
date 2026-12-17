"""만균의 어머니 전·후 비교 세로 영상 (1080×1920, 30fps)
사용: python3 tools/film_compose.py <코드 그림 프레임 폴더> <도트 프레임 폴더 | -> <출력 mp4>"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
A, B, OUTF = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, 'build', 'film', 'galmuri.ttf')
TMP = os.path.join(ROOT, 'build', 'film', 'comp'); os.makedirs(TMP, exist_ok=True)
for f in os.listdir(TMP): os.remove(os.path.join(TMP, f))
W, H, FPS = 1080, 1920, 30
PW, PH = 1080, 820            # 패널 크기
CROP = (150, 192, 1350, 1103)   # 캔버스(1500×1200)에서 자를 곳 → 1200×911
P1, P2 = 216, 1052
BG = (18, 10, 20)
F = lambda s: ImageFont.truetype(FONT, s)
# 15초 안: 원본 대본에서 구간만 잘라 잇는다 (원본 초 시작, 끝, 자막)
SEG = [(0.2, 2.0, '마왕 등장'), (2.3, 4.7, '신경 맥동 — 실을 타고 흐르는 빛'), (5.0, 6.6, '세포 발화 — 칸 안쪽이 터진다'),
       (6.9, 8.9, '올라탄 기둥을 부수면 튕겨 나온다'), (9.6, 11.6, '체력 40% — 어머니가 떠오른다'), (12.0, 14.6, '흡입 · 방출 — 통로로 피해라')]
MAP = [(int(round(a * 30)) + k, c) for a, b, c in SEG for k in range(int(round((b - a) * 30)))]
n = len([f for f in os.listdir(A) if f.endswith('.jpg')])

def text_c(d, y, s, f, fill, x=W // 2):
  w = d.textlength(s, font=f); d.text((x - w / 2, y), s, font=f, fill=fill)

def chip(d, x, y, s, f, fg, bg):
  w = d.textlength(s, font=f); d.rectangle([x, y, x + w + 28, y + f.size + 18], fill=bg); d.text((x + 14, y + 8), s, font=f, fill=fg)

def panel(path):
  im = Image.open(path).crop(CROP).resize((PW, PH), Image.LANCZOS); return im

def frame(j, a=1.0):
  i, cap = MAP[j]; im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
  text_c(d, 22, '지하 10층 · 2지옥 최종 마왕', F(32), (197, 178, 218))
  text_c(d, 66, '만균의 어머니', F(64), (234, 229, 242))
  pa = panel(os.path.join(A, f'f{i:04d}.jpg')); im.paste(pa, (0, P1))
  pb_path = os.path.join(B, f'f{i:04d}.jpg') if B != '-' else None
  if pb_path and os.path.exists(pb_path): im.paste(panel(pb_path), (0, P2))
  else: d.rectangle([0, P2, W, P2 + PH], fill=(30, 20, 34)); text_c(d, P2 + PH // 2 - 30, '도트 촬영 대기', F(48), (120, 100, 130))
  chip(d, 24, P1 + 22, '전 · 코드로 그린 임시', F(32), (234, 229, 242), (42, 30, 61))
  chip(d, 24, P2 + 22, '후 · 구체화', F(32), (24, 12, 20), (255, 94, 69))
  # 패턴 이름: 두 패널 사이 띠
  d.rectangle([0, P1 + PH, W, P2], fill=BG)
  cf = F(36); w = d.textlength(cap, font=cf); d.rectangle([W / 2 - w / 2 - 26, 158, W / 2 + w / 2 + 26, 158 + 50], fill=(255, 94, 69)); text_c(d, 164, cap, cf, (24, 12, 20))
  text_c(d, P2 + PH + 12, '먹이에서 마왕까지', F(30), (150, 130, 160))
  return im

def end_card(k):   # 마지막 1.2초
  im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
  last = Image.open(os.path.join(B if B != '-' else A, f'f{MAP[-1][0]:04d}.jpg')).crop(CROP).resize((PW, PH), Image.LANCZOS)
  im.paste(Image.blend(Image.new('RGB', last.size, BG), last, 0.35), (0, (H - PH) // 2))
  text_c(d, 700, '지하 10층', F(44), (197, 178, 218))
  text_c(d, 770, '만균의 어머니', F(96), (234, 229, 242))
  text_c(d, 900, '기둥을 끊고 어머니를 끌어내려라', F(40), (255, 140, 110))
  text_c(d, 1150, '먹이에서 마왕까지', F(44), (197, 178, 218))
  if k < 6: im = Image.blend(frame(len(MAP) - 1), im, k / 6)
  return im

idx = 0
for i in range(len(MAP)):
  im = frame(i)
  if i < 6: im = Image.blend(Image.new('RGB', (W, H), BG), im, i / 6)
  im.save(os.path.join(TMP, f'c{idx:04d}.jpg'), quality=92); idx += 1
for k in range(36):
  end_card(k).save(os.path.join(TMP, f'c{idx:04d}.jpg'), quality=92); idx += 1
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(TMP, 'c%04d.jpg'),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUTF], check=True)
print('ok', idx, 'frames', OUTF)
