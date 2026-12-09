"""v10.94 효과음 묶음 만들기: src/assets/sfx/src 의 CC0 원본 → src/assets/sfx/sfx.ogg (한 파일) + 템플릿 SFXS 표(JSON 출력)

원본 (전부 CC0 — src/assets/sfx/CREDITS.md):
  Kenney Impact Sounds · Digital Audio · Interface Sounds · Sci-Fi Sounds · RPG Audio (kenney.nl)
  artisticdude RPG Sound Pack (OpenGameArt)

하는 일: 모노 32kHz · 앞 무음 자르기 · 길이 제한 + 끝 페이드 · 최대 음량을 -1dB로 맞춤 · 0.05초 간격으로 이어 붙임
사용: python3 tools/audio/sfx_build.py  →  src/assets/sfx/sfx.ogg 와 build/sfx/sfxs.json (템플릿 SFXS 에 붙여 넣는다)
"""
import os, sys, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'src', 'assets', 'sfx', 'src')
SR = 32000
# 게임 효과음 키 → (원본 파일들, 최대 길이 초)
MAP = {
    'hit':    ([f'impactPunch_medium_00{i}.ogg' for i in range(5)], 0.35),
    'hurt':   ([f'impactPunch_heavy_00{i}.ogg' for i in range(5)], 0.45),
    'shoot':  (['swing.wav', 'swing2.wav', 'swing3.wav'], 0.3),
    'orb':    (['pluck_001.ogg', 'pluck_002.ogg'], 0.16),
    'level':  (['powerUp2.ogg', 'powerUp4.ogg', 'powerUp7.ogg'], 0.6),
    'evolve': (['magic1.wav'], 1.0),
    'evolve2': (['spell.wav'], 1.6),
    'boom':   ([f'explosion_crunch_00{i}.ogg' for i in range(5)], 0.9),
    'bigboom': (['low_frequency_explosion_000.ogg', 'low_frequency_explosion_001.ogg'], 1.2),
    'roll':   (['swing2.wav', 'swing3.wav'], 0.25),
    'step':   ([f'impactSoft_medium_00{i}.ogg' for i in range(5)], 0.18),
    'skill':  (['magic1.wav'], 0.75),
    'zap':    (['zap1.ogg', 'zap2.ogg'], 0.45),
    'item':   (['confirmation_001.ogg', 'confirmation_003.ogg'], 0.35),
    'chest':  (['handleCoins.ogg', 'handleCoins2.ogg'], 0.85),
    'recruit': (['confirmation_002.ogg'], 0.55),
    'draw':   (['drawKnife1.ogg', 'drawKnife2.ogg', 'drawKnife3.ogg'], 0.5),
    'chain':  (['chainmail1.wav', 'chainmail2.wav'], 0.5),
    'snap':   ([f'impactMetal_heavy_00{i}.ogg' for i in range(5)], 0.3),
}
GAP = 0.05

def load(fn, maxd):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(SRC, fn), '-ac', '1', '-ar', str(SR),
                          '-af', 'silenceremove=start_periods=1:start_threshold=-50dB', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    n = int(maxd * SR)
    if len(a) > n:
        a = a[:n]; f = min(len(a), int(0.08 * SR)); a[-f:] *= np.linspace(1, 0, f)
    import sfxlib   # v10.98 공용 소리도 귀 편하게(comfort EQ + 원본별 손질 STY)
    sty = sfxlib.STY.get(fn, {})
    if sty.get('lp'): a = sfxlib.filt(a, None, sty['lp'])
    a = sfxlib.comfort(a) * sty.get('g', 1.0)
    pk = np.abs(a).max() or 1
    return a * (0.89 * sty.get('g', 1.0) / pk)   # -1dB

def enc(pcm, dst, q):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', str(q), dst],
                   input=pcm.astype(np.float32).tobytes(), check=True)


def main():
    os.makedirs(os.path.join(ROOT, 'build', 'sfx'), exist_ok=True)
    # 1) 공용 효과음 → sfx.ogg + build/sfx/sfxs.json (템플릿 SFXS)
    out, tbl, t = [], {}, 0.0
    for k, (files, maxd) in MAP.items():
        tbl[k] = []
        for fn in files:
            a = load(fn, maxd)
            tbl[k].append([round(t, 4), round(len(a) / SR, 4)])
            out.append(a); out.append(np.zeros(int(GAP * SR), np.float32)); t += len(a) / SR + GAP
    dst = os.path.join(ROOT, 'src', 'assets', 'sfx', 'sfx.ogg'); enc(np.concatenate(out), dst, 4)
    open(os.path.join(ROOT, 'build', 'sfx', 'sfxs.json'), 'w').write(json.dumps(tbl, separators=(',', ':')))
    print(dst, os.path.getsize(dst) // 1024, 'KB', round(t, 1), '초', len(tbl), '키')
    # 2) v10.95 마왕별 소리 (tools/audio/boss_bank.py) → sfxb.ogg + build/sfx/sfxb.json (템플릿 SFXB) — 게임은 음량 0.6으로 튼다
    import boss_bank, char_bank   # char_bank가 boss_bank.B에 캐릭터 소리(pc.* · sk.*)를 더한다
    PLAY = 0.6
    out, tbl, t = [], {}, 0.0
    for k, (role, fs) in boss_bank.B.items():
        tbl[k] = []
        for f in fs:
            a = boss_bank.loud(f(), boss_bank.ROLE_DB[role] - 20 * np.log10(PLAY), maxd=boss_bank.MAXD.get(k, boss_bank.ROLE_MAX[role]))
            tbl[k].append([round(t, 4), round(len(a) / SR, 4)])
            out.append(a); out.append(np.zeros(int(GAP * SR), np.float32)); t += len(a) / SR + GAP
    dst = os.path.join(ROOT, 'src', 'assets', 'sfx', 'sfxb.ogg'); enc(np.concatenate(out), dst, 2)
    open(os.path.join(ROOT, 'build', 'sfx', 'sfxb.json'), 'w').write(json.dumps(tbl, separators=(',', ':')))
    print(dst, os.path.getsize(dst) // 1024, 'KB', round(t, 1), '초', len(tbl), '키')


if __name__ == '__main__':
    main()
