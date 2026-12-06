"""v10.86 pixelfx 시트의 진한 선에 1px 어두운 테두리를 구워 넣는다 (밝은 바닥 위에서도 보이게 · 실행 중 비용 0).
사용: python3 tools/pfx/outline.py src/assets/pfx/pfxl.webp [불투명도 0~1]"""
import sys, numpy as np
from PIL import Image
p = sys.argv[1]; K = float(sys.argv[2]) if len(sys.argv) > 2 else 0.7
a = np.array(Image.open(p).convert('RGBA')).astype(np.float32)
m = a[..., 3] > 150
d = m.copy(); d[1:] |= m[:-1]; d[:-1] |= m[1:]; d[:, 1:] |= m[:, :-1]; d[:, :-1] |= m[:, 1:]
ring = d & ~m
al = a[..., 3] / 255; ka = K
na = ka + al * (1 - ka)   # 검정(ka) 위에 원래 색을 얹은 것
for c in range(3): a[..., c] = np.where(ring, a[..., c] * al / np.maximum(na, 1e-6), a[..., c])
a[..., 3] = np.where(ring, na * 255, a[..., 3])
Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA').save(p, lossless=True, quality=100, method=6)
print('outline', int(ring.sum()))
