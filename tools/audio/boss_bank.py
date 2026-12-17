"""v10.95 마왕별 효과음: 키 → (역할, [만드는 함수…])  — 함수 하나 = 변형 하나

역할마다 크기가 정해져 있다(ROLE_DB, 게임에서 음량 0.6으로 틀 때의 실제 크기).
원숭이 마왕·각성한 원숭이 마왕은 지금 소리 그대로 둔다(사용자 지시) — 여기에 없다.
"""
from sfxlib import *

ROLE_MAX = {'hit': 0.3, 'gun': 0.5, 'tick': 0.35, 'atk': 0.65, 'shot': 0.6, 'cast': 1.1, 'boom': 1.1, 'big': 1.5, 'roar': 2.0, 'long': 2.6}
ROLE_DB = {'hit': -23, 'gun': -20, 'long': -17, 'tick': -25, 'atk': -21, 'shot': -23, 'cast': -21, 'boom': -18, 'big': -16.5, 'roar': -17}   # 첫 0.6초 RMS (기존 hit -23 · boom -18 · skill -22 와 맞춤)
B = {}
MAXD = {'rud.bell': 2.2, 'twa.bell': 1.4, 'adm.bell': 1.8, 'dok.gong': 1.8, 'byu.judge': 1.8, 'rud.silence': 1.6, 'whl.moan': 1.8}   # 울림이 긴 종소리는 더 길게


def K(key, role, *fs):
    B[key] = (role, list(fs))


def jaw(gain=1.0, at=0.0, rate=1.0):
    """v10.98 무는 소리: 실제 씹는 녹음 대신 턱이 맞물리는 '탁' + 저음 + 짧은 점액 (덜 사실적으로)"""
    return place(mix(sub(160 * rate, 55, 0.12, 0.6 * gain), S('mclose', rate=0.8 * rate, gain=0.45 * gain, lp=3000),
                     S('wslime2', dur=0.12, gain=0.25 * gain, lp=2500, rate=rate)), at)


def V(a, wet=0.2, dur=0.8, lp=5000):
    return verb(a, dur, wet, lp)


# ================= 스켈레톤 마왕: 대검 + 뼈 + 분홍 저주 =================
def bladecut(dur=0.3, at=0.0, gain=0.5, lo=2800, hi=7500):
    """칼날이 공기를 가르는 '쉭': 높은 띠 잡음 (음높이 있는 '띵' 대신)"""
    return place(norm(filt(noise(dur), None, None, bp=(lo, hi)) * adsr(int(dur * SR), 0.004, dur * 0.3), 0.9) * gain, at)


K('skel.wave', 'atk',   # 검기: 무거운 칼바람 '슈아앙' + 날이 공기를 가르는 쉭 + 멀어지는 꼬리 (예전 '띵' 대체 — 음높이 있는 울림은 아주 작게)
  lambda: V(mix(whoosh(0.6, 240, 3000, 0.9, 0.3, 0.9), S('swish3', rate=0.85, gain=0.6), bladecut(0.3, 0.05, 0.45), shing(1750, 0.45, 0.08, 0.06, 0.5),
                whoosh(0.8, 2400, 450, 0.8, 0.12, 0.45, at=0.18), sub(105, 50, 0.24, 0.4, at=0.04)), 0.22),
  lambda: V(mix(whoosh(0.6, 220, 2800, 0.9, 0.3, 0.9), S('swish6', rate=0.8, gain=0.55), bladecut(0.3, 0.05, 0.45, 2500, 7000), shing(1560, 0.45, 0.08, 0.06, 0.5),
                whoosh(0.85, 2200, 420, 0.8, 0.12, 0.45, at=0.2), sub(100, 48, 0.24, 0.4, at=0.04)), 0.22))
K('skel.slash', 'atk',
  lambda: mix(whoosh(0.3, 220, 1900, 1.1, 0.45, 0.8), S('swish1', rate=0.8, dur=0.5, gain=0.5), S('boner3', gain=0.45, at=0.02), sub(95, 50, 0.16, 0.45, at=0.1)),
  lambda: mix(whoosh(0.3, 200, 1700, 1.1, 0.45, 0.8), S('swish4', rate=0.85, dur=0.5, gain=0.5), S('boner5', gain=0.45, at=0.03), sub(90, 48, 0.16, 0.45, at=0.1)))
K('skel.lift', 'cast', lambda: mix(S('unsh1', rate=0.78, gain=0.7), S('bones2', dur=0.55, gain=0.4), whoosh(0.75, 180, 900, 1.0, 0.85, 0.35)))
K('skel.slam', 'big', lambda: V(mix(S('dbreak6', gain=0.9), S('rbrk1', rate=0.75, gain=0.55), sub(80, 30, 0.9, 1.0), burst(0.6, 450, gain=0.45),
                                    S('bones2', st=0.1, dur=0.5, gain=0.3, at=0.06)), 0.18, 1.0, 3000))
K('skel.plant', 'boom', lambda: mix(S('clash4', rate=0.65, gain=0.55), S('dbreak3', gain=0.8), sub(105, 42, 0.45, 0.6)))
K('skel.spike', 'boom', lambda: mix(S('dbreak1', rate=1.1, gain=0.8), S('boner8', gain=0.45), burst(0.25, 3000, 600, 0.3)),
  lambda: mix(S('dbreak9', rate=1.05, gain=0.8), S('boner3', gain=0.45), burst(0.25, 3000, 600, 0.3)))
K('skel.roar', 'roar', lambda: V(mix(S('skroar', rate=0.74, gain=0.9), drone(41, 1.8, 0.35, lp=380), S('bones2', gain=0.45, at=0.25),
                                     S('bones2', rate=0.8, gain=0.35, at=0.75)), 0.3, 1.2, 3500))
K('skel.dash', 'cast', lambda: mix(S('unsh3', rate=0.68, gain=0.6), whoosh(0.65, 140, 800, 1.0, 0.3, 0.7), S('mfall2', rate=0.6, dur=0.5, gain=0.25, at=0.05)))
K('skel.spire', 'boom', lambda: mix(S('rbrk1', gain=0.7), S('bones2', gain=0.5), sub(90, 40, 0.5, 0.6)))
K('skel.heal', 'cast', lambda: V(mix(S('cure5', rate=0.75, gain=0.6), S('bones2', rev=True, gain=0.35, fi=0.2)), 0.3))
K('skel.rattle', 'cast', lambda: mix(S('bones2', gain=0.7), S('bones2', rate=0.85, gain=0.5, at=0.18), S('skel2', dur=0.9, gain=0.45, rate=1.1)))
K('bone.slash', 'atk', lambda: mix(whoosh(0.25, 300, 2400, 1.2, 0.45, 0.7), S('blade1', gain=0.45), S('boner5', gain=0.4, at=0.02)))
K('bone.thrust', 'atk', lambda: mix(whoosh(0.22, 600, 3500, 1.4, 0.3, 0.7), S('blade3', gain=0.45, rate=1.1), S('boner8', gain=0.35)))

# ================= 마안군주: 보라 눈 · 촉수 · 순간이동 =================
K('eye.tp', 'cast', lambda: V(mix(S('porta', rev=True, gain=0.7, rate=0.8), S('drain', dur=0.6, gain=0.4, rate=1.4), whoosh(0.5, 1800, 300, 1.2, 0.7, 0.3)), 0.35))
K('eye.tpin', 'cast', lambda: V(mix(S('porta', gain=0.7, rate=0.85), S('eteleport', gain=0.35, rate=0.7), sub(140, 60, 0.3, 0.35)), 0.3))
K('eye.shot', 'shot', lambda: mix(S('bug7', rate=0.7, gain=0.5), zap(1400, 300, 0.22, 0.25, kind='sin'), S('bubble3', rate=0.8, gain=0.3)),
  lambda: mix(S('bug10', rate=0.75, gain=0.5), zap(1200, 280, 0.22, 0.25, kind='sin'), S('bubble3', rate=0.7, gain=0.3)))
K('eye.beam', 'boom', lambda: V(mix(S('laserL1', rate=0.7, gain=0.6), S('drain', st=0.1, dur=0.7, gain=0.4, rate=1.2), sub(120, 60, 0.4, 0.4)), 0.25))
K('eye.tent', 'boom', lambda: mix(S('wbreak1', gain=0.7), S('cslime2', rate=0.7, gain=0.6), sub(100, 40, 0.45, 0.6), burst(0.35, 700, gain=0.3)))
K('eye.pop', 'boom', lambda: mix(S('weird5', rate=0.8, gain=0.5), S('squishpop', rate=0.7, gain=0.6), sub(130, 50, 0.3, 0.45)))
K('eye.cast', 'cast', lambda: V(mix(S('magic4', rate=0.7, dur=1.0, gain=0.5), S('ghmoan5', dur=1.0, gain=0.35, rate=1.3), S('drain', dur=0.5, gain=0.25)), 0.35))
K('eye.roar', 'roar', lambda: V(mix(S('ghcry1', rate=0.6, gain=0.75), S('screech', dur=1.4, gain=0.3, rate=0.75), drone(46, 1.6, 0.3, lp=500)), 0.35, 1.2))

# ================= 타락한 혈랑왕: 늑대 · 피 =================
K('fw.bite', 'atk', lambda: mix(jaw(1.0), S('wolfman', dur=0.35, gain=0.5, rate=0.85)))
K('fw.claw', 'atk', lambda: mix(whoosh(0.25, 400, 3000, 1.2, 0.4, 0.7), S('wbreak1', dur=0.35, gain=0.45, rate=1.2), S('mnstr9', dur=0.35, gain=0.3, rate=1.1)),
  lambda: mix(whoosh(0.25, 350, 2800, 1.2, 0.4, 0.7), S('wbreak3', dur=0.35, gain=0.45, rate=1.15), S('mnstr5', dur=0.35, gain=0.3, rate=1.1)))
K('fw.spike', 'boom', lambda: mix(S('wbreak3', gain=0.65), S('splat', gain=0.5), sub(110, 45, 0.35, 0.55)))
K('fw.howl', 'roar', lambda: V(mix(S('howl', gain=0.8, rate=0.82), S('howl', gain=0.45, rate=0.62, at=0.12), S('wolfmon', gain=0.4, at=0.3)), 0.35, 1.3))
K('fw.snarl', 'cast', lambda: mix(S('wolfman', gain=0.7, rate=0.85), whoosh(0.4, 200, 1200, 1.0, 0.7, 0.35)),
  lambda: mix(S('mnstr14', dur=0.6, gain=0.6, rate=0.9), whoosh(0.4, 200, 1200, 1.0, 0.7, 0.35)))
K('fw.land', 'big', lambda: mix(S('cstomp', gain=0.8), S('wbreak1', gain=0.45), sub(75, 30, 0.6, 0.9), S('mnstr5', dur=0.5, gain=0.35, at=0.05)))
K('fw.cast', 'cast', lambda: V(mix(S('drain', dur=0.7, gain=0.4, rate=0.8), S('wolfman', gain=0.5, rate=0.7)), 0.3))
K('fw.roarwave', 'boom', lambda: V(mix(S('wolfmon', gain=0.7, rate=0.9), whoosh(0.6, 120, 900, 0.9, 0.25, 0.6), sub(90, 40, 0.5, 0.5)), 0.25))

# ================= 타락천사: 빛 · 종 · 날개 · 창 =================
K('an.slash', 'atk', lambda: V(mix(whoosh(0.3, 500, 4000, 1.2, 0.4, 0.7), S('swish4', gain=0.45), bladecut(0.25, 0.04, 0.4, 3500, 9000), shing(2900, 0.4, 0.08, 0.05), bell(1320, 0.5, 0.08, 0.05)), 0.25))
K('an.thrust', 'atk', lambda: V(mix(whoosh(0.28, 900, 4500, 1.5, 0.25, 0.75), S('blade3', gain=0.4, rate=1.15), bladecut(0.22, 0.03, 0.4, 3500, 9000)), 0.25))
K('an.light', 'boom', lambda: V(mix(bell(660, 1.0, 0.4), whoosh(0.5, 400, 5000, 1.0, 0.25, 0.5), burst(0.3, 5000, 800, 0.3), sub(160, 70, 0.3, 0.35)), 0.35, 1.2))
K('an.block', 'atk', lambda: V(mix(S('shield8', gain=0.7), bell(1760, 0.7, 0.3, 0.01), bell(2637, 0.5, 0.15, 0.01)), 0.3))
K('an.shield', 'cast', lambda: V(mix(choir((392, 494, 587), 1.2, 'o', 0.5, fi=0.15), bell(784, 1.2, 0.35), S('magic2', dur=0.8, gain=0.25)), 0.35, 1.2))
K('an.pillar', 'boom', lambda: V(mix(S('laserL0', rate=0.6, gain=0.5), bell(523, 1.2, 0.45), burst(0.4, 3500, 400, 0.35), sub(130, 55, 0.5, 0.5)), 0.35, 1.2))
K('an.orbs', 'cast', lambda: V(mix(choir((330, 415, 494, 659), 1.4, 'a', 0.6, fi=0.3), tinkle(1.0, 8, 2000, 4500, 0.25)), 0.4, 1.4))
K('an.burst', 'big', lambda: V(mix(S('expl3', gain=0.5), bell(220, 1.6, 0.55), sub(70, 30, 0.8, 0.8), choir((147, 175, 208), 1.2, 'u', 0.3, fi=0.05)), 0.4, 1.4))
K('an.fall', 'roar', lambda: V(mix(choir((294, 349, 415), 2.0, 'a', 0.55, fi=0.05), choir((147, 175), 2.0, 'u', 0.4, fi=0.3), S('gong1', rate=0.7, gain=0.5),
                                   S('wings', dur=1.2, gain=0.35, at=0.2), S('screech', dur=1.4, gain=0.18, rate=0.6, at=0.3)), 0.45, 1.6))
K('an.break', 'boom', lambda: mix(S('glass4', rate=0.8, gain=0.6), S('shield4', gain=0.5), bell(880, 0.8, 0.25)))
K('an.blink', 'cast', lambda: V(mix(S('wings', dur=0.6, gain=0.6), whoosh(0.4, 2500, 600, 1.0, 0.3, 0.4), tinkle(0.5, 5, 3000, 6000, 0.2)), 0.3))
K('an.bolt', 'shot', lambda: V(mix(whoosh(0.3, 800, 4800, 1.3, 0.2, 0.7), bell(1046, 0.6, 0.3, 0.02), zap(2600, 900, 0.18, 0.2, kind='sin')), 0.3))
K('an.purify', 'cast', lambda: V(mix(bell(1318, 0.8, 0.4), bell(1975, 0.6, 0.25, 0.06), tinkle(0.6, 6, 3000, 6000, 0.25)), 0.35))
K('an.judge', 'boom', lambda: V(mix(S('laserL1', rate=0.55, gain=0.45), bell(392, 1.0, 0.5), sub(110, 45, 0.5, 0.55), burst(0.3, 4000, 600, 0.25)), 0.35, 1.2))
K('an.dark', 'boom', lambda: V(mix(S('weird5', rate=0.7, gain=0.5), sub(120, 40, 0.45, 0.6), choir((110, 131), 0.6, 'u', 0.3, fi=0.01, fo=0.3)), 0.3))
K('an.spears', 'cast', lambda: V(mix(S('wings', dur=0.8, gain=0.5), choir((220, 262, 330), 1.0, 'a', 0.35, fi=0.15), S('unsh4', gain=0.35, at=0.1)), 0.35))
K('an.spear', 'shot', lambda: mix(whoosh(0.3, 700, 4200, 1.4, 0.15, 0.7), S('wbreak3', dur=0.25, gain=0.3, at=0.12), bladecut(0.2, 0.02, 0.3)))
K('an.wing', 'boom', lambda: V(mix(S('wings', dur=1.0, gain=0.7), whoosh(0.7, 200, 1500, 0.9, 0.3, 0.6), sub(90, 40, 0.4, 0.4)), 0.3))

# ================= 거대 버섯마귀: 포자 · 진흙 · 둔중 =================
K('shk.bomb', 'boom', lambda: mix(S('mud4', gain=0.7), burst(0.5, 600, gain=0.55), hiss(0.6, 2500, 0.3, 0.05, fi=0.01), sub(85, 35, 0.6, 0.8)),
  lambda: mix(S('mud2', gain=0.7), burst(0.5, 600, gain=0.55), hiss(0.6, 2500, 0.3, 0.05, fi=0.01), sub(80, 32, 0.6, 0.8)))
K('shk.cast', 'cast', lambda: mix(S('troll2', rate=0.7, gain=0.7), S('bubloop', dur=0.8, gain=0.35, rate=0.7, fo=0.3)))
K('shk.ring', 'boom', lambda: mix(S('mud5', rate=0.8, gain=0.6), hiss(0.5, 2000, 0.45, fi=0.01), sub(100, 45, 0.4, 0.5)))
K('shk.spike', 'boom', lambda: mix(S('rbrk2', rate=0.8, gain=0.5), S('squish4', gain=0.5), sub(110, 50, 0.3, 0.45)))
K('shk.roar', 'roar', lambda: V(mix(S('troll1', rate=0.62, gain=0.8), S('troll2', rate=0.55, gain=0.5, at=0.3), S('mud2', gain=0.4, at=0.05), drone(44, 1.4, 0.25, lp=400)), 0.3, 1.1, 3000))
K('shk.break', 'boom', lambda: mix(S('squishpop', rate=0.7, gain=0.7), S('mnstr9', rate=0.7, gain=0.5, at=0.08), hiss(0.5, 2500, 0.3, fi=0.01)))
K('shk.spray', 'shot', lambda: mix(S('spit2', rate=0.8, gain=0.6), hiss(0.35, 1800, 0.45, fi=0.01, fo=0.2), burst(0.15, 900, gain=0.3)))
K('shk.stomp', 'boom', lambda: mix(S('cstomp', gain=0.8), S('mud4', gain=0.45), sub(70, 30, 0.5, 0.8)))

# ================= 이독버섯: 독 · 거품 · 산 =================
K('tox.cast', 'cast', lambda: mix(S('burble', rate=0.8, gain=0.7), S('bubloop', dur=0.9, gain=0.4, fo=0.3), hiss(0.8, 3000, 0.2, fi=0.3)))
K('tox.throw', 'shot', lambda: mix(S('spit1', rate=0.8, gain=0.7), S('wslime4', gain=0.4)))
K('tox.splat', 'boom', lambda: mix(S('splat', gain=0.7), S('wslime13', gain=0.5), hiss(0.7, 3500, 0.35, 0.05, fi=0.02)))
K('tox.pop', 'atk', lambda: mix(S('squishpop', gain=0.7), hiss(0.35, 3500, 0.3, fi=0.01)))
K('tox.gas', 'big', lambda: V(mix(burst(0.7, 1200, 200, 0.6), hiss(1.2, 1500, 0.55, fi=0.02, fo=0.6), S('wbreak1', gain=0.4), sub(80, 35, 0.6, 0.7)), 0.25, 1.0))
K('tox.burp', 'cast', lambda: mix(S('burble', rate=0.6, gain=0.7), S('bubble3', rate=0.6, gain=0.4, at=0.1), sub(90, 45, 0.4, 0.4)))
K('tox.roar', 'roar', lambda: V(mix(S('yucky4', rate=0.6, gain=0.8), S('burble', rate=0.6, gain=0.5, at=0.2), hiss(1.4, 2000, 0.3, 0.2, fi=0.3)), 0.3, 1.1))
K('tox.dash', 'cast', lambda: mix(S('yucky6', rate=0.85, dur=0.7, gain=0.6), whoosh(0.55, 200, 1600, 1.0, 0.3, 0.6), S('wslime8', gain=0.35)))

# ================= 해군 제독: 닻 · 대포 · 배의 종 =================
K('adm.swing', 'atk', lambda: mix(whoosh(0.4, 120, 900, 0.9, 0.5, 0.8), S('chain2', gain=0.45), S('mslam', gain=0.45, at=0.18)))
K('adm.chain', 'cast', lambda: mix(S('winch7', dur=1.0, gain=0.6), S('chain3', gain=0.45)))
K('adm.throw', 'shot', lambda: mix(S('chain1', gain=0.6), whoosh(0.4, 200, 1200, 1.0, 0.25, 0.6)))
K('adm.anchor', 'boom', lambda: mix(S('mslam', gain=0.7), S('splash3', gain=0.5), sub(80, 35, 0.5, 0.7), S('chain2', gain=0.3, at=0.05)))
K('adm.bell', 'cast', lambda: V(mix(S('bellH0', rate=0.8, gain=0.6), S('ghmoan5', dur=1.0, gain=0.35, rate=0.9)), 0.4, 1.2))
K('adm.cannon', 'boom', lambda: mix(S('cannonf', dur=1.2, gain=0.85), sub(70, 35, 0.5, 0.5)))
K('adm.wood', 'atk', lambda: mix(S('rbrk2', gain=0.5), burst(0.25, 2500, 300, 0.4)))
K('adm.call', 'cast', lambda: V(mix(S('bellH1', gain=0.55), S('bellH1', gain=0.4, at=0.35), S('ghmoan5', dur=1.1, gain=0.35, rate=0.75)), 0.35, 1.2))
K('adm.sweep', 'boom', lambda: mix(S('winch7', st=0.2, dur=0.7, gain=0.5), whoosh(0.6, 150, 1100, 0.8, 0.4, 0.6), S('splash5', gain=0.45, at=0.15)))
K('adm.roar', 'roar', lambda: V(mix(S('ghmoan1', dur=1.4, rate=0.7, gain=0.65), S('bellH0', rate=0.6, gain=0.45), S('cannonf', dur=1.2, gain=0.35, at=0.35)), 0.35, 1.3))
K('adm.blast', 'boom', lambda: mix(S('cannonh', dur=1.0, gain=0.8), sub(75, 32, 0.5, 0.6)))

# ================= 타락한 어인왕: 물 · 삼지창 =================
K('kg.mirror', 'atk', lambda: mix(S('glass1', gain=0.5), S('splash9', gain=0.5)))
K('kg.trident', 'cast', lambda: V(mix(shing(1400, 0.8, 0.35), S('splash1', gain=0.5, rate=0.8), whoosh(0.5, 300, 2000, 1.0, 0.5, 0.4)), 0.3))
K('kg.cast', 'cast', lambda: V(mix(S('waterflow', dur=1.0, gain=0.55, fi=0.2), S('bubble1', gain=0.4), S('ghmoan5', dur=0.9, gain=0.25, rate=1.1)), 0.3))
K('kg.splash', 'boom', lambda: mix(S('splash5', gain=0.7), sub(90, 40, 0.4, 0.5)), lambda: mix(S('splash7', gain=0.7), sub(90, 40, 0.4, 0.5)))
K('kg.geyser', 'boom', lambda: mix(S('splash1', gain=0.65, rate=0.8), hiss(0.7, 1500, 0.35, fi=0.02, fo=0.4), sub(100, 45, 0.4, 0.5)))
K('kg.whirl', 'cast', lambda: V(mix(S('bubloop', dur=1.2, gain=0.6, fi=0.2), whoosh(1.0, 200, 1200, 0.8, 0.6, 0.5)), 0.3))
K('kg.slam', 'big', lambda: V(mix(S('cannonm', gain=0.7), S('splash3', gain=0.5), sub(70, 30, 0.7, 0.9)), 0.25, 1.0))
K('kg.roar', 'roar', lambda: V(mix(S('croar3', rate=0.7, gain=0.6), S('waterloop', dur=1.6, gain=0.4, fi=0.2), S('bubble3', rate=0.6, gain=0.35, at=0.3), whale(85, 1.6, 0.3)), 0.35, 1.3))
K('kg.wave', 'boom', lambda: mix(S('splash7', gain=0.6, rate=0.85), whoosh(0.6, 150, 1000, 0.8, 0.3, 0.5)))

# ================= 백곰 마왕: 얼음 · 눈보라 · 곰 =================
K('bear.ice', 'atk', lambda: mix(S('ice4', gain=0.6), S('rbrk2', rate=1.2, gain=0.3)))
K('bear.freeze', 'cast', lambda: V(mix(S('freeze', dur=1.2, gain=0.6), tinkle(0.8, 10, 3000, 7000, 0.3)), 0.35))
K('bear.icebreak', 'boom', lambda: mix(S('ice33', gain=0.65), sub(100, 45, 0.35, 0.45)), lambda: mix(S('ice1', gain=0.65), sub(100, 45, 0.35, 0.45)))
K('bear.cast', 'cast', lambda: mix(S('bear2', gain=0.65, rate=0.9), S('ice4', gain=0.3, at=0.2), S('wind2', dur=0.9, gain=0.3, fi=0.2)))
K('bear.slam', 'big', lambda: mix(S('cstomp', gain=0.7), S('ice33', gain=0.5), sub(70, 28, 0.7, 0.9), S('bear1', dur=0.5, gain=0.3, rate=0.85)))
K('bear.spear', 'shot', lambda: mix(whoosh(0.3, 700, 4000, 1.3, 0.3, 0.6), S('ice1', gain=0.3, rate=1.3, at=0.1)))
K('bear.wind', 'cast', lambda: V(mix(S('wind1', dur=1.6, gain=0.7, fi=0.25, fo=0.5), S('windloop', dur=1.6, gain=0.4, fi=0.3, fo=0.6)), 0.3))
K('bear.paw', 'boom', lambda: mix(S('bear1', dur=0.6, gain=0.6), whoosh(0.3, 200, 1500, 1.0, 0.5, 0.5), S('cstomp', gain=0.5, at=0.12), S('ice4', gain=0.3, at=0.13)))
K('bear.bump', 'atk', lambda: mix(S('ice1', gain=0.5, rate=0.8), S('cstomp', gain=0.5), sub(90, 40, 0.3, 0.4)))
K('bear.roar', 'roar', lambda: V(mix(S('bear2', rate=0.72, gain=0.8), S('bear1', rate=0.62, gain=0.5, at=0.25), S('wind1', dur=1.6, gain=0.35, fi=0.3), sub(60, 30, 1.0, 0.4)), 0.3, 1.2))

# ================= 마하칼 루드라: 싱잉볼 · 진언 · 얼음 연꽃 =================
K('rud.bell', 'cast', lambda: V(mix(bowl(293, 2.0, 0.6), bowl(440, 1.6, 0.3, 0.05)), 0.35, 1.4))
K('rud.karma', 'big', lambda: V(mix(S('gong2', rate=0.75, gain=0.7), bowl(147, 2.0, 0.5), S('ice33', gain=0.4), sub(70, 30, 0.9, 0.9)), 0.4, 1.6))
K('rud.silence', 'cast', lambda: V(mix(bowl(311, 1.4, 0.5), bowl(330, 1.4, 0.5), hiss(1.0, 5000, 0.2, fi=0.3)), 0.4, 1.4))
K('rud.lotus', 'boom', lambda: V(mix(S('ice1', gain=0.6), bowl(587, 1.2, 0.35), tinkle(0.8, 8, 2500, 6000, 0.3), sub(110, 50, 0.3, 0.4)), 0.35, 1.2))
K('rud.beads', 'cast', lambda: V(mix(S('boner5', gain=0.5), S('boner3', gain=0.4, at=0.08), S('boner8', gain=0.4, at=0.16), bowl(220, 1.4, 0.4, 0.05)), 0.35, 1.2))
K('rud.chant', 'cast', lambda: V(mix(choir((110, 165), 1.6, 'o', 0.55, fi=0.2), bowl(220, 1.6, 0.35), drone(55, 1.6, 0.2, lp=300)), 0.4, 1.4))
K('rud.spike', 'boom', lambda: mix(S('ice4', gain=0.6, rate=0.85), S('rbrk2', gain=0.35), sub(110, 50, 0.3, 0.45)))
K('rud.claw', 'atk', lambda: mix(whoosh(0.28, 400, 3500, 1.2, 0.4, 0.7), S('ice1', gain=0.35, rate=1.2, at=0.08), S('mnstr9', dur=0.35, gain=0.3, rate=0.9)))
K('rud.roar', 'roar', lambda: V(mix(S('gong1', rate=0.6, gain=0.6), choir((98, 147, 196), 2.0, 'a', 0.5, fi=0.1), S('croar3', rate=0.65, gain=0.45, at=0.2), bowl(196, 2.0, 0.3)), 0.45, 1.6))

# ================= 영벌의 화염죄수: 쇠사슬 · 불 · 비명 =================
K('cv.chain', 'shot', lambda: mix(S('chain1', gain=0.6), S('chain3', gain=0.35, at=0.08), whoosh(0.4, 250, 1600, 1.0, 0.3, 0.5)))
K('cv.bind', 'atk', lambda: mix(S('lockopen', st=0.4, gain=0.5), S('chain2', gain=0.6), S('mclose', gain=0.45)))
K('cv.burst', 'boom', lambda: V(mix(S('spfire6', gain=0.6), S('ghmoan5', dur=0.7, gain=0.35, rate=0.7), sub(90, 40, 0.5, 0.6)), 0.3))
K('cv.cast', 'cast', lambda: mix(S('winch7', dur=0.9, gain=0.5), S('mnstr14', dur=0.7, gain=0.5, rate=0.8)))
K('cv.atone', 'roar', lambda: V(mix(S('ghmoan1', dur=1.4, rate=0.85, gain=0.6), choir((147, 156, 175), 1.3, 'u', 0.35, fi=0.1), S('fire1', dur=1.2, gain=0.3, fi=0.2)), 0.4, 1.3))
K('cv.furnace', 'cast', lambda: V(mix(S('thruster', dur=1.2, gain=0.5, fi=0.25, fo=0.5), S('fireball', dur=1.0, gain=0.4), sub(60, 40, 1.0, 0.3)), 0.25))
K('cv.swing', 'atk', lambda: mix(whoosh(0.4, 150, 1100, 0.9, 0.45, 0.8), S('chain2', gain=0.5), S('flame', gain=0.4, at=0.12)))
K('cv.roar', 'roar', lambda: V(mix(S('chain3', gain=0.6), S('mclose', rate=0.7, gain=0.5, at=0.05), S('croar2', rate=0.7, gain=0.6, at=0.15), S('spfire4', gain=0.45, at=0.25)), 0.35, 1.3))
K('cv.slam', 'big', lambda: mix(S('cstomp', gain=0.7), S('spfire2', gain=0.5), S('chain2', gain=0.35), sub(75, 30, 0.6, 0.8)))
K('cv.aim', 'cast', lambda: mix(S('chain3', gain=0.45), S('flame', gain=0.5, rate=0.8), S('mnstr5', dur=0.5, gain=0.4, rate=0.85)))

# ================= 불구렁이: 땅 · 용암 · 쉿 =================
K('sn.crack', 'boom', lambda: mix(S('rbrk1', gain=0.6), S('flame', gain=0.45), sub(90, 40, 0.4, 0.55)))
K('sn.dig', 'cast', lambda: mix(S('bould_m', gain=0.6), S('cavein', dur=1.0, gain=0.4, fo=0.4), hiss(0.8, 3500, 0.35, fi=0.1, fo=0.4)))
K('sn.inhale', 'cast', lambda: V(mix(whoosh(1.0, 2500, 250, 0.9, 0.85, 0.6), S('breath', rev=True, gain=0.5, rate=0.7), S('thruster', dur=0.9, gain=0.25, fi=0.4)), 0.25))
K('sn.hiss', 'cast', lambda: mix(hiss(1.0, 4000, 0.6, fi=0.05, fo=0.5), S('flame', gain=0.35, rate=0.8)))
K('sn.bite', 'atk', lambda: mix(jaw(1.0, rate=1.1), hiss(0.3, 4500, 0.35, fi=0.01, fo=0.15)))
K('sn.emerge', 'big', lambda: V(mix(S('rbrk1', gain=0.6), S('spfire6', gain=0.55), S('cavein', dur=0.8, gain=0.4), sub(70, 28, 0.8, 0.9), hiss(0.6, 3500, 0.3, 0.1, fi=0.05)), 0.25, 1.0))
K('sn.roar', 'roar', lambda: V(mix(hiss(1.6, 2500, 0.55, fi=0.1, fo=0.6), S('roar05', rate=0.7, gain=0.6), S('fireball', dur=1.4, gain=0.4, at=0.15), drone(40, 1.6, 0.25, lp=300)), 0.3, 1.3))
K('sn.pillar', 'boom', lambda: mix(S('thruster', dur=0.9, gain=0.6, fo=0.4), S('flame', gain=0.5), sub(100, 45, 0.4, 0.45)))
K('sn.spit', 'shot', lambda: mix(S('spfire1', dur=0.7, gain=0.6), hiss(0.3, 4000, 0.3, fi=0.01)))
K('sn.slam', 'big', lambda: mix(S('cstomp', gain=0.7), S('rbrk1', gain=0.45), sub(70, 28, 0.7, 0.9)))
K('sn.hit', 'atk', lambda: mix(S('thud2', gain=0.6), hiss(0.25, 4000, 0.35, fi=0.01)))
K('sn.break', 'boom', lambda: mix(S('glass6', rate=0.6, gain=0.45), S('roar04', rate=1.2, gain=0.45), hiss(0.6, 3000, 0.3, fi=0.01)))

# ================= 지옥의 화염 호랑이: 큰 고양이 · 불꽃 질주 =================
K('tg.quake', 'big', lambda: V(mix(S('cavein', dur=1.4, gain=0.6), sub(55, 25, 1.2, 1.0), burst(0.8, 400, gain=0.5), S('roar06', rate=0.8, gain=0.35, at=0.1)), 0.25, 1.2))
K('tg.stun', 'cast', lambda: mix(S('roar04', rate=1.25, gain=0.5), tinkle(0.6, 6, 1500, 3500, 0.3, d=0.12)))
K('tg.claw', 'atk', lambda: mix(whoosh(0.28, 400, 3500, 1.2, 0.45, 0.7), S('spfire1', dur=0.35, gain=0.35), S('roar06', dur=0.35, gain=0.3, rate=1.15)),
  lambda: mix(whoosh(0.28, 380, 3200, 1.2, 0.45, 0.7), S('flame', gain=0.35), S('roar04', dur=0.35, gain=0.3, rate=1.2)))
K('tg.guard', 'cast', lambda: mix(S('roar05', rate=0.8, dur=0.9, gain=0.6), S('fire1', dur=0.9, gain=0.4, fi=0.1)))
K('tg.roar', 'roar', lambda: V(mix(S('roar06', rate=0.85, gain=0.8), S('roar04', rate=0.7, gain=0.45, at=0.15), S('thruster', dur=1.4, gain=0.35, fi=0.2, fo=0.6), sub(55, 30, 1.0, 0.4)), 0.3, 1.3))
K('tg.snarl', 'cast', lambda: mix(S('roar04', rate=1.0, gain=0.6), S('flame', gain=0.35, at=0.1)))
K('tg.dash', 'cast', lambda: mix(S('fireball', dur=0.9, gain=0.55), whoosh(0.6, 200, 2200, 0.9, 0.35, 0.6)))
K('tg.step', 'tick', lambda: mix(S('flame', dur=0.3, gain=0.6, rate=1.2), sub(90, 45, 0.15, 0.4)))
K('tg.burst', 'boom', lambda: V(mix(S('spfire6', gain=0.6), S('expl4', gain=0.5), sub(85, 35, 0.5, 0.65)), 0.25))
K('tg.grab', 'big', lambda: mix(S('roar06', rate=0.9, gain=0.6), S('wbreak1', gain=0.5, at=0.05), S('cstomp', gain=0.5)))
K('tg.slam', 'big', lambda: V(mix(S('cstomp', gain=0.8), S('expl3', gain=0.45), S('spfire2', gain=0.4), sub(60, 25, 0.9, 1.0)), 0.25, 1.1))

# ================= 릴세르카: 얼음 무도회 · 유리 · 오르골 =================
def musicbox(notes, step=0.16, d=0.5, g=0.5):
    return mix(*[bell(f, d * 2, g * (0.9 ** i), i * step, [(1, 1, 0.6), (2.0, 0.3, 0.3), (3.0, 0.1, 0.15), (4.2, 0.1, 0.1)]) for i, f in enumerate(notes)])


K('lil.reflect', 'atk', lambda: V(mix(S('glass1', rate=1.2, gain=0.4), bell(2093, 0.4, 0.35), zap(2800, 1400, 0.15, 0.2, kind='sin')), 0.3))
K('lil.mirror', 'big', lambda: V(mix(S('glass4', gain=0.7), S('glass6', gain=0.5, at=0.1), whoosh(1.0, 1500, 7000, 0.8, 0.2, 0.35), tinkle(1.2, 14, 2500, 7000, 0.3)), 0.4, 1.4))
K('lil.cast', 'cast', lambda: V(mix(musicbox([1175, 1397, 1760, 2349], 0.1, 0.35, 0.45), S('freeze', dur=0.8, gain=0.3, rate=1.2)), 0.4, 1.2))
K('lil.spin', 'cast', lambda: V(mix(whoosh(0.8, 600, 4500, 0.8, 0.5, 0.6), tinkle(0.8, 10, 3000, 7000, 0.3), musicbox([1760, 1397, 1175], 0.12, 0.3, 0.25)), 0.35))
K('lil.chand', 'cast', lambda: V(mix(S('chain1', rate=0.8, gain=0.4), tinkle(1.0, 16, 2000, 6000, 0.45), S('ding2', dur=1.0, gain=0.3, rate=1.4)), 0.4, 1.2))
K('lil.blink', 'cast', lambda: V(mix(whoosh(0.4, 3000, 900, 1.0, 0.3, 0.5), tinkle(0.5, 8, 3000, 7000, 0.35)), 0.35))
K('lil.waltz', 'roar', lambda: V(mix(musicbox([587, 740, 880, 740, 880, 1175], 0.18, 0.6, 0.55), choir((294, 370, 440), 1.6, 'o', 0.3, fi=0.2)), 0.45, 1.6))
K('lil.freeze', 'atk', lambda: mix(S('freeze', dur=0.7, gain=0.6, rate=1.1), S('ice1', gain=0.4, at=0.05)))
K('lil.fan', 'atk', lambda: mix(whoosh(0.3, 600, 4500, 1.3, 0.4, 0.65), S('ice4', dur=0.4, gain=0.35, rate=1.3, at=0.06), tinkle(0.3, 5, 3500, 7000, 0.2)))
K('lil.ball', 'long', lambda: V(mix(musicbox([440, 554, 659, 880, 659, 554, 440, 330], 0.2, 0.7, 0.5), choir((220, 277, 330), 2.2, 'a', 0.4, fi=0.3), S('wind1', dur=1.8, gain=0.25, fi=0.4)), 0.45, 1.8))
K('lil.turn', 'cast', lambda: V(musicbox([1319, 988, 784], 0.09, 0.3, 0.5), 0.35))
K('lil.crash', 'boom', lambda: V(mix(S('glass6', gain=0.65), S('chain2', gain=0.4), S('mfall2', gain=0.35), sub(90, 40, 0.4, 0.5)), 0.35, 1.1))

# ================= 파리지옥 마왕: 물어뜯는 식물 · 유혹 · 피 =================
K('vf.charm', 'cast', lambda: V(mix(S('pixie', rate=0.8, dur=0.8, gain=0.45), heartbeat(0.6), bell(1568, 0.6, 0.2, 0.05)), 0.35))
K('vf.chomp', 'atk', lambda: mix(jaw(1.0, rate=0.85), S('wbreak3', gain=0.4)),
  lambda: mix(jaw(1.0, rate=0.8), S('wbreak1', gain=0.4)))
K('vf.skull', 'atk', lambda: mix(S('bones2', dur=0.4, gain=0.5), S('squishpop', gain=0.5), sub(110, 45, 0.25, 0.4)))
K('vf.cast', 'cast', lambda: mix(S('burble', rate=0.75, gain=0.6), S('cslime1', rate=0.8, gain=0.4, at=0.15)))
K('vf.lure', 'cast', lambda: V(mix(S('pixie', rate=0.7, gain=0.45), choir((523, 659), 1.0, 'o', 0.3, fi=0.2), heartbeat(0.5, 0.2)), 0.4, 1.2))
K('vf.trap', 'cast', lambda: mix(S('mclose', rate=0.8, gain=0.5), S('cslime4', gain=0.4), S('troll2', rate=1.2, dur=0.6, gain=0.35)))
K('vf.vomit', 'cast', lambda: mix(S('burble', rate=0.7, gain=0.6), S('bones2', gain=0.5, at=0.2)))
K('vf.spore', 'shot', lambda: mix(S('spit2', gain=0.55, rate=0.9), burst(0.12, 1500, gain=0.3)))
K('vf.roar', 'roar', lambda: V(mix(S('yucky6', rate=0.6, gain=0.7), jaw(0.7, 0.3, 0.7), S('cslime2', rate=0.6, gain=0.4, at=0.1), heartbeat(0.45, 0.5)), 0.35, 1.2))

# ================= 원예의 여왕: 덩굴 · 뿌리 · 포자 =================
K('qn.root', 'atk', lambda: mix(S('rbrk2', gain=0.55), S('squish1', gain=0.35), sub(110, 50, 0.25, 0.4)))
K('qn.sack', 'boom', lambda: mix(S('splat', gain=0.6), hiss(0.6, 2200, 0.4, fi=0.01), sub(90, 40, 0.4, 0.55)))
K('qn.pop', 'atk', lambda: mix(S('squishpop', gain=0.6, rate=0.85), hiss(0.3, 3000, 0.3, fi=0.01)))
K('qn.cast', 'cast', lambda: V(mix(S('magic7', dur=0.9, gain=0.45, rate=0.85), S('cslime1', gain=0.3), hiss(0.6, 5000, 0.15, fi=0.2)), 0.35))
K('qn.spore', 'shot', lambda: mix(S('spit1', gain=0.5, rate=1.1), burst(0.1, 2000, gain=0.25)))
K('qn.acid', 'atk', lambda: mix(S('splash9', gain=0.5), hiss(0.6, 3500, 0.4, 0.05, fi=0.02)))
K('qn.lash', 'atk', lambda: mix(whoosh(0.25, 500, 4000, 1.3, 0.6, 0.7), S('wbreak3', dur=0.25, gain=0.45, at=0.16), burst(0.06, 6000, 1500, 0.4, at=0.17)))
K('qn.bloom', 'roar', lambda: V(mix(choir((349, 440, 523, 659), 2.0, 'a', 0.45, fi=0.3), S('magic2', gain=0.35), S('yucky4', rate=0.8, gain=0.3, at=0.4), tinkle(1.2, 10, 2000, 5000, 0.2)), 0.45, 1.6))

# ================= 영원의 온실주 (챌린지) =================
K('grn.roar', 'roar', lambda: V(mix(choir((185, 233, 277), 2.0, 'o', 0.45, fi=0.2), S('glass6', gain=0.35, at=0.1), S('yucky4', rate=0.7, gain=0.35, at=0.3)), 0.45, 1.6))
K('grn.bloom', 'boom', lambda: V(mix(S('magic5', rate=0.7, dur=0.9, gain=0.5), S('glass3', rate=0.8, gain=0.35), sub(100, 45, 0.35, 0.45)), 0.35))
K('grn.cast', 'cast', lambda: V(mix(choir((370, 466), 0.9, 'o', 0.35, fi=0.15), tinkle(0.6, 6, 2500, 5000, 0.25)), 0.4))
K('grn.pollen', 'cast', lambda: V(mix(hiss(0.9, 4500, 0.4, fi=0.3, fo=0.4), tinkle(0.9, 10, 3000, 7000, 0.35), bowl(659, 0.9, 0.2)), 0.4))
K('grn.lash', 'atk', lambda: mix(whoosh(0.25, 500, 4000, 1.3, 0.6, 0.7), S('wbreak1', dur=0.25, gain=0.4, at=0.16)))
K('grn.glass', 'boom', lambda: mix(S('glass3', gain=0.6), S('freeze', dur=0.5, gain=0.25, rate=1.3)))
K('grn.pop', 'boom', lambda: mix(S('squishpop', rate=0.8, gain=0.6), sub(110, 45, 0.3, 0.45), hiss(0.4, 3000, 0.25, fi=0.01)))

# ================= 촉수마왕 (챌린지) =================
K('ab.roar', 'roar', lambda: V(mix(S('dgrowl', dur=1.8, gain=0.7, rate=0.85), S('cslime2', rate=0.6, gain=0.4, at=0.2), drone(38, 1.6, 0.3, lp=350)), 0.35, 1.3))
K('ab.slam', 'boom', lambda: mix(S('splat', rate=0.8, gain=0.6), S('wbreak1', gain=0.4), sub(80, 35, 0.5, 0.65)))
K('ab.cast', 'cast', lambda: mix(S('cslime4', rate=0.7, gain=0.5), S('yucky6', dur=0.7, gain=0.4, rate=0.8)))
K('ab.lash', 'atk', lambda: mix(whoosh(0.25, 300, 2500, 1.1, 0.5, 0.6), S('wslime8', gain=0.45, at=0.12)))
K('ab.drop', 'boom', lambda: mix(S('splat', gain=0.6), S('cslime2', gain=0.35), sub(90, 40, 0.4, 0.5)))

# ================= 무한의 삼위일체 (챌린지): 룬 · 차원 =================
K('tri.spawn', 'roar', lambda: V(mix(choir((110, 165, 220), 1.8, 'u', 0.45, fi=0.15), S('porta', gain=0.4, rate=0.7), bowl(220, 1.8, 0.3), drone(55, 1.8, 0.25, lp=400)), 0.45, 1.6))
K('tri.cast', 'cast', lambda: V(mix(S('spell02', gain=0.5, rate=0.8), bowl(440, 0.9, 0.25)), 0.35))
K('tri.dash', 'atk', lambda: mix(whoosh(0.4, 300, 3000, 1.0, 0.3, 0.7), zap(900, 200, 0.3, 0.25)))
K('tri.rune', 'boom', lambda: V(mix(S('spell01', gain=0.5, rate=0.8), sub(110, 45, 0.4, 0.55), burst(0.3, 2500, 500, 0.3)), 0.3))
K('tri.bomb', 'boom', lambda: mix(S('expl4', gain=0.6), sub(90, 38, 0.45, 0.6)))
K('tri.break', 'cast', lambda: V(mix(S('glass4', rate=0.8, gain=0.55), bowl(330, 1.0, 0.3), S('timestop', st=0.5, dur=0.9, gain=0.3)), 0.4))
K('tri.phase', 'roar', lambda: V(mix(S('timestop', dur=1.6, gain=0.5, fi=0.05), choir((98, 147), 1.6, 'u', 0.4, fi=0.2), sub(55, 30, 1.2, 0.4)), 0.4, 1.4))
K('tri.hit', 'atk', lambda: mix(S('rbrk2', rate=1.1, gain=0.45), zap(1500, 400, 0.15, 0.2, kind='sin')))

# ================= 심해의 시체고래: 고래 울음 · 바다 · 뼈 =================
K('whl.moan', 'cast', lambda: V(mix(whale(62, 1.8, 0.7), S('ghmoan1', dur=1.6, gain=0.3, rate=0.7, fi=0.2)), 0.45, 1.6))
K('whl.vortex', 'cast', lambda: V(mix(S('bubloop', dur=1.4, gain=0.55, fi=0.2), whoosh(1.4, 150, 900, 0.7, 0.7, 0.5), whale(55, 1.4, 0.35)), 0.35, 1.2))
K('whl.dive', 'cast', lambda: V(mix(S('splash1', gain=0.6, rate=0.7), whale(70, 1.2, 0.4, 0.1), S('bubble1', rate=0.6, gain=0.4, at=0.4)), 0.35))
K('whl.breath', 'boom', lambda: V(mix(S('waterflow', dur=0.9, gain=0.55, fi=0.05), whoosh(0.8, 250, 1600, 0.8, 0.25, 0.5), whale(80, 0.9, 0.3)), 0.3))
K('whl.bones', 'boom', lambda: mix(S('dbreak9', gain=0.6), S('bones2', dur=0.5, gain=0.45), S('splash9', gain=0.35)))
K('whl.slam', 'big', lambda: V(mix(S('cannonm', gain=0.7), S('dbreak6', gain=0.45), sub(55, 22, 1.0, 1.0)), 0.3, 1.2))
K('whl.roar', 'long', lambda: V(mix(whale(52, 2.2, 0.8), S('deeproar', dur=2.0, gain=0.4, rate=0.8), S('waterloop', dur=2.0, gain=0.25, fi=0.4)), 0.45, 1.8))
K('whl.bite', 'atk', lambda: mix(jaw(1.0, rate=0.65), S('dbreak1', gain=0.4), S('splash9', gain=0.3)))
K('whl.emerge', 'big', lambda: V(mix(S('splash3', gain=0.7, rate=0.8), S('cannonm', gain=0.45), whale(65, 1.0, 0.4), sub(65, 26, 0.8, 0.9)), 0.3, 1.2))
K('whl.warn', 'cast', lambda: V(mix(whale(90, 1.0, 0.5), S('bellH1', rate=0.7, gain=0.35)), 0.4))
K('whl.wave', 'big', lambda: V(mix(S('splash7', gain=0.7, rate=0.75), S('splash5', gain=0.5, at=0.15), whoosh(1.2, 120, 900, 0.7, 0.25, 0.6), sub(60, 25, 0.9, 0.7)), 0.3, 1.2))

# ================= 검 도깨비 마왕: 칼 · 징 · 귀신 =================
K('dok.guard', 'cast', lambda: V(mix(S('unsh4', gain=0.6), S('gong2', rate=1.1, gain=0.35, at=0.1)), 0.35))
K('dok.draw', 'cast', lambda: mix(S('unsh1', gain=0.7, rate=1.1), whoosh(0.35, 1500, 5000, 1.3, 0.7, 0.3)))
K('dok.wave', 'boom',
  lambda: V(mix(whoosh(0.5, 300, 3600, 1.0, 0.3, 0.8), S('swish3', gain=0.5), bladecut(0.25, 0.04, 0.4, 3200, 8000), shing(2100, 0.4, 0.1, 0.05, 0.6)), 0.25),
  lambda: V(mix(whoosh(0.5, 280, 3200, 1.0, 0.3, 0.8), S('swish6', gain=0.5), bladecut(0.25, 0.04, 0.4, 3000, 7800), shing(1980, 0.4, 0.1, 0.05, 0.6)), 0.25))
K('dok.gong', 'cast', lambda: V(mix(S('gong1', gain=0.7), S('gong2', rate=0.7, gain=0.4, at=0.25), sub(70, 40, 0.8, 0.3)), 0.4, 1.4))
K('dok.cast', 'cast', lambda: V(mix(S('unsh3', gain=0.5), S('unsh4', gain=0.4, at=0.12), S('ding1', dur=1.0, gain=0.3, rate=1.3)), 0.35))
K('dok.roar', 'roar', lambda: V(mix(S('mnstr14', rate=0.7, gain=0.7), S('gong1', rate=0.8, gain=0.5, at=0.1), S('clash2', rate=0.7, gain=0.35, at=0.35)), 0.35, 1.3))
K('dok.counter', 'atk', lambda: V(mix(S('clash4', gain=0.65), S('clash2', gain=0.45, at=0.08), shing(2600, 0.5, 0.2)), 0.25))
K('dok.dash', 'atk', lambda: mix(whoosh(0.28, 1200, 6000, 1.4, 0.15, 0.8), S('blade3', gain=0.5, rate=1.2), bladecut(0.22, 0.04, 0.45, 3500, 9500)))
K('dok.slash', 'atk', lambda: mix(whoosh(0.25, 400, 3600, 1.3, 0.4, 0.75), S('blade1', gain=0.45), bladecut(0.2, 0.04, 0.35)),
  lambda: mix(whoosh(0.25, 380, 3300, 1.3, 0.4, 0.75), S('blade3', gain=0.45), bladecut(0.2, 0.04, 0.35)))
K('dok.rain', 'boom', lambda: mix(S('clash8', gain=0.5, rate=0.85), S('rbrk2', gain=0.35), sub(110, 50, 0.25, 0.4)))
K('dok.spin', 'atk', lambda: mix(whoosh(0.45, 300, 3000, 1.0, 0.5, 0.75), S('swish1', dur=0.4, gain=0.4)))
K('dok.parry', 'atk', lambda: mix(S('clash2', gain=0.6, rate=1.1), shing(2900, 0.3, 0.15)))

# ================= 업경의 심판수 반업수: 거울 · 판결 =================
K('byu.judge', 'cast', lambda: V(mix(S('bellH0', rate=0.65, gain=0.6), S('mslam', rate=0.6, gain=0.4), bowl(196, 1.2, 0.3)), 0.4, 1.4))
K('byu.cast', 'cast', lambda: V(mix(S('glass3', rate=0.5, gain=0.35, rev=True), bowl(392, 1.0, 0.35), tinkle(0.8, 6, 2000, 5000, 0.2)), 0.4, 1.2))
K('byu.blade', 'boom', lambda: mix(S('unsh4', rate=0.8, gain=0.5), S('rbrk2', gain=0.4), bladecut(0.25, 0, 0.4), shing(1900, 0.4, 0.08)))
K('byu.gaze', 'cast', lambda: V(mix(S('laserbeam', dur=1.0, gain=0.4, rate=0.7, fi=0.2), S('ghcry1', dur=0.9, gain=0.3, rate=0.6)), 0.35))
K('byu.shard', 'boom', lambda: mix(S('glass1', rate=0.85, gain=0.5), tinkle(0.5, 6, 2500, 6000, 0.3), sub(120, 55, 0.25, 0.35)))
K('byu.break', 'roar', lambda: V(mix(S('glass4', gain=0.65), S('glass6', rate=0.8, gain=0.5, at=0.15), S('croar2', rate=0.7, gain=0.45, at=0.25), sub(60, 28, 1.0, 0.5)), 0.4, 1.4))
K('byu.swipe', 'atk', lambda: mix(whoosh(0.28, 350, 3000, 1.2, 0.45, 0.7), S('mnstr9', dur=0.35, gain=0.3, rate=0.8), S('glass1', dur=0.3, gain=0.2, rate=1.2, at=0.1)))
K('byu.beam', 'boom', lambda: V(mix(S('laserL1', rate=0.65, gain=0.55), S('glass3', gain=0.25), sub(100, 45, 0.4, 0.45)), 0.3))
K('byu.laser', 'shot', lambda: mix(S('laserS2', rate=0.8, gain=0.5), tinkle(0.3, 4, 3000, 6000, 0.2)))
K('byu.trail', 'tick', lambda: mix(S('unsh3', dur=0.3, gain=0.5, rate=1.2), sub(130, 60, 0.15, 0.3)))

# ================= 철식 강철이: 쇠 · 대장간 · 흑철룡 =================
K('stl.stack', 'cast', lambda: mix(S('anvil', dur=0.5, gain=0.6), S('mnstr5', dur=0.5, gain=0.35, rate=0.7)))
K('stl.magnet', 'cast', lambda: V(mix(S('forcef', dur=1.0, gain=0.5, rate=0.7), drone(80, 1.0, 0.3, voices=3, lp=600), S('mfall2', gain=0.25)), 0.3))
K('stl.chunk', 'boom', lambda: mix(S('mslam', gain=0.7), S('smetal3', gain=0.45), sub(80, 35, 0.4, 0.55)))
K('stl.blow', 'big', lambda: V(mix(S('mechexp', gain=0.6), S('mfall2', gain=0.4), S('forcef', dur=0.6, gain=0.3, rate=0.5), sub(60, 25, 0.9, 0.9)), 0.3, 1.1))
K('stl.break', 'boom', lambda: mix(S('mfall2', gain=0.55), S('mhit3', gain=0.5), sub(90, 40, 0.4, 0.5)))
K('stl.claw', 'atk', lambda: mix(whoosh(0.3, 250, 2500, 1.1, 0.45, 0.7), S('mhit2', gain=0.45, at=0.12), S('mnstr9', dur=0.3, gain=0.25, rate=0.75)))
K('stl.cast', 'cast', lambda: mix(S('mnstr14', rate=0.65, dur=0.8, gain=0.55), S('anvil', dur=0.6, gain=0.4, at=0.1)))
K('stl.slam', 'big', lambda: V(mix(S('smetal1', gain=0.7), S('mslam', gain=0.5), S('spfire2', gain=0.35), sub(55, 22, 1.0, 1.0)), 0.3, 1.2))
K('stl.rain', 'cast', lambda: mix(S('mfall2', gain=0.55), S('chain3', gain=0.4), whoosh(0.8, 3000, 400, 0.9, 0.4, 0.3)))
K('stl.expose', 'cast', lambda: mix(S('mclose', rate=0.7, gain=0.5), S('mnstr9', rate=0.7, gain=0.45, at=0.1), hiss(0.6, 3000, 0.3, fi=0.05)))
K('stl.forge', 'cast', lambda: V(mix(S('anvil', dur=1.0, gain=0.7), S('anvil', st=0.5, dur=0.8, gain=0.4, at=0.3), S('thruster', dur=0.8, gain=0.2, fi=0.2)), 0.3))
K('stl.sweep', 'boom', lambda: mix(whoosh(0.6, 150, 1200, 0.8, 0.45, 0.7), S('mfall2', rate=0.8, gain=0.45, at=0.15), sub(80, 35, 0.4, 0.5)))
K('stl.roar', 'roar', lambda: V(mix(S('mnstr14', rate=0.6, gain=0.7), S('anvil', dur=0.8, gain=0.4), S('thruster', dur=1.4, gain=0.35, fi=0.3), sub(55, 28, 1.0, 0.4)), 0.35, 1.3))
K('stl.dragon', 'roar', lambda: V(mix(S('roar05', rate=0.6, gain=0.75), S('dflap', gain=0.45, at=0.25), S('mfall2', rate=0.6, gain=0.4, at=0.1), drone(36, 1.8, 0.3, lp=300)), 0.35, 1.5))
K('stl.dash', 'cast', lambda: mix(S('spfire4', dur=0.8, gain=0.5), whoosh(0.6, 150, 1600, 0.9, 0.3, 0.6), S('mfall2', rate=0.7, dur=0.5, gain=0.25)))
K('stl.breath', 'cast', lambda: V(mix(S('thruster', dur=1.3, gain=0.6, fi=0.15, fo=0.4), S('roar06', rate=0.65, gain=0.4), sub(60, 40, 1.2, 0.3)), 0.25))
K('stl.spike', 'boom', lambda: mix(S('mhit3', gain=0.55, rate=0.85), S('rbrk2', gain=0.35), sub(110, 50, 0.25, 0.4)))
K('stl.bite', 'atk', lambda: mix(jaw(1.0, rate=0.75), S('mslam', gain=0.5, rate=1.2), S('roar04', dur=0.35, rate=0.9, gain=0.3)))
K('stl.shard', 'atk', lambda: mix(S('clink1', gain=0.6), S('mhit2', gain=0.35, rate=1.2)))

# ================= 타르타로스의 티탄: 중력 · 사슬 · 대지 =================
K('ttn.grav', 'boom', lambda: V(mix(S('timestop', st=0.2, dur=1.0, gain=0.5, rate=0.8), sub(70, 30, 0.8, 0.7), drone(41, 1.0, 0.3, lp=300)), 0.35))
K('ttn.seal', 'cast', lambda: mix(S('lockopen', st=0.4, gain=0.55), S('chain3', gain=0.5), S('mclose', rate=0.8, gain=0.5, at=0.1)))
K('ttn.rock', 'boom', lambda: mix(S('rockbrk', gain=0.65), S('rfall1', gain=0.4), sub(90, 40, 0.4, 0.5)))
K('ttn.fist', 'big', lambda: V(mix(S('bould_d', gain=0.7), S('cstomp', gain=0.55), sub(55, 22, 1.0, 1.0)), 0.3, 1.2))
K('ttn.cast', 'cast', lambda: V(mix(S('deeproar', dur=1.2, gain=0.55, rate=1.1), S('chain3', gain=0.35, at=0.1)), 0.3))
K('ttn.whip', 'atk', lambda: mix(whoosh(0.4, 150, 1200, 0.9, 0.5, 0.7), S('chain1', gain=0.5, rate=0.8), S('chain3', gain=0.3, at=0.12)))
K('ttn.smash', 'big', lambda: V(mix(S('cavein', dur=1.4, gain=0.6), S('bould_d', gain=0.5), sub(48, 20, 1.3, 1.0), burst(0.8, 350, gain=0.45)), 0.3, 1.3))
K('ttn.roar', 'roar', lambda: V(mix(S('deeproar', dur=2.2, gain=0.7), S('chain3', gain=0.35, at=0.3), S('chain1', gain=0.3, at=0.5), sub(45, 25, 1.6, 0.4)), 0.35, 1.6))
K('ttn.chain', 'atk', lambda: mix(S('chain2', gain=0.6), S('lockopen', st=0.4, gain=0.35)))

# ================= 종말의 쌍두천사: 종 · 돌 · 합창 =================
K('twa.bell', 'atk', lambda: V(mix(bell(392, 1.6, 0.6), S('bellH0', gain=0.35)), 0.35, 1.4), lambda: V(mix(bell(349, 1.6, 0.6), S('bellH1', gain=0.35)), 0.35, 1.4))
K('twa.bellbreak', 'boom', lambda: V(mix(S('rockbrk', gain=0.55), bell(262, 1.2, 0.4), S('glass3', rate=0.6, gain=0.3)), 0.35, 1.2))
K('twa.orb', 'shot', lambda: V(mix(bell(1046, 0.5, 0.35), whoosh(0.35, 1200, 3500, 1.2, 0.3, 0.4)), 0.3))
K('twa.purify', 'roar', lambda: V(mix(choir((523, 659, 784, 1046), 1.6, 'a', 0.55, fi=0.05), bell(1046, 1.2, 0.35), tinkle(1.0, 10, 3000, 6000, 0.3)), 0.45, 1.6))
K('twa.blade', 'atk', lambda: mix(S('bould_m', rate=1.3, dur=0.5, gain=0.4), whoosh(0.5, 200, 2500, 1.0, 0.45, 0.6), shing(1300, 0.6, 0.25, 0.15)))
K('twa.palm', 'big', lambda: V(mix(S('bould_d', gain=0.7), S('cstomp', gain=0.5), sub(55, 22, 1.0, 0.9), choir((110, 131), 0.8, 'u', 0.2, fi=0.01, fo=0.5)), 0.35, 1.2))
K('twa.scissor', 'cast', lambda: V(mix(S('bould_m', gain=0.55), S('unsh4', rate=0.6, gain=0.5, at=0.15), choir((147, 208), 1.2, 'u', 0.35, fi=0.2)), 0.35, 1.2))
K('twa.halo', 'cast', lambda: V(mix(shing(880, 1.4, 0.5), shing(1320, 1.2, 0.3, 0.05), whoosh(1.2, 300, 1500, 0.8, 0.5, 0.4), S('chain3', gain=0.3)), 0.35, 1.2))
K('twa.chant', 'long', lambda: V(mix(choir((147, 156, 208, 220), 2.4, 'a', 0.6, fi=0.3), bell(147, 2.4, 0.4), drone(37, 2.4, 0.25, lp=300)), 0.5, 1.8))
K('twa.fall', 'big', lambda: V(mix(S('rockbrk', gain=0.6), S('cavein', dur=1.2, gain=0.5), bell(196, 1.6, 0.35), sub(50, 20, 1.2, 1.0)), 0.35, 1.4))
K('twa.fail', 'big', lambda: V(mix(bell(131, 2.0, 0.6), bell(139, 2.0, 0.45), S('expl3', gain=0.45), sub(45, 20, 1.4, 0.9)), 0.45, 1.6))
K('twa.intro', 'long', lambda: V(mix(bell(196, 2.6, 0.6), bell(98, 2.6, 0.4, 0.05), choir((196, 247, 294), 2.4, 'o', 0.4, fi=0.6)), 0.5, 2.0))
K('twa.drop', 'atk', lambda: mix(S('splash9', gain=0.5, rate=0.8), S('wslime13', gain=0.35)))
K('twa.stone', 'boom', lambda: mix(S('bould_m', gain=0.55), S('rbrk2', gain=0.45), sub(80, 35, 0.5, 0.55)))

# ================= 코론존-레기온 (v11.01 · 9지옥 최종 마왕 — 수많은 목소리가 겹친 낮은 합창 · 포털 · 촉수 · 성스러운 소환진) =================
K('chr.intro', 'long', lambda: V(mix(choir((98, 104, 147, 156), 2.6, 'u', 0.55, fi=0.5), S('ghmoan5', rate=0.55, gain=0.4), drone(36, 2.6, 0.3, lp=280), bell(73, 2.4, 0.3, 0.2)), 0.5, 2.0))
K('chr.scream', 'cast', lambda: V(mix(choir((196, 208, 277), 1.2, 'a', 0.45, fi=0.4), S('ghmoan5', rate=0.9, gain=0.35), whoosh(1.0, 200, 900, 0.8, 0.8, 0.3)), 0.4, 1.2))
K('chr.fear', 'roar', lambda: V(mix(choir((110, 117, 156, 165), 1.6, 'a', 0.6, fi=0.03), S('ghcry1', rate=0.5, gain=0.4), sub(60, 24, 1.2, 0.8)), 0.5, 1.6))
K('chr.facebreak', 'boom', lambda: mix(S('rockbrk', rate=1.2, gain=0.5), S('bones2', gain=0.5), S('squishpop', rate=0.7, gain=0.35), sub(100, 40, 0.4, 0.5)))
K('chr.wraith', 'cast', lambda: V(mix(S('ghmoan5', rate=1.2, dur=0.9, gain=0.5), whoosh(0.7, 300, 1400, 1.0, 0.4, 0.4), choir((233, 311), 0.8, 'o', 0.25, fi=0.2)), 0.4))
K('chr.possess', 'atk', lambda: V(mix(S('drain', dur=0.6, gain=0.5, rate=0.8), S('ghmoan5', rate=1.5, dur=0.5, gain=0.4), sub(120, 50, 0.4, 0.5)), 0.35))
K('chr.sigil', 'cast', lambda: V(mix(bell(784, 1.0, 0.4), bell(1175, 0.9, 0.25, 0.08), tinkle(0.7, 6, 1800, 3200, 0.2)), 0.4, 1.0))
K('chr.exorcise', 'big', lambda: V(mix(choir((392, 494, 587, 784), 1.4, 'a', 0.5, fi=0.03), bell(392, 1.6, 0.45), S('cure5', rate=0.8, gain=0.4), sub(70, 30, 0.8, 0.7)), 0.5, 1.5))
K('chr.bolt', 'boom', lambda: mix(zap(1800, 200, 0.25, 0.35, kind='sin'), S('laserL1', rate=0.6, dur=0.4, gain=0.35), sub(110, 45, 0.35, 0.5)))
K('chr.portal', 'cast', lambda: V(mix(S('porta', rate=0.7, gain=0.6), S('porta', rev=True, rate=0.9, gain=0.4, at=0.25), drone(55, 1.0, 0.25, lp=400)), 0.4, 1.1))
K('chr.porthit', 'atk', lambda: mix(S('eteleport', rate=1.2, dur=0.3, gain=0.4), bell(523, 0.4, 0.3)), lambda: mix(S('eteleport', rate=1.35, dur=0.3, gain=0.4), bell(587, 0.4, 0.3)))
K('chr.portover', 'boom', lambda: V(mix(S('glass3', rate=0.6, gain=0.35), S('porta', rev=True, rate=1.3, dur=0.5, gain=0.5), sub(90, 35, 0.5, 0.6)), 0.3))
K('chr.spear', 'shot', lambda: mix(whoosh(0.22, 500, 2600, 1.3, 0.3, 0.6), S('splat', rate=1.4, dur=0.2, gain=0.25)), lambda: mix(whoosh(0.22, 450, 2300, 1.3, 0.3, 0.6), S('splat', rate=1.25, dur=0.2, gain=0.25)))
K('chr.tentacle', 'cast', lambda: mix(S('cslime2', rate=0.6, gain=0.55), whoosh(0.7, 120, 600, 0.9, 0.75, 0.4), S('wbreak1', rate=0.6, dur=0.5, gain=0.25, at=0.2)))
K('chr.sweep', 'atk', lambda: mix(whoosh(0.45, 150, 1400, 1.0, 0.45, 0.8), S('wbreak3', rate=0.8, gain=0.4, at=0.1), sub(90, 40, 0.4, 0.55)))
K('chr.ph2', 'roar', lambda: V(mix(choir((147, 156, 220), 1.6, 'o', 0.5, fi=0.2), S('ghmoan5', rate=0.7, gain=0.4), drone(41, 1.6, 0.3, lp=350)), 0.45, 1.5))
K('chr.roar', 'roar', lambda: V(mix(choir((73, 78, 110, 117, 156), 2.0, 'a', 0.6, fi=0.1), S('ghcry1', rate=0.45, gain=0.45), S('cavein', dur=1.4, gain=0.35), sub(50, 20, 1.6, 0.9)), 0.5, 1.9))
K('chr.legion', 'cast', lambda: V(mix(S('porta', rate=0.5, gain=0.6), choir((104, 147, 208), 1.2, 'u', 0.4, fi=0.2), S('ghmoan5', rate=0.8, gain=0.3, at=0.2)), 0.45, 1.2))
K('chr.clonebreak', 'big', lambda: V(mix(S('rockbrk', gain=0.5), S('glass3', rate=0.7, gain=0.3), choir((208, 220), 0.9, 'a', 0.35, fi=0.01, fo=0.6), sub(60, 24, 1.0, 0.9)), 0.4, 1.3))
K('chr.arm', 'boom', lambda: mix(S('wbreak1', rate=0.7, gain=0.5), S('cslime2', rate=0.5, dur=0.4, gain=0.35), sub(95, 38, 0.4, 0.6)), lambda: mix(S('wbreak3', rate=0.7, gain=0.5), S('cslime2', rate=0.55, dur=0.4, gain=0.35), sub(88, 36, 0.4, 0.6)))
K('chr.crown', 'cast', lambda: V(mix(bell(659, 1.2, 0.45), bell(988, 1.0, 0.3, 0.06), shing(1100, 0.8, 0.2, 0.02), choir((330, 415, 494), 0.9, 'a', 0.3, fi=0.05)), 0.4, 1.1))
K('chr.crownback', 'cast', lambda: V(mix(bell(165, 1.4, 0.5), choir((110, 117), 1.0, 'u', 0.4, fi=0.1), S('drain', dur=0.6, gain=0.35)), 0.4, 1.2))
K('chr.eat', 'atk', lambda: mix(jaw(0.8), S('squishpop', rate=0.8, gain=0.4, at=0.08), sub(120, 55, 0.25, 0.4)))

# ================= 분열체 슬라임 왕 =================
K('slm.land', 'big', lambda: mix(S('splat', gain=0.7, rate=0.75), S('nslime5', gain=0.5), sub(70, 28, 0.6, 0.9)))
K('slm.spit', 'shot', lambda: mix(S('cslime1', gain=0.6), S('spit2', gain=0.4, rate=1.1)))
K('slm.hop', 'atk', lambda: mix(S('wslime2', gain=0.6), sub(110, 50, 0.2, 0.45)), lambda: mix(S('wslime8', gain=0.6), sub(110, 50, 0.2, 0.45)))
K('slm.split', 'roar', lambda: V(mix(S('cslime2', rate=0.6, gain=0.6), S('squish4', gain=0.5, at=0.1), S('squish1', gain=0.5, at=0.25), S('nslime8', rate=0.7, gain=0.4, at=0.35)), 0.3))
K('slm.splat', 'boom', lambda: mix(S('splat', gain=0.6), S('wslime13', gain=0.45), sub(85, 35, 0.4, 0.6)))
K('slm.call', 'cast', lambda: mix(S('burble', gain=0.6), S('nslime8', gain=0.4, at=0.2)))
K('slm.stun', 'cast', lambda: mix(S('squishpop', rate=0.8, gain=0.55), tinkle(0.5, 5, 1500, 3000, 0.25, d=0.12)))
K('slm.merge', 'roar', lambda: V(mix(S('cslime4', rate=0.6, gain=0.6), S('squish4', rate=0.7, gain=0.5, at=0.15), S('burble', rate=0.7, gain=0.4, at=0.3), sub(60, 30, 0.8, 0.5)), 0.3))
K('slm.pop', 'atk', lambda: mix(S('squishpop', gain=0.6), S('wslime4', gain=0.4)))

# ================= 암전의 사냥꾼: 어둠 · 사슬낫 · 등불 =================
K('hnt.lamp', 'cast', lambda: mix(S('flame', gain=0.55), whoosh(0.4, 400, 2500, 1.0, 0.25, 0.4)))
K('hnt.tele', 'cast', lambda: V(mix(S('ghmoan5', dur=0.8, gain=0.35, rate=1.5), whoosh(0.5, 3000, 600, 1.0, 0.3, 0.4)), 0.4))
K('hnt.chain', 'shot', lambda: mix(S('chain1', gain=0.55), whoosh(0.45, 300, 2200, 1.0, 0.3, 0.6), S('chain2', gain=0.3, at=0.12)))
K('hnt.douse', 'boom', lambda: mix(S('glass1', rate=0.8, gain=0.5), burst(0.25, 2500, 300, 0.5), sub(100, 45, 0.3, 0.4)))
K('hnt.black', 'long', lambda: V(mix(drone(36, 2.0, 0.55, lp=250, fi=0.05), heartbeat(0.5, 0.3), heartbeat(0.45, 1.1), S('ghmoan1', dur=1.6, gain=0.25, rate=0.7)), 0.4, 1.6))
K('hnt.dark', 'boom', lambda: mix(sub(90, 35, 0.6, 0.7), burst(0.4, 500, gain=0.4), S('weird5', rate=0.6, gain=0.35)))
K('hnt.slash', 'atk', lambda: mix(whoosh(0.25, 500, 4500, 1.4, 0.35, 0.8), S('blade1', gain=0.4, rate=0.9)))
K('hnt.snare', 'atk', lambda: mix(S('mclose', rate=1.2, gain=0.6), S('chain2', gain=0.4)))
K('hnt.sickle', 'atk', lambda: mix(S('blade3', gain=0.5), S('wbreak3', dur=0.25, gain=0.35)))

# ================= 만균의 어머니 (v11.03 · 2지옥 최종 마왕 — 젖은 균사 · 신경 맥동(가는 전류) · 버섯 포자 · 나지막한 어머니의 허밍) =================
K('mgn.intro', 'long', lambda: V(mix(choir((147, 175, 220), 2.4, 'o', 0.45, fi=0.6), S('burble', rate=0.5, gain=0.4), drone(41, 2.4, 0.3, lp=300), S('mud2', gain=0.35, at=0.2)), 0.45, 1.8))
K('mgn.charge', 'cast', lambda: V(mix(zap(300, 900, 0.7, 0.25, kind='sin'), S('bubloop', dur=0.7, gain=0.35, rate=0.8, fo=0.25), hiss(0.7, 2000, 0.15, fi=0.4)), 0.3))
K('mgn.backcharge', 'cast', lambda: V(mix(zap(900, 250, 0.9, 0.25, kind='sin'), S('burble', rate=0.7, gain=0.45), sub(90, 60, 0.8, 0.3)), 0.3))
K('mgn.pulse', 'shot', lambda: mix(zap(700, 1300, 0.25, 0.25, kind='sin'), S('bubble3', rate=0.9, gain=0.35), hiss(0.25, 2500, 0.15, fi=0.01)))
K('mgn.zap', 'hit', lambda: mix(zap(1200, 400, 0.18, 0.3, kind='sin'), S('squish4', gain=0.35)))
K('mgn.boom', 'boom', lambda: mix(S('squishpop', rate=0.75, gain=0.65), burst(0.35, 900, gain=0.4), hiss(0.5, 2500, 0.3, 0.03, fi=0.01), sub(100, 45, 0.35, 0.5)))
K('mgn.backboom', 'big', lambda: V(mix(S('mud4', gain=0.75), S('squishpop', rate=0.6, gain=0.55), burst(0.5, 700, gain=0.5), sub(80, 32, 0.6, 0.8)), 0.25))
K('mgn.grow', 'cast', lambda: mix(S('wslime8', rate=0.8, gain=0.45), S('rbrk2', rate=0.6, gain=0.25), sub(120, 70, 0.4, 0.3)))
K('mgn.break', 'boom', lambda: mix(S('wbreak1', rate=0.8, gain=0.6), S('mud5', gain=0.45), S('squish4', gain=0.4, at=0.05), sub(95, 40, 0.4, 0.55)))
K('mgn.throw', 'shot', lambda: mix(S('spit2', rate=0.7, gain=0.55), whoosh(0.45, 250, 1300, 1.0, 0.3, 0.6)))
K('mgn.pod', 'atk', lambda: mix(S('splat', rate=0.85, gain=0.5), S('wslime4', gain=0.35)))
K('mgn.sprout', 'cast', lambda: mix(S('wslime13', rate=0.8, gain=0.5), S('rbrk2', rate=0.7, gain=0.35), sub(130, 80, 0.35, 0.3)))
K('mgn.cellwarn', 'cast', lambda: V(mix(S('bubloop', dur=1.0, gain=0.45, rate=0.65), hiss(1.0, 1800, 0.25, fi=0.6), zap(200, 500, 1.0, 0.15, kind='sin')), 0.3))
K('mgn.cell', 'boom', lambda: mix(S('rbrk2', rate=0.8, gain=0.55), S('squish4', gain=0.5), burst(0.3, 1500, 500, 0.35), sub(110, 50, 0.35, 0.5)))
K('mgn.lashwarn', 'cast', lambda: mix(S('mud2', rate=1.1, gain=0.45), S('wslime8', rate=0.7, gain=0.3)))
K('mgn.lash', 'boom', lambda: mix(S('wbreak3', gain=0.55), S('mud4', rate=1.1, gain=0.45), whoosh(0.3, 300, 2000, 1.1, 0.25, 0.7), sub(90, 40, 0.35, 0.5)))
K('mgn.shift', 'cast', lambda: mix(S('mud5', rate=0.7, gain=0.45), sub(70, 40, 0.8, 0.45), hiss(0.8, 1200, 0.15, fi=0.3)))
K('mgn.rise', 'cast', lambda: mix(S('wslime13', rate=0.7, gain=0.45), S('mud2', gain=0.35)))
K('mgn.eject', 'roar', lambda: V(mix(choir((165, 175, 233), 1.0, 'a', 0.45, fi=0.02), S('squishpop', rate=0.55, gain=0.5), sub(85, 35, 0.6, 0.6)), 0.35, 1.1))
K('mgn.suck', 'cast', lambda: V(mix(whoosh(1.0, 1400, 200, 0.8, 0.85, 0.2), S('burble', rate=0.55, gain=0.45), choir((131, 156), 1.0, 'u', 0.25, fi=0.6)), 0.35))
K('mgn.release', 'big', lambda: V(mix(burst(0.6, 800, 200, 0.55), S('mud4', gain=0.6), whoosh(0.5, 200, 1800, 1.0, 0.1, 0.7), sub(75, 30, 0.6, 0.8)), 0.3))
K('mgn.ascend', 'long', lambda: V(mix(choir((147, 175, 220, 262), 2.0, 'o', 0.55, fi=0.3), S('troll2', rate=0.5, gain=0.45), drone(38, 2.0, 0.35, lp=300), S('mud2', gain=0.4)), 0.45, 1.8))
K('mgn.death', 'long', lambda: V(mix(choir((220, 175, 147), 2.4, 'o', 0.5, fi=0.05), S('burble', rate=0.45, gain=0.45), S('squishpop', rate=0.5, gain=0.4, at=0.5), drone(36, 2.4, 0.3, lp=260)), 0.5, 2.0))
