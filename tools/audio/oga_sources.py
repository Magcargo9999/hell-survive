"""v10.95 마왕 효과음에 쓴 CC0 원본 목록: 별칭 → (원본 경로, 자르기 시작초, 길이초)

원본 위치(작업 환경): /tmp/oga/rN = github.com/zuujis-cc0/opengameart-sound-effect-N (OpenGameArt CC0 묶음 사본)
                     /tmp/kn = Kenney 묶음 · /home/claude/mykkro/... = artisticdude RPG Sound Pack
python3 tools/audio/oga_sources.py  →  src/assets/sfx/src/oga/<별칭>.ogg (모노 32kHz, 필요한 구간만)
"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DST = os.path.join(ROOT, 'src', 'assets', 'sfx', 'src', 'oga')
O = '/tmp/oga/'
SW = O + 'r9/20-sword-sound-effects-attacks-and-clashes/'
SWS = SW + 'sword_-_starninjas_1/sword - StarNinjas/'
SWC = SW + 'sword_clash_-_starninjas_0/'
AD = '/home/claude/mykkro/godot-game/sounds/RPG Sound Pack/'
C1 = O + 'r10/80-cc0-creature-sfx/80-CC0-creature-SFX_0/'
C2 = O + 'r10/80-cc0-creture-sfx-2/80-CC0-creature-sfx-2/'
RP = O + 'r10/80-cc0-rpg-sfx/80-CC0-RPG-SFX_0/'
WS = O + 'r10/40-cc0-water-splash-slime-sfx/water-splash-slime-sfx/'
BF = O + 'r10/75-cc0-breaking-falling-hit-sfx/sfx_breaking_and_falling/'
MW = O + 'r10/100-cc0-metal-and-wood-sfx/100-CC0-wood-metal-SFX/'
X1 = O + 'r10/100-cc0-sfx/100-CC0-SFX_0/'
MB = O + 'r11/monster-or-beast-sounds/monsters_or_beasts/Monsters or Beasts/'
M2 = O + 'r11/monster-sound-effects-2/monster_sfx_pack_2/monster_sfx_pack_2/'
ZS = O + 'r10/zombie-skeleton-monster-voice-effects/'
SF = '/home/claude/Boyquotes/kenney-sci-fi-sounds-for-godot/addons/kenney sci-fi sounds/'
KI = '/tmp/kn/kenney_impact-sounds/Audio/'

def zs(n):  # 좀비·해골 목소리 (폴더 이름이 길다)
    import glob
    return glob.glob(ZS + '**/' + n, recursive=True)[0]

A = {
    # 칼·뼈
    'swish1': (SWS + 'sword.1.ogg',), 'swish3': (SWS + 'sword.3.ogg',), 'swish4': (SWS + 'sword.4.ogg',), 'swish6': (SWS + 'sword.6.ogg',),
    'clash2': (SWC + 'sword_clash.2.ogg',), 'clash4': (SWC + 'sword_clash.4.ogg',), 'clash8': (SWC + 'sword_clash.8.ogg',),
    'unsh1': (AD + 'battle/sword-unsheathe.wav',), 'unsh3': (AD + 'battle/sword-unsheathe3.wav',), 'unsh4': (AD + 'battle/sword-unsheathe4.wav',),
    'blade1': (RP + 'blade_01.ogg',), 'blade3': (RP + 'blade_03.ogg',),
    'boner3': (O + 'r9/bones-rattle/bones_rattle/3.ogg',), 'boner5': (O + 'r9/bones-rattle/bones_rattle/5.ogg',), 'boner8': (O + 'r9/bones-rattle/bones_rattle/8.ogg',),
    'bones2': (O + 'r11/bones-2/bones-2.ogg',),
    'skroar': (O + 'r11/retro-monster-roar/Skeleton Roar_0.mp3',),
    'skel2': (O + 'r3/skeletonsfxshortpack/skeleton2sfx_0.wav',),
    'dbreak1': (O + 'r8/deep-bone-crackbreak-sfx/deep_breaks/Deep Break 1.wav',), 'dbreak3': (O + 'r8/deep-bone-crackbreak-sfx/deep_breaks/Deep Break 3.wav',),
    'dbreak6': (O + 'r8/deep-bone-crackbreak-sfx/deep_breaks/Deep Break 6.wav',), 'dbreak9': (O + 'r8/deep-bone-crackbreak-sfx/deep_breaks/Deep Break 9.wav',),
    'wbreak1': (O + 'r8/fleshy-bone-breaksnap-sfx/wet_breaks/Wet Break 1.wav',), 'wbreak3': (O + 'r8/fleshy-bone-breaksnap-sfx/wet_breaks/Wet Break 3.wav',),
    # 돌·땅
    'rockbrk': (O + 'r9/breaking-rock/rock_break_0.ogg',), 'rbrk1': (BF + 'bfh1_rock_breaking_01.ogg',), 'rbrk2': (BF + 'bfh1_rock_breaking_02.ogg',),
    'rfall1': (BF + 'bfh1_rock_falling_01.ogg',), 'cavein': (O + 'r9/cave-in/cave_in_-_starninjas_0.ogg', 0, 2.5),
    'bould_d': (O + 'r9/moving-boulder/boulder_drop_0.ogg',), 'bould_m': (O + 'r9/moving-boulder/move_boulder_0.ogg',),
    'stones3': (RP + 'stones_03.ogg',), 'cstomp': (C2 + 'stomp_01.ogg',),
    'expl2': (O + 'r9/explosions-4/explosion2.ogg',), 'expl3': (O + 'r9/explosions-4/explosion3.ogg',), 'expl4': (O + 'r9/explosions-4/explosions4.ogg',),
    'mechexp': (O + 'r8/mechanical-explosion/mechanical_explosion.wav',),
    'cannonf': (O + 'r9/cannon-fire/cannon_fire_0.ogg', 0, 2.2), 'cannonh': (O + 'r9/cannon-hit/cannon_hit_0.ogg', 0, 2.5), 'cannonm': (O + 'r9/ocean-splash/cannon_miss_0.ogg',),
    # 쇠
    'chain1': (RP + 'chain_01.ogg',), 'chain2': (RP + 'chain_02.ogg',), 'chain3': (RP + 'chain_03.ogg',),
    'winch7': (O + 'r11/chain-winch-sounds/winch/winch - Marker #7.wav',),
    'anvil': (O + 'r9/hammer-on-anvil/forger_0.ogg',), 'bing': (O + 'r9/metal-impact-sounds/bing1.wav',), 'bong': (O + 'r9/metal-impact-sounds/bong1.wav',),
    'clink1': (O + 'r9/metal-impact-sounds/clink1_0.wav',), 'thud2': (O + 'r9/metal-impact-sounds/thud2.wav',),
    'mhit2': (MW + 'metal_hit_02.ogg',), 'mhit3': (MW + 'metal_hit_03.ogg',), 'mslam': (MW + 'metal_slam_01.ogg',), 'mfall2': (MW + 'metal_falling_02.ogg',),
    'mclose': (MW + 'metal_close_01.ogg',), 'lockopen': (MW + 'lock_open_01.ogg',),
    'clang1': (O + 'r11/metal-clang-explosions-zing/psii-metal-play-set-1/psii-metal-play-set-1/clang1.wav',),
    'plate1': (O + 'r11/metal-clang-explosions-zing/psii-metal-play-set-1/psii-metal-play-set-1/plate1.wav',),
    'ding1': (O + 'r9/4-metal-dingsrings/ding_-_starninjas/ding.1.ogg',), 'ding2': (O + 'r9/4-metal-dingsrings/ding_-_starninjas/ding.2.ogg',),
    'gong1': (X1 + 'gong_01.ogg',), 'gong2': (X1 + 'gong_02.ogg',), 'bell1': (X1 + 'bell_01.ogg',),
    'bellH0': (KI + 'impactBell_heavy_000.ogg',), 'bellH1': (KI + 'impactBell_heavy_001.ogg',),
    'shield4': (O + 'r9/10-impactshield-blocks/impact_-_starninjas/impact.4.ogg',), 'shield8': (O + 'r9/10-impactshield-blocks/impact_-_starninjas/impact.8.ogg',),
    'smetal1': (SF + 'impact_metal_001.ogg',), 'smetal3': (SF + 'impact_metal_003.ogg',),
    # 유리·얼음
    'glass1': (BF + 'bfh1_glass_breaking_01.ogg',), 'glass3': (BF + 'bfh1_glass_breaking_03.ogg',), 'glass4': (BF + 'bfh1_glass_breaking_04.ogg',), 'glass6': (BF + 'bfh1_glass_breaking_06.ogg',),
    'ice1': (O + 'r11/ice-breakingshattering/IceShatters_0/IceShatters/LedasLuzta.ogg',), 'ice33': (O + 'r11/ice-breakingshattering/IceShatters_0/IceShatters/LedasLuzta33.ogg',),
    'ice4': (O + 'r11/ice-breakingshattering/IceShatters_0/IceShatters/LedasLuzta4.ogg',),
    'freeze': (O + 'r11/freeze-spell-0/freeze.wav',),
    'wind1': (O + 'r11/wind/Wind.ogg',), 'wind2': (O + 'r11/wind/Wind2.ogg',), 'windloop': (O + 'r10/wind-whoosh-loop/wind woosh loop.ogg', 0, 3),
    'airmove': (O + 'r9/air-woosh-move/air_move.wav',),
    # 불
    'fire1': (O + 'r11/fire-crackling/fire-1_0.ogg',), 'fireball': (O + 'r11/fireball-1/105016__julien-matthey__jm-fx-fireball-01.wav',),
    'flame': (O + 'r10/catching-fire/flame_0.ogg',), 'ghastfb': (O + 'r9/7-ghast-sounds/ghast_-_starninjas/ghast - StarNinjas/ghast_fireball.1.ogg',),
    'spfire1': (RP + 'spell_fire_01.ogg',), 'spfire2': (RP + 'spell_fire_02.ogg',), 'spfire4': (RP + 'spell_fire_04.ogg',), 'spfire6': (RP + 'spell_fire_06.ogg',),
    'thruster': (SF + 'thruster_fire_000.ogg', 0, 2.0), 'synfire': (O + 'r9/synthesized-fire-sound-effect/fire_sound_effect_0.mp3', 0, 2.5),
    # 물·점액
    'splash1': (WS + 'splash_01.ogg',), 'splash3': (WS + 'splash_03.ogg',), 'splash5': (WS + 'splash_05.ogg',), 'splash7': (WS + 'splash_07.ogg',), 'splash9': (WS + 'splash_09.ogg',),
    'wslime2': (WS + 'slime_02.ogg',), 'wslime4': (WS + 'slime_04.ogg',), 'wslime8': (WS + 'slime_08.ogg',), 'wslime13': (WS + 'slime_13.ogg',),
    'bubble1': (WS + 'bubble_01.ogg',), 'bubble3': (WS + 'bubble_03.ogg',), 'bubloop': (WS + 'loop_bubbles_1.ogg', 0, 2.5), 'waterloop': (WS + 'loop_water_02.ogg', 0, 3),
    'waterflow': (O + 'r9/waterflow-sound/waterflow.mp3', 0, 3),
    'mud2': (O + 'r10/25-cc0-mud-sfx/25-CC0-mud-sfx/mud_02.ogg',), 'mud4': (O + 'r10/25-cc0-mud-sfx/25-CC0-mud-sfx/mud_04.ogg',), 'mud5': (O + 'r10/25-cc0-mud-sfx/25-CC0-mud-sfx/mud_05.ogg',),
    'squish1': (O + 'r3/squish-sounds-effects/squish_01_0.mp3',), 'squish4': (O + 'r3/squish-sounds-effects/squish_04.mp3',), 'squishpop': (O + 'r3/squish-sounds-effects/squishpop.mp3',),
    'splat': (O + 'r3/squish-sounds-effects/squishsplat_impact.mp3',),
    'cslime1': (RP + 'creature_slime_01.ogg',), 'cslime2': (RP + 'creature_slime_02.ogg',), 'cslime4': (RP + 'creature_slime_04.ogg',),
    'nslime5': (O + 'r9/10-slimewater-monsterwater/slime_-_starninjas/slime.5.ogg',), 'nslime8': (O + 'r9/10-slimewater-monsterwater/slime_-_starninjas/slime.8.ogg',),
    'spit1': (C1 + 'spit_01.ogg',), 'spit2': (C1 + 'spit_02.ogg',), 'burble': (C1 + 'burble_01.ogg',), 'burp': (C1 + 'burp_01.ogg',),
    'eat2': (C1 + 'eat_02.ogg',), 'eat4': (C1 + 'eat_04.ogg',), 'breath': (C1 + 'breath.ogg',),
    'bug2': (C1 + 'bug_02.ogg',), 'bug7': (C2 + 'bug_07.ogg',), 'bug10': (C2 + 'bug_10.ogg',),
    # 목소리 (짐승·괴물·망령)
    'roar02': (C1 + 'roar_02.ogg',), 'roar04': (C2 + 'roar_04.ogg',), 'roar05': (C2 + 'roar_05.ogg',), 'roar06': (C2 + 'roar_06.ogg',),
    'croar2': (RP + 'creature_roar_02.ogg',), 'croar3': (RP + 'creature_roar_03.ogg',),
    'troll1': (C1 + 'troll_01.ogg',), 'troll2': (C1 + 'troll_02.ogg',), 'howl': (C1 + 'howl.ogg',), 'scream1': (C1 + 'scream_01.ogg',),
    'wolfman': (AD + 'NPC/misc/wolfman.wav',), 'wolfmon': (O + 'r9/wolf-monster-sound/wolf_monster_6.mp3',),
    'bear1': (O + 'r9/bear-growls/bear/ogg/bear_01.ogg',), 'bear2': (O + 'r9/bear-growls/bear/ogg/bear_02.ogg',),
    'gorroar': (O + 'r9/gorilla-sounds/gorilla/ogg/gorilla_roar.ogg',),
    'mnstr5': (AD + 'NPC/gutteral beast/mnstr5.wav',), 'mnstr9': (AD + 'NPC/gutteral beast/mnstr9.wav',), 'mnstr14': (AD + 'NPC/gutteral beast/mnstr14.wav',),
    'deeproar': (O + 'r9/cc0-deep-monster-roar/monster_roar.wav', 0, 3.5),
    'ghcry1': (O + 'r9/7-ghast-sounds/ghast_-_starninjas/ghast - StarNinjas/ghast_cries.1.ogg',),
    'ghhurt3': (O + 'r9/7-ghast-sounds/ghast_-_starninjas/ghast - StarNinjas/ghast_hurt.3.ogg',),
    'yucky4': (MB + 'Yucky Beast 4.wav',), 'yucky6': (MB + 'Yucky Beast 6.wav',), 'dgrowl': (MB + 'Demon Growl.wav', 0, 3.0),
    'bgrowl1': (MB + 'Beast Growl 1.wav',), 'bgrowl5': (MB + 'Beast Growl 5.wav', 0, 2.0), 'spirit': (MB + 'Spirit Shout.wav',), 'pixie': (MB + 'Pixie.wav',),
    'ghmoan1': (O + 'r11/ghost-monster-voice-moaning-growling/qubodup-GhostMoans/qubodup-GhostMoans/wav/qubodup-GhostMoan01.wav', 0, 3.0),
    'ghmoan5': (O + 'r11/ghost-monster-voice-moaning-growling/qubodup-GhostMoans/qubodup-GhostMoans/wav/qubodup-GhostMoan05.wav',),
    'undead2': (O + 'r10/undead-moans/undead-moans/undead-2.ogg',), 'zombey7': (O + 'r3/zomby-sfx-pack/07_zombey.mp3',),
    'zyell3': ('zs', 'zombieYell3.wav'), 'zyell8': ('zs', 'zombieYell8.wav'), 'zdeath3': ('zs', 'zombieDeath3.wav'),
    'm2_6': (M2 + 'monster-6.wav',), 'm2_13': (M2 + 'monster-13.wav',), 'm2_1': (M2 + 'monster-1.wav',),
    'witch': (O + 'r10/witch-cackle/witch_cackle-1_0.ogg',),
    'screech': (O + 'r8/evil-screech-1/evil_screech_1.ogg', 0, 2.0),
    # 마법·빛·전기
    'magic2': (O + 'r11/magic-spell-sfx/magical_2.ogg',), 'magic4': (O + 'r11/magic-spell-sfx/magical_4.ogg',), 'magic5': (O + 'r11/magic-spell-sfx/magical_5.ogg',),
    'magic7': (O + 'r11/magic-spell-sfx/magical_7_0.ogg',),
    'cure1': (O + 'r8/cure-magic/curemagic/Cure1.wav',), 'cure5': (O + 'r8/cure-magic/curemagic/Cure5.wav',),
    'porta': (O + 'r11/portal-sound/PortalSFX/PortalSFX/porta.ogg',), 'tele': (O + 'r11/teleport/172206__fins__teleport.wav',),
    'drain': (O + 'r11/energy-drain/qubodup-PowerDrain/qubodup-PowerDrain/ogg/qubodup-PowerDrain.ogg',),
    'earthsp': (O + 'r11/earth-element-magic-spell/Earth Element Magic Spell_3.ogg',),
    'spell01': (RP + 'spell_01.ogg',), 'spell02': (RP + 'spell_02.ogg',),
    'shieldhit': (O + 'r8/electricity-game-sound-pack/shieldhit.wav',), 'eteleport': (O + 'r8/electricity-game-sound-pack/teleport_1.wav',),
    'laserbeam': (O + 'r8/laser-beam/laserbeam.wav', 0, 1.6), 'laserL0': (SF + 'laser_large_000.ogg',), 'laserL1': (SF + 'laser_large_001.ogg',),
    'laserS2': (SF + 'laser_small_002.ogg',), 'spark': (O + 'r9/electricity-sound-effects-0/spark.wav',),
    'forcef': (SF + 'force_field_000.ogg',),
    'wings': (O + 'r9/large-wings-flap/wings_flap_large/wings_flap_large.ogg',), 'dflap': (O + 'r9/dragon-flap-0/dragonflap.wav', 0, 1.2),
    'heartS': (O + 'r11/heartbeat-sounds/heartbeat_slow_0.wav',),
    'weirdw': (O + 'r10/30-weird-cc0-sfx/30-cc0-weird-sfx/weird_09.ogg',), 'weird3': (X1 + 'weird_03.ogg',), 'weird5': (X1 + 'weird_05.ogg',),
    # v10.96 캐릭터 기본 공격·스킬
    'kwood1': (KI + 'impactWood_light_001.ogg',), 'kwood2': (KI + 'impactWood_light_003.ogg',), 'kplank': (KI + 'impactPlank_medium_001.ogg',),
    'kmetl1': (KI + 'impactMetal_light_001.ogg',), 'kmetl2': (KI + 'impactMetal_light_003.ogg',), 'kplatl': (KI + 'impactPlate_light_001.ogg',),
    'kplatm': (KI + 'impactPlate_medium_002.ogg',), 'ktin': (KI + 'impactTin_medium_001.ogg',), 'kglassl': (KI + 'impactGlass_light_001.ogg',),
    'kgen1': (KI + 'impactGeneric_light_001.ogg',), 'kgen2': (KI + 'impactGeneric_light_003.ogg',), 'ksofth': (KI + 'impactSoft_heavy_001.ogg',),
    'rshot1': (X1 + 'shot_01.ogg',), 'rshot2': (X1 + 'shot_02.ogg',), 'mclick': ('/tmp/kn/donation/RPG sounds (50 sounds)/metalClick.ogg',),
    'mlatch': ('/tmp/kn/donation/RPG sounds (50 sounds)/metalLatch.ogg',), 'kslice': ('/tmp/kn/donation/RPG sounds (50 sounds)/knifeSlice.ogg',),
    'kslice2': ('/tmp/kn/donation/RPG sounds (50 sounds)/knifeSlice2.ogg',), 'chop': ('/tmp/kn/donation/RPG sounds (50 sounds)/chop.ogg',),
    'creak1': ('/tmp/kn/donation/RPG sounds (50 sounds)/creak1.ogg',), 'cloth2': ('/tmp/kn/donation/RPG sounds (50 sounds)/cloth2.ogg',),
    'timestop': (O + 'r10/time-slow/time_stop_0.mp3', 0, 3.0),
}


def src_of(v):
    if v[0] == 'zs': return zs(v[1])
    p = v[0]
    if not os.path.exists(p):   # 폴더가 한 단계 더 있는 묶음: 같은 이름 파일을 찾는다
        import glob
        parts = p.split('/'); base = '/'.join(parts[:5]) if p.startswith(O) else os.path.dirname(p)
        hit = glob.glob(base + '/**/' + glob.escape(parts[-1]), recursive=True)
        if not hit: raise FileNotFoundError(p)
        p = hit[0]
    return p


def main():
    os.makedirs(DST, exist_ok=True)
    for k, v in A.items():
        p = src_of(v); out = os.path.join(DST, k + '.ogg')
        cmd = ['ffmpeg', '-v', 'error', '-y']
        if len(v) > 1 and v[0] != 'zs': cmd += ['-ss', str(v[1]), '-t', str(v[2])]
        cmd += ['-i', p, '-ac', '1', '-ar', '32000', '-c:a', 'libvorbis', '-q:a', '6', out]
        subprocess.run(cmd, check=True)
    tot = sum(os.path.getsize(os.path.join(DST, f)) for f in os.listdir(DST))
    print(len(A), 'files', tot // 1024, 'KB')


if __name__ == '__main__':
    main()
