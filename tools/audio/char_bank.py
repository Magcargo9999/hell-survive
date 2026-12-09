"""v10.96 캐릭터별 기본 공격(쏘는 소리 pc.*f · 맞는 소리 pc.*) · 스킬(sk.<스킬 id>) 소리

기본 공격은 1초에 여러 번 나므로 짧고 작게(역할 'tick'), 스킬은 한 번에 또렷하게(역할 'cast'·'boom').
boss_bank.B에 같이 들어간다 (sfx_build.py가 둘 다 읽어 sfxb.ogg로 묶는다).
"""
from boss_bank import *

PUNCH = 'impactPunch_medium_00{}.ogg'
PG = 0.45   # v10.97 맞는 소리마다 더하는 저음 쿵의 크기
SOFT = 'impactSoft_medium_00{}.ogg'


def tiny(dur=0.12, lo=2500, hi=8000, gain=0.4, at=0.0):
    """아주 짧은 높은 '칙' (칼날·발톱 끝)"""
    return place(norm(filt(noise(dur), None, None, bp=(lo, hi)) * adsr(int(dur * SR), 0.002, dur * 0.25), 0.9) * gain, at)


def twang(f=196, dur=0.35, gain=1.0, at=0.0):
    """활시위 튕김: 낮은 줄 울림 + 위로 살짝 휘는 음"""
    t = t_(dur); ff = f * (1 + 0.08 * np.exp(-t / 0.02)); ph = np.cumsum(ff) / SR
    x = (0.7 * np.sin(2 * np.pi * ph) + 0.3 * np.sin(4 * np.pi * ph) + 0.12 * np.sin(6 * np.pi * ph)) * np.exp(-t / (dur * 0.25))
    return place(norm(x.astype(np.float32), 0.9) * gain, at)


def punch(gain=0.5, f0=150, at=0.0):
    """v10.97 타격감: 짧은 저음 쿵 + 아주 짧은 딱 (길이 0.1초 남짓이라 겹쳐도 피곤하지 않게)"""
    return place(mix(sub(f0, 52, 0.11, gain), burst(0.045, 3000, 250, gain * 0.55, d=0.12)), at)


def gunshot(var=0):
    """v10.97 리볼버 총성: 날카로운 '탕'(고음 잡음) + 몸통(중음 잡음) + 저음 반동 + 짧은 메아리 + 공이치기 철컥"""
    n1 = filt(noise(0.03), 2500, None) * adsr(int(0.03 * SR), 0.0005, 0.006)
    body = filt(noise(0.2), 180, 2600 - var * 300) * adsr(int(0.2 * SR), 0.001, 0.035)
    tail = filt(noise(0.45), 200, 1400) * adsr(int(0.45 * SR), 0.01, 0.12)
    return mix(norm(n1, 0.9) * 0.9, norm(body, 0.9) * 0.85, sub(170 - var * 15, 42, 0.2, 0.9), place(norm(tail, 0.9) * 0.22, 0.025),
               S('rshot2', gain=0.35, rate=1.0 - var * 0.06), S('mclick', dur=0.1, gain=0.12, at=0.09))


# ================= 기본 공격: 맞는 소리 (변형 2~3개, 짧게) =================
K('pc.claw', 'hit',   # 늑대: 발톱 + 살 치는 소리
  lambda: mix(punch(PG), S(PUNCH.format(0), gain=0.55), tiny(0.1, 3000, 8000, 0.35), S('wbreak1', dur=0.1, gain=0.2)),
  lambda: mix(punch(PG), S(PUNCH.format(2), gain=0.55), tiny(0.1, 2800, 7500, 0.35), S('wbreak3', dur=0.1, gain=0.2)),
  lambda: mix(punch(PG), S(PUNCH.format(4), gain=0.55), tiny(0.1, 3200, 8500, 0.35)))
K('pc.slime', 'hit', lambda: mix(punch(PG), S('wslime2', dur=0.2, gain=0.6), S(SOFT.format(1), gain=0.35)), lambda: mix(punch(PG), S('wslime8', dur=0.2, gain=0.6), S(SOFT.format(3), gain=0.35)))
K('pc.venom', 'hit', lambda: mix(punch(PG), S('wslime4', dur=0.2, gain=0.55), hiss(0.22, 4000, 0.3, fi=0.005, fo=0.12)), lambda: mix(punch(PG), S('wslime13', dur=0.2, gain=0.55), hiss(0.22, 4000, 0.3, fi=0.005, fo=0.12)))
K('pc.lava', 'hit', lambda: mix(punch(PG), S(SOFT.format(2), gain=0.5), hiss(0.25, 2500, 0.4, fi=0.005, fo=0.15), sub(110, 55, 0.12, 0.35)), lambda: mix(punch(PG), S('flame', dur=0.22, gain=0.45, rate=1.3), S(SOFT.format(0), gain=0.45)))
K('pc.bomb', 'hit', lambda: mix(punch(PG), burst(0.16, 1600, gain=0.55), sub(120, 55, 0.14, 0.5), tiny(0.06, 3000, 7000, 0.2)))
K('pc.arrow', 'hit', lambda: mix(punch(PG), S('kwood1', gain=0.6), tiny(0.07, 3500, 9000, 0.25)), lambda: mix(punch(PG), S('kwood2', gain=0.6), tiny(0.07, 3500, 9000, 0.25)))
K('pc.bonearrow', 'hit', lambda: mix(punch(PG), S('boner3', dur=0.15, gain=0.45), S('kwood1', gain=0.4, rate=0.85)), lambda: mix(punch(PG), S('boner8', dur=0.15, gain=0.45), S('kwood2', gain=0.4, rate=0.85)))
K('pc.fire', 'hit', lambda: mix(punch(PG), S(PUNCH.format(1), gain=0.45), S('flame', dur=0.2, gain=0.35, rate=1.4)), lambda: mix(punch(PG), S(PUNCH.format(3), gain=0.45), S('spfire1', dur=0.2, gain=0.3, rate=1.3)))
K('pc.dream', 'hit', lambda: mix(punch(PG), S(SOFT.format(1), gain=0.45), tinkle(0.2, 3, 2500, 5000, 0.35, d=0.06)), lambda: mix(punch(PG), S(SOFT.format(4), gain=0.45), tinkle(0.2, 3, 3000, 6000, 0.35, d=0.06)))
K('pc.wind', 'hit', lambda: mix(punch(PG), S(PUNCH.format(0), gain=0.45), whoosh(0.16, 2000, 700, 1.2, 0.2, 0.4)), lambda: mix(punch(PG), S(PUNCH.format(2), gain=0.45), whoosh(0.16, 2200, 800, 1.2, 0.2, 0.4)))
K('pc.blade', 'hit', lambda: mix(punch(PG), S('kslice', dur=0.18, gain=0.5), S('kmetl1', gain=0.3), S(PUNCH.format(1), gain=0.3)), lambda: mix(punch(PG), S('kslice2', dur=0.18, gain=0.5), S('kmetl2', gain=0.3), S(PUNCH.format(3), gain=0.3)))
K('pc.shield', 'hit', lambda: mix(punch(PG), S('kplatm', gain=0.55), S('ksofth', gain=0.35)), lambda: mix(punch(PG), S('kplatl', gain=0.55, rate=0.85), S('ksofth', gain=0.35)))
K('pc.chain', 'hit', lambda: mix(punch(PG), S('chain2', dur=0.18, gain=0.5, rate=1.15), S('kmetl1', gain=0.3)), lambda: mix(punch(PG), S('chain1', dur=0.18, gain=0.5, rate=1.2), S('kmetl2', gain=0.3)))
K('pc.orb', 'hit', lambda: mix(punch(PG), zap(1500, 700, 0.12, 0.35, kind='sin'), S(SOFT.format(2), gain=0.35), tinkle(0.15, 2, 3000, 5000, 0.2, d=0.05)),
  lambda: mix(punch(PG), zap(1300, 650, 0.12, 0.35, kind='sin'), S(SOFT.format(4), gain=0.35), tinkle(0.15, 2, 3000, 5000, 0.2, d=0.05)))
K('pc.sabre', 'hit', lambda: mix(punch(PG), S('kslice', dur=0.16, gain=0.5, rate=1.15), tiny(0.08, 4000, 9500, 0.3), S('ghmoan5', dur=0.12, gain=0.12, rate=1.6)), lambda: mix(punch(PG), S('kslice2', dur=0.16, gain=0.5, rate=1.15), tiny(0.08, 4000, 9500, 0.3)))
K('pc.ink', 'hit', lambda: mix(punch(PG), S('bubble3', dur=0.15, gain=0.5, rate=1.2), S('wslime2', dur=0.15, gain=0.4)), lambda: mix(punch(PG), S('bubble1', dur=0.15, gain=0.5, rate=1.3), S('wslime8', dur=0.15, gain=0.4)))
K('pc.bullet', 'hit', lambda: mix(punch(PG), S(PUNCH.format(0), gain=0.45), S('kmetl1', gain=0.35, rate=1.2), tiny(0.05, 4000, 9000, 0.25)), lambda: mix(punch(PG), S(PUNCH.format(4), gain=0.45), S('kmetl2', gain=0.35, rate=1.2)))
K('pc.water', 'hit', lambda: mix(punch(PG), S('splash9', dur=0.18, gain=0.45, rate=1.3), S(SOFT.format(0), gain=0.3)), lambda: mix(punch(PG), S('bubble3', dur=0.15, gain=0.45), S(SOFT.format(3), gain=0.3)))

K('pc.crit', 'hit', lambda: mix(sub(120, 40, 0.16, 0.9), burst(0.07, 4000, 300, 0.5, d=0.1), S('impactPunch_heavy_001.ogg', gain=0.45)),
  lambda: mix(sub(115, 38, 0.16, 0.9), burst(0.07, 4000, 300, 0.5, d=0.1), S('impactPunch_heavy_003.ogg', gain=0.45)))   # v10.97 치명타일 때 한 겹 더

# ================= 기본 공격: 쏘는 소리 (원거리만) =================
K('pc.gunshotf', 'gun', lambda: gunshot(0), lambda: gunshot(1), lambda: gunshot(2))
K('pc.arrowf', 'tick', lambda: mix(twang(185, 0.3, 0.45), whoosh(0.22, 900, 3500, 1.4, 0.25, 0.35, at=0.02)), lambda: mix(twang(208, 0.3, 0.45), whoosh(0.22, 900, 3500, 1.4, 0.25, 0.35, at=0.02)))
K('pc.boltf', 'tick', lambda: mix(zap(900, 2200, 0.12, 0.25, kind='sin'), whoosh(0.2, 1200, 3500, 1.3, 0.3, 0.35)), lambda: mix(zap(800, 2000, 0.12, 0.25, kind='sin'), whoosh(0.2, 1100, 3300, 1.3, 0.3, 0.35)))
K('pc.inkf', 'tick', lambda: mix(S('bubble1', dur=0.15, gain=0.5, rate=0.9), whoosh(0.2, 500, 1800, 1.2, 0.3, 0.3)))
K('pc.windf', 'tick', lambda: whoosh(0.22, 700, 3200, 1.2, 0.35, 0.7), lambda: whoosh(0.22, 650, 3000, 1.2, 0.35, 0.7))
K('pc.reload', 'tick', lambda: mix(S('mclick', gain=0.5), S('mlatch', gain=0.4, at=0.1)))

# ================= 스킬 (시전 소리 + 일부 하위 소리) =================
# 늑대
K('sk.howl', 'cast', lambda: V(mix(S('howl', dur=1.1, gain=0.7), S('wolfmon', dur=0.6, gain=0.25, at=0.1)), 0.3, 1.0))
K('sk.cerb', 'cast', lambda: mix(S('eat2', gain=0.55), S('eat4', gain=0.5, at=0.12, rate=1.1), S('eat2', gain=0.45, at=0.24, rate=0.9), S('wolfman', dur=0.4, gain=0.3)))
K('sk.drain', 'cast', lambda: V(mix(S('drain', dur=0.9, gain=0.5, rate=0.9), heartbeat(0.45, 0.15), S('wbreak1', dur=0.2, gain=0.25)), 0.3))
K('sk.bloodrain', 'cast', lambda: V(mix(bell(784, 1.0, 0.35), choir((392, 494, 587), 0.9, 'a', 0.3, fi=0.1), S('splash9', gain=0.25, at=0.3)), 0.35, 1.0))
K('sk.bsigil', 'cast', lambda: V(mix(drone(49, 1.0, 0.45, lp=400, fi=0.05), S('wbreak3', gain=0.3), bowl(147, 1.0, 0.3), S('wolfman', dur=0.5, gain=0.25, rate=0.7)), 0.35, 1.0))
# 달팽이
K('sk.blast', 'boom', lambda: mix(S('splat', gain=0.6), hiss(0.7, 3000, 0.45, fi=0.01, fo=0.4), sub(90, 38, 0.45, 0.6)))
K('sk.lavaburst', 'boom', lambda: V(mix(S('spfire6', gain=0.55), S('rbrk1', gain=0.4), sub(70, 30, 0.7, 0.8), hiss(0.6, 2500, 0.3, fi=0.02)), 0.25))
K('sk.megabomb', 'cast', lambda: mix(hiss(0.6, 5000, 0.4, fi=0.01, fo=0.2), S('cloth2', gain=0.4), whoosh(0.5, 300, 1500, 1.0, 0.5, 0.4, at=0.15)))
K('sk.bombthrow', 'shot', lambda: mix(whoosh(0.35, 300, 1500, 1.0, 0.4, 0.6), hiss(0.35, 5000, 0.25, fi=0.01)))
K('sk.bombboom', 'boom', lambda: mix(S('explosion_crunch_001.ogg', dur=0.8, gain=0.6), sub(85, 35, 0.5, 0.6), burst(0.3, 1200, gain=0.3)))
# 지옥엘프 궁수
K('sk.bigarrow', 'cast', lambda: mix(S('creak1', dur=0.6, gain=0.45, rate=1.2), twang(147, 0.5, 0.55, 0.45), whoosh(0.5, 400, 3000, 1.2, 0.2, 0.5, at=0.47)))
K('sk.bigarrowf', 'boom', lambda: mix(twang(131, 0.5, 0.6), whoosh(0.6, 300, 3200, 1.0, 0.2, 0.7), sub(100, 45, 0.25, 0.4)))
K('sk.darkarrow', 'cast', lambda: V(mix(S('creak1', dur=0.6, gain=0.4, rate=0.85), S('bones2', dur=0.4, gain=0.35), drone(55, 0.8, 0.3, lp=400, fi=0.1)), 0.3))
K('sk.darkarrowf', 'boom', lambda: V(mix(twang(110, 0.5, 0.55), whoosh(0.6, 250, 2500, 1.0, 0.2, 0.7), S('weird5', rate=0.6, gain=0.3), sub(90, 40, 0.3, 0.4)), 0.3))
K('sk.backdash', 'cast', lambda: mix(S('cloth2', gain=0.5), whoosh(0.35, 1500, 400, 1.0, 0.3, 0.5)))
K('sk.volley', 'shot', lambda: mix(twang(196, 0.3, 0.4), twang(220, 0.3, 0.35, 0.05), twang(175, 0.3, 0.35, 0.1), whoosh(0.35, 900, 3500, 1.3, 0.3, 0.45, at=0.03)))
K('sk.bombshot', 'cast', lambda: mix(twang(165, 0.35, 0.45), hiss(0.4, 5000, 0.35, fi=0.01), whoosh(0.3, 800, 3000, 1.3, 0.3, 0.4)))
K('sk.holyshot', 'cast', lambda: V(mix(bell(1046, 0.8, 0.35), choir((523, 659), 0.7, 'a', 0.25, fi=0.2), tinkle(0.5, 5, 3000, 6000, 0.2)), 0.35))
K('sk.holyf', 'boom', lambda: V(mix(twang(220, 0.4, 0.4), bell(1318, 0.8, 0.4), whoosh(0.5, 800, 5000, 1.2, 0.2, 0.5)), 0.35))
# 키메라
K('sk.breath', 'cast', lambda: V(mix(S('roar04', dur=0.6, gain=0.4, rate=1.1), S('thruster', dur=1.0, gain=0.5, fi=0.05, fo=0.4)), 0.2))
K('sk.breathf', 'boom', lambda: mix(S('fireball', dur=0.8, gain=0.55), sub(90, 45, 0.4, 0.4)))
K('sk.dive', 'cast', lambda: mix(S('wings', dur=0.6, gain=0.55), whoosh(0.5, 300, 1500, 1.0, 0.6, 0.35)))
K('sk.divef', 'shot', lambda: whoosh(0.5, 2500, 400, 1.0, 0.7, 0.8))
K('sk.diveland', 'big', lambda: mix(S('cstomp', gain=0.65), sub(70, 30, 0.6, 0.8), burst(0.4, 700, gain=0.4), S('spfire2', gain=0.25)))
K('sk.rush', 'cast', lambda: V(mix(S('magic5', dur=0.7, gain=0.4, rate=1.1), whoosh(0.4, 600, 3000, 1.0, 0.4, 0.4)), 0.3))
K('sk.rushf', 'tick', lambda: mix(whoosh(0.2, 800, 4000, 1.3, 0.3, 0.6), tiny(0.08, 3500, 9000, 0.3)), lambda: mix(whoosh(0.2, 700, 3600, 1.3, 0.3, 0.6), tiny(0.08, 3500, 9000, 0.3)))
K('sk.laser', 'cast', lambda: V(mix(S('laserL0', gain=0.5, rate=0.8), S('laserbeam', dur=0.7, gain=0.3), sub(120, 60, 0.3, 0.3)), 0.25))
K('sk.zone', 'cast', lambda: mix(S('spfire4', gain=0.55), S('fire1', dur=0.6, gain=0.35, fi=0.05), sub(90, 45, 0.3, 0.35)))
K('sk.meteor', 'cast', lambda: V(mix(whoosh(1.0, 3500, 300, 1.0, 0.8, 0.6), S('fireball', dur=0.8, gain=0.35, at=0.2)), 0.25))
# 리자드
K('sk.rage', 'cast', lambda: mix(S('mnstr14', dur=0.8, gain=0.55, rate=1.1), hiss(0.5, 3500, 0.3, fi=0.02, fo=0.3), heartbeat(0.35, 0.1)))
K('sk.tide', 'cast', lambda: V(mix(S('waterflow', dur=0.9, gain=0.55, fi=0.05), S('splash1', gain=0.35, rate=0.9, at=0.1)), 0.3))
K('sk.shell', 'cast', lambda: mix(S('kplatm', gain=0.6, rate=0.8), S('ksofth', gain=0.4), S('mclose', gain=0.3, rate=0.8)))
# 사슬 악마
K('sk.whip', 'cast', lambda: mix(S('chain3', gain=0.55), whoosh(0.6, 200, 1500, 0.9, 0.5, 0.5)))
K('sk.whiphit', 'tick', lambda: mix(S('chain2', dur=0.2, gain=0.5), S(PUNCH.format(1), gain=0.4)), lambda: mix(S('chain1', dur=0.2, gain=0.5), S(PUNCH.format(3), gain=0.4)))
K('sk.whipboom', 'boom', lambda: mix(S('chain3', gain=0.5), S('mslam', gain=0.45), sub(85, 38, 0.4, 0.55)))
# 구슬 유령 · 유령 기사
K('sk.gcharge', 'cast', lambda: V(mix(zap(300, 1200, 0.6, 0.4, kind='sin'), tinkle(0.6, 6, 2000, 5000, 0.25), S('ghmoan5', dur=0.5, gain=0.15, rate=1.5)), 0.35))
K('sk.gsummon', 'cast', lambda: V(mix(bell(1175, 0.9, 0.35), bell(1568, 0.7, 0.2, 0.08), S('ghmoan5', dur=0.8, gain=0.25, rate=1.3)), 0.4, 1.0))
K('sk.palpop', 'boom', lambda: V(mix(S('weird5', rate=1.2, gain=0.45), tinkle(0.5, 6, 2500, 6000, 0.3), sub(130, 60, 0.25, 0.4)), 0.3))
K('sk.lhead', 'cast', lambda: V(mix(S('ghmoan1', dur=1.0, gain=0.45, rate=1.15), whoosh(0.6, 300, 1800, 1.0, 0.4, 0.4), S('flame', gain=0.25, rate=0.8)), 0.35))
# 문어 마법사
K('sk.ele', 'cast', lambda: mix(S('troll2', dur=0.7, gain=0.5, rate=1.4), S('cstomp', gain=0.4, at=0.15), S('cstomp', gain=0.35, at=0.35)))
K('sk.otent', 'cast', lambda: V(mix(S('cslime2', gain=0.5, rate=0.8), S('bubloop', dur=0.8, gain=0.35, fi=0.05), sub(70, 35, 0.6, 0.4)), 0.3))
# 악마 총잡이 · 마계 물고기
K('sk.roll', 'cast', lambda: mix(S('cloth2', gain=0.5), whoosh(0.3, 1200, 400, 1.1, 0.3, 0.45), S('mclick', gain=0.3, at=0.15)))
K('sk.cryo', 'boom', lambda: mix(S('ice1', gain=0.5, rate=1.2), S('freeze', dur=0.4, gain=0.3, rate=1.4), sub(110, 50, 0.2, 0.3)))
K('sk.vwave', 'cast', lambda: V(mix(S('waterflow', dur=0.8, gain=0.5, fi=0.03), S('splash3', gain=0.45, rate=0.85), whale(80, 0.8, 0.3)), 0.3))
