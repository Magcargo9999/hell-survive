"""v10.95 소리 만들기 도구: 원본 샘플 겹치기 + 직접 합성 (numpy)

- 원본은 src/assets/sfx/src (Kenney·artisticdude) 와 src/assets/sfx/src/oga (OpenGameArt CC0 묶음에서 쓴 것만 옮긴 것)
- 모든 소리는 모노 SR(32kHz) float32 배열
"""
import os, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 32000
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'src', 'assets', 'sfx', 'src')
_cache = {}
rng = np.random.default_rng(7)


def path(name):
    p = os.path.join(SRC, name)
    if os.path.exists(p): return p
    for p in (os.path.join(SRC, 'oga', name), os.path.join(SRC, 'oga', name + '.ogg')):
        if os.path.exists(p): return p
    raise FileNotFoundError(name)


def raw(name):
    if name not in _cache:
        b = subprocess.run(['ffmpeg', '-v', 'error', '-i', path(name), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                           capture_output=True, check=True).stdout
        _cache[name] = np.frombuffer(b, np.float32).copy()
    return _cache[name]


def events(a, thr=0.12, gap=0.12, minlen=0.05):
    """소리 덩어리 (시작, 끝) 초 목록 — 긴 파일에서 n번째 소리를 꺼낼 때"""
    hop = 256; n = len(a) // hop
    e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(n)]) if n else np.zeros(0)
    if not len(e): return []
    on = e > thr * e.max(); out = []; i = 0
    while i < n:
        if on[i]:
            j = i
            while j < n and (on[j] or (j + int(gap * SR / hop) < n and on[j:j + int(gap * SR / hop)].any())): j += 1
            if (j - i) * hop / SR >= minlen: out.append((i * hop / SR, j * hop / SR))
            i = j
        else: i += 1
    return out


def S(name, st=0.0, dur=None, ev=None, gain=1.0, rate=1.0, at=0.0, hp=None, lp=None, rev=False, fi=0.0, fo=0.04, trim=True):
    """원본 조각: st/dur 초, ev=n이면 n번째 소리 덩어리, rate=재생 속도(음높이도 같이), at=놓는 시각"""
    a = raw(name)
    if ev is not None:
        es = events(a); s0, s1 = es[min(ev, len(es) - 1)]; st = s0 + st
        if dur is None: dur = s1 - s0
    a = a[int(st * SR):]
    if trim and ev is None and st == 0:
        k = np.argmax(np.abs(a) > 0.01 * (np.abs(a).max() or 1)); a = a[max(0, k - 32):]
    if dur is not None: a = a[:int(dur * SR)]
    a = a.copy()
    if rev:
        a = a[::-1].copy(); k = np.argmax(np.abs(a) > 0.01 * (np.abs(a).max() or 1)); a = a[k:]
    if rate != 1.0: a = resample(a, rate)
    a = filt(a, hp, lp)
    return place(env(a, fi, fo) * gain, at)


def resample(a, rate):
    n = int(len(a) / rate)
    if n < 2: return a
    return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)


def filt(a, hp=None, lp=None, bp=None, order=2):
    if hp: a = sosfilt(butter(order, hp, 'hp', fs=SR, output='sos'), a)
    if lp: a = sosfilt(butter(order, min(lp, SR / 2 - 100), 'lp', fs=SR, output='sos'), a)
    if bp: a = sosfilt(butter(order, [bp[0], min(bp[1], SR / 2 - 100)], 'bp', fs=SR, output='sos'), a)
    return a.astype(np.float32)


def env(a, fi=0.0, fo=0.04):
    a = a.copy(); n = len(a)
    if fi > 0: k = min(n, int(fi * SR)); a[:k] *= np.linspace(0, 1, k)
    if fo > 0: k = min(n, int(fo * SR)); a[n - k:] *= np.linspace(1, 0, k)
    return a


def place(a, at):
    return np.concatenate([np.zeros(int(at * SR), np.float32), a]) if at > 0 else a


def mix(*ls):
    ls = [l for l in ls if l is not None and len(l)]
    n = max(len(l) for l in ls); out = np.zeros(n, np.float32)
    for l in ls: out[:len(l)] += l
    return out


def t_(dur): return np.arange(int(dur * SR)) / SR


def adsr(n, a=0.005, d=0.3, curve=4.0):
    """빠른 공격 + 지수 감쇠 (d = 1/e 시간)"""
    t = np.arange(n) / SR
    e = np.exp(-t / max(d, 1e-3))
    k = max(1, int(a * SR)); e[:k] *= np.linspace(0, 1, k)
    return e.astype(np.float32)


def noise(dur):
    return rng.standard_normal(int(dur * SR)).astype(np.float32)


def sweep_bp(x, f0, f1, q=1.5):
    """주파수가 f0→f1로 움직이는 띠 통과 (짧은 블록마다 필터 계수 바꿈)"""
    out = np.zeros_like(x); blk = 256; zi = None
    from scipy.signal import sosfilt_zi
    for i in range(0, len(x), blk):
        p = i / max(1, len(x) - 1); f = f0 * (f1 / f0) ** p if f0 > 0 and f1 > 0 else f0 + (f1 - f0) * p
        lo, hi = max(40, f / (1 + 0.5 / q)), min(SR / 2 - 200, f * (1 + 0.5 / q))
        sos = butter(2, [lo, hi], 'bp', fs=SR, output='sos')
        if zi is None: zi = sosfilt_zi(sos) * 0
        out[i:i + blk], zi = sosfilt(sos, x[i:i + blk], zi=zi)
    return out


# ---------- 합성 ----------
def whoosh(dur=0.5, f0=400, f1=2500, q=1.2, peak=0.5, gain=1.0, at=0.0):
    """바람 가르는 소리: 띠 통과 잡음 + 종 모양 음량"""
    n = int(dur * SR); x = sweep_bp(noise(dur), f0, f1, q)
    t = np.linspace(0, 1, n); e = np.where(t < peak, (t / peak) ** 2, ((1 - t) / (1 - peak)) ** 1.5)
    return place(norm(x * e, 0.9) * gain, at)


def shing(f=2200, dur=1.2, gain=1.0, at=0.0, bright=1.0, det=0.004):
    """금속 칼날 울림: 비조화 배음 + 살짝 어긋난 쌍(맥놀이)"""
    t = t_(dur); out = np.zeros_like(t, dtype=np.float32)
    for r, a, d in [(1, 1, 0.55), (2.76, 0.55 * bright, 0.32), (5.4, 0.35 * bright, 0.18), (8.93, 0.2 * bright, 0.1), (13.3, 0.1 * bright, 0.06)]:
        for dd in (0, det):
            out += (a * np.sin(2 * np.pi * f * r * (1 + dd) * t) * np.exp(-t / (d * dur))).astype(np.float32)
    k = int(0.002 * SR); out[:k] *= np.linspace(0, 1, k)
    return place(norm(out, 0.9) * gain, at)


def bell(f=220, dur=3.0, gain=1.0, at=0.0, ratios=None):
    """교회 종(부분음 비율 0.5 1 1.2 1.5 2 2.5 3)"""
    t = t_(dur); out = np.zeros_like(t, dtype=np.float32)
    R = ratios or [(0.5, 0.6, 1.0), (1, 1, 0.7), (1.19, 0.55, 0.5), (1.5, 0.45, 0.4), (2.0, 0.4, 0.3), (2.5, 0.25, 0.22), (3.0, 0.2, 0.16), (4.07, 0.12, 0.1)]
    for r, a, d in R:
        out += (a * np.sin(2 * np.pi * f * r * t + rng.random() * 6) * np.exp(-t / (d * dur))).astype(np.float32)
    k = int(0.003 * SR); out[:k] *= np.linspace(0, 1, k)
    return place(norm(out, 0.9) * gain, at)


def bowl(f=330, dur=3.0, gain=1.0, at=0.0):
    """싱잉볼: 맥놀이가 있는 긴 울림"""
    t = t_(dur); out = np.zeros_like(t, dtype=np.float32)
    for r, a, d in [(1, 1, 1.0), (2.71, 0.4, 0.5), (5.1, 0.18, 0.25)]:
        for dd in (0, 0.006):
            out += (a * np.sin(2 * np.pi * f * r * (1 + dd) * t) * np.exp(-t / (d * dur))).astype(np.float32)
    k = int(0.02 * SR); out[:k] *= np.linspace(0, 1, k)
    return place(norm(out, 0.9) * gain, at)


def sub(f0=120, f1=40, dur=0.5, gain=1.0, at=0.0, a=0.003):
    """낮은 쿵: 음높이가 떨어지는 사인"""
    t = t_(dur); f = f0 * (f1 / f0) ** (t / dur); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / (dur * 0.35)); k = max(1, int(a * SR)); x[:k] *= np.linspace(0, 1, k)
    return place((x * gain).astype(np.float32), at)


def burst(dur=0.4, lp=800, hp=None, gain=1.0, at=0.0, d=0.25):
    """잡음 터짐 (폭발 몸통·포자 퍽)"""
    x = filt(noise(dur), hp, lp) * adsr(int(dur * SR), 0.002, d * dur)
    return place(norm(x, 0.9) * gain, at)


def hiss(dur=0.8, hp=3000, gain=1.0, at=0.0, fi=0.05, fo=0.3):
    x = filt(noise(dur), hp, None)
    return place(env(norm(x, 0.9), fi, fo) * gain, at)


def crackle(dur=0.8, dens=60, gain=1.0, at=0.0, lp=6000):
    """불꽃 튀는 소리: 무작위 짧은 딸깍들"""
    n = int(dur * SR); x = np.zeros(n, np.float32)
    for _ in range(int(dens * dur)):
        i = rng.integers(0, max(1, n - 200)); L = rng.integers(20, 160)
        x[i:i + L] += (rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(0.3, 1)).astype(np.float32)
    x = filt(x, 800, lp)
    return place(norm(x, 0.9) * gain, at)


def tinkle(dur=1.0, n=10, f0=2500, f1=6000, gain=1.0, at=0.0, d=0.18):
    """얼음·유리 반짝임: 높은 사인 핑들"""
    N = int(dur * SR); x = np.zeros(N, np.float32)
    for _ in range(n):
        i = rng.integers(0, max(1, N - int(0.3 * SR))); f = rng.uniform(f0, f1); L = int(d * 2 * SR)
        tt = np.arange(L) / SR; seg = np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) * rng.uniform(0.3, 1)
        x[i:i + L] += seg[:len(x[i:i + L])].astype(np.float32)
    return place(norm(x, 0.9) * gain, at)


def drone(f=55, dur=2.0, gain=1.0, at=0.0, voices=5, lp=900, fi=0.3, fo=0.6):
    """어두운 저음 덩어리: 어긋난 톱니파 여러 개"""
    t = t_(dur); x = np.zeros_like(t)
    for i in range(voices):
        ff = f * (1 + (i - voices // 2) * 0.007); x += ((2 * ((ff * t + rng.random()) % 1) - 1))
    x = filt(x.astype(np.float32), None, lp)
    return place(env(norm(x, 0.9), fi, fo) * gain, at)


def choir(notes=(220, 277, 330), dur=2.0, vowel='a', gain=1.0, at=0.0, fi=0.25, fo=0.8):
    """합창 비슷한 소리: 떨리는 톱니파 + 모음 포먼트 필터"""
    F = {'a': [(800, 80), (1150, 90), (2900, 120)], 'o': [(450, 70), (800, 80), (2830, 100)], 'u': [(325, 50), (700, 60), (2530, 170)]}[vowel]
    t = t_(dur); x = np.zeros_like(t)
    for f in notes:
        for k in range(3):
            vib = 1 + 0.006 * np.sin(2 * np.pi * (5 + k * 0.7) * t + rng.random() * 6)
            ph = np.cumsum(f * (1 + (k - 1) * 0.004) * vib) / SR
            x += 2 * (ph % 1) - 1
    x = x.astype(np.float32); y = np.zeros_like(x)
    for fc, bw in F: y += filt(x, None, None, bp=(fc - bw, fc + bw))
    return place(env(norm(y, 0.9), fi, fo) * gain, at)


def zap(f0=3000, f1=200, dur=0.25, gain=1.0, at=0.0, kind='saw'):
    t = t_(dur); f = f0 * (f1 / f0) ** (t / dur); ph = np.cumsum(f) / SR
    x = (2 * (ph % 1) - 1) if kind == 'saw' else np.sin(2 * np.pi * ph)
    return place((x * np.exp(-t / (dur * 0.4)) * gain).astype(np.float32), at)


def whale(f=70, dur=2.2, gain=1.0, at=0.0):
    """고래 울음: 미끄러지는 저음 + 모음 필터"""
    t = t_(dur); f_ = f * (1 + 0.6 * np.sin(np.pi * t / dur) ** 2) * (1 + 0.01 * np.sin(2 * np.pi * 4 * t))
    ph = np.cumsum(f_) / SR; x = (2 * (ph % 1) - 1) * 0.6 + np.sin(2 * np.pi * ph * 2) * 0.4
    y = filt(x.astype(np.float32), None, None, bp=(250, 700)) + filt(x.astype(np.float32), None, 300) * 0.5
    return place(env(norm(y, 0.9), 0.25, 0.7) * gain, at)


def thunder(dur=1.6, gain=1.0, at=0.0):
    x = filt(noise(dur), None, 500); e = adsr(len(x), 0.01, dur * 0.35)
    cr = crackle(0.25, 150, 0.6, lp=4000)
    return place(norm(mix(x * e, cr), 0.9) * gain, at)


def heartbeat(gain=1.0, at=0.0):
    return place(mix(sub(70, 40, 0.18, 1), sub(65, 38, 0.16, 0.7, at=0.22)) * gain, at)


def verb(a, dur=0.8, wet=0.25, lp=5000, pre=0.01):
    """간단한 잔향: 지수 감쇠 잡음과 합성곱"""
    n = int(dur * SR); ir = noise(dur) * np.exp(-np.arange(n) / SR / (dur / 5))
    ir = filt(ir, 150, lp); ir = np.concatenate([np.zeros(int(pre * SR), np.float32), ir]); ir /= np.abs(ir).sum() ** 0.5 * 8
    w = fftconvolve(a, ir)[:len(a) + n].astype(np.float32)
    d = np.zeros_like(w); d[:len(a)] = a
    return d * (1 - wet) + norm(w, np.abs(a).max() or 0.5) * wet


def norm(a, pk=0.9):
    m = np.abs(a).max()
    return (a * (pk / m)).astype(np.float32) if m > 0 else a


def loud(a, rms_db=-15.0, peak=0.9, maxd=None):
    """소리 크기 맞추기: 앞부분 0.5초의 RMS를 기준으로 맞추고 최대 음량은 넘지 않게"""
    a = a.astype(np.float32)
    seg = a[:int(0.6 * SR)]; r = np.sqrt(np.mean(seg ** 2)) or 1e-6
    g = 10 ** (rms_db / 20) / r; a = a * g
    m = np.abs(a).max()
    if m > peak: a = np.tanh(a / m * 1.2) / np.tanh(1.2) * peak   # 넘치면 부드럽게 눌러 줌
    # 끝 자르기: 최대 음량보다 42dB 작아진 뒤는 버리고, 역할별 최대 길이로 자른 뒤 끝을 서서히 줄인다
    m = np.abs(a).max() or 1
    k = len(a) - np.argmax(np.abs(a[::-1]) > m * 0.008)
    if maxd: k = min(k, int(maxd * SR))
    a = a[:max(k, int(0.05 * SR))].copy()
    f = min(len(a), int((0.25 if len(a) > 0.8 * SR else 0.04) * SR)); a[-f:] *= np.linspace(1, 0, f) ** 1.5
    return a.astype(np.float32)
