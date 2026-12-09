"""v10.95 마왕 효과음 미리 듣기 페이지: build/sfx/마왕 효과음 미리듣기 v.N.NN.html (소리 파일을 페이지 안에 넣는다)
사용: python3 tools/audio/boss_preview.py 10.95
"""
import os, sys, json, base64, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VER = sys.argv[1] if len(sys.argv) > 1 else '10.95'
BOSS = {'skel': '스켈레톤 마왕', 'bone': '해골 전사 (스켈레톤 판 미니)', 'eye': '마안군주', 'fw': '타락한 혈랑왕', 'an': '타락천사', 'shk': '거대 버섯마귀',
        'tox': '이독버섯 마왕', 'adm': '썩어버린 해군 제독', 'kg': '타락한 어인왕', 'bear': '팔한지옥의 백곰 마왕', 'rud': '마하칼 루드라',
        'cv': '영벌의 화염죄수', 'sn': '불구렁이', 'tg': '지옥의 화염 호랑이', 'lil': '대공작 릴세르카', 'vf': '파리지옥 마왕', 'qn': '타락한 원예의 여왕',
        'grn': '영원의 온실주 (챌린지)', 'ab': '심연의 촉수마왕 (챌린지)', 'tri': '무한의 삼위일체 (챌린지)', 'whl': '심해의 시체고래', 'dok': '검 도깨비 마왕',
        'byu': '업경의 심판수 반업수', 'stl': '철식 강철이', 'ttn': '타르타로스의 티탄', 'twa': '종말의 쌍두천사', 'slm': '분열체 슬라임 왕', 'hnt': '암전의 사냥꾼', 'pc': '캐릭터 기본 공격 (v10.97)', 'sk': '캐릭터 스킬 (v10.96)'}
LB = {
 'pc.claw': '지옥늑대 — 발톱 적중', 'pc.slime': '달팽이 — 점액 적중', 'pc.venom': '맹독 달팽이 — 독 적중', 'pc.lava': '용암 달팽이 — 용암 적중', 'pc.bomb': '폭탄 달팽이 — 폭탄 적중',
 'pc.arrow': '지옥엘프 궁수 — 화살 적중', 'pc.bonearrow': '해골 궁수 — 뼈 화살 적중', 'pc.fire': '키메라 — 불 물기 적중', 'pc.dream': '몽환 키메라 — 적중', 'pc.wind': '바람 키메라 — 적중',
 'pc.blade': '리자드 — 칼 적중', 'pc.shield': '수호의 리자드 — 방패 적중', 'pc.chain': '사슬 악마 — 사슬 적중', 'pc.orb': '구슬 유령 — 구슬 적중', 'pc.sabre': '유령 기사 — 사브르 적중',
 'pc.ink': '문어 마법사 — 마력탄 적중', 'pc.bullet': '악마 총잡이 — 총알 적중', 'pc.water': '마계 물고기 — 물 적중',
 'pc.crit': '기본 공격 치명타 (한 겹 더)', 'pc.gunshotf': '악마 총잡이 — 총성', 'pc.arrowf': '궁수 — 활시위', 'pc.boltf': '구슬 유령 — 구슬 발사', 'pc.inkf': '문어 마법사 — 마력탄 발사', 'pc.windf': '바람 키메라 — 바람 칼날', 'pc.reload': '악마 총잡이 — 재장전',
 'sk.howl': '지옥의 울부짖음', 'sk.cerb': '삼두 연쇄 물기', 'sk.drain': '피의 갈취', 'sk.bloodrain': '신성한 피의 비', 'sk.bsigil': '혈왕의 진', 'sk.blast': '독 자국 폭파', 'sk.lavaburst': '용암 대분출',
 'sk.megabomb': '강화된 폭탄 투척 (시전)', 'sk.bombthrow': '폭탄 날아감', 'sk.bombboom': '폭탄 폭발', 'sk.bigarrow': '혼신의 큰 화살 (당기기)', 'sk.bigarrowf': '혼신의 큰 화살 (발사)',
 'sk.darkarrow': '칠흑의 대궁 (당기기)', 'sk.darkarrowf': '칠흑의 대궁 (발사)', 'sk.backdash': '후방 도약 사격', 'sk.volley': '후방 도약 일제 사격', 'sk.bombshot': '폭발 화살', 'sk.holyshot': '신성화살 (모으기)', 'sk.holyf': '신성화살 (발사)',
 'sk.breath': '화염 브레스', 'sk.breathf': '화염 브레스 불길', 'sk.dive': '천공 강하 (날아오름)', 'sk.divef': '천공 강하 (내리꽂기)', 'sk.diveland': '천공 강하 (착지)', 'sk.rush': '천안 난무', 'sk.rushf': '천안 난무 (한 번)',
 'sk.laser': '지옥 광선', 'sk.zone': '업화의 장판', 'sk.meteor': '운석 낙하', 'sk.rage': '광란', 'sk.tide': '물의 주술', 'sk.shell': '반격의 갑주', 'sk.whip': '사슬 휘두르기', 'sk.whiphit': '사슬 휘두르기 적중', 'sk.whipboom': '사슬 휘두르기 마무리',
 'sk.gcharge': '차지 샷', 'sk.gsummon': '수호령 소환', 'sk.palpop': '수호령 폭발', 'sk.lhead': '잃어버린 머리 소환', 'sk.ele': '코끼리 돌진', 'sk.otent': '문어의 심연', 'sk.roll': '구르기', 'sk.cryo': '서리 도탄', 'sk.vwave': '포식자의 파도',
 'skel.wave': '검기 날리기 (연속 베기 마무리)', 'skel.slash': '대검 베기', 'skel.lift': '대검 들어 올리기 (내려찍기 예고)', 'skel.slam': '내려찍기 착지', 'skel.plant': '대검 꽂기 (망자의 가시)',
 'skel.spike': '가시·영혼 불기둥 터짐', 'skel.roar': '결계·분노 포효', 'skel.dash': '망령 돌진', 'skel.spire': '해골 첨탑 부서짐', 'skel.heal': '체력 회복', 'skel.rattle': '해골 전사 등장',
 'bone.slash': '해골 검사 베기', 'bone.thrust': '해골 창병 찌르기',
 'eye.tp': '순간이동 (사라짐)', 'eye.tpin': '순간이동 (나타남)', 'eye.shot': '마안 탄', 'eye.beam': '광선', 'eye.tent': '촉수 솟음', 'eye.pop': '마력 구체 터짐', 'eye.cast': '주문', 'eye.roar': '분노',
 'fw.bite': '물어뜯기', 'fw.claw': '할퀴기 연타', 'fw.spike': '피의 가시', 'fw.howl': '울부짖음 (변신·처치)', 'fw.snarl': '도약·돌진 준비', 'fw.land': '덮치기 착지', 'fw.cast': '거대화 풀림', 'fw.roarwave': '포효 부채꼴',
 'an.slash': '베기', 'an.thrust': '창 찌르기·돌진', 'an.light': '리듬 함정 빛 터짐', 'an.block': '방패로 막음', 'an.shield': '성스러운 방패·심판 준비', 'an.pillar': '추적 빛기둥',
 'an.orbs': '흑백 구체 소환', 'an.burst': '흑화 충격파', 'an.fall': '흑화·절망의 날개 (페이즈)', 'an.break': '방패 깨짐', 'an.blink': '순간이동', 'an.bolt': '빛의 창',
 'an.purify': '흰 구체 정화', 'an.judge': '심판의 빛', 'an.dark': '검은 구체 터짐', 'an.spears': '핏빛 창 비 준비', 'an.spear': '창 떨어짐', 'an.wing': '날개 고리',
 'shk.bomb': '거대 포자 폭격 착탄', 'shk.cast': '포자 폭격 준비', 'shk.ring': '버섯 고리', 'shk.spike': '버섯 가시', 'shk.roar': '작은 버섯 소환', 'shk.break': '포자 갑옷 붕괴', 'shk.spray': '포자 산탄', 'shk.stomp': '짓밟기',
 'tox.cast': '혈관 폭발 준비', 'tox.throw': '살점 투척', 'tox.splat': '살점 착탄', 'tox.pop': '돌연변이 버섯 터짐', 'tox.gas': '독 안개 폭발', 'tox.burp': '독 역류', 'tox.roar': '붕괴 (페이즈)', 'tox.dash': '핵심 포자 돌진',
 'adm.swing': '닻 후려치기', 'adm.chain': '닻 투척 준비', 'adm.throw': '닻 날아감', 'adm.anchor': '닻 적중', 'adm.bell': '유령 함포 소환', 'adm.cannon': '함포 발사', 'adm.wood': '함포 부서짐',
 'adm.call': '측면 포격·수병 소집', 'adm.sweep': '닻사슬 휘두르기', 'adm.roar': '발악 포효', 'adm.blast': '포탄 착탄',
 'kg.mirror': '물거울 깨짐', 'kg.trident': '삼지창 사슬', 'kg.cast': '해일의 창날·심해의 부름', 'kg.splash': '물 터짐', 'kg.geyser': '물기둥', 'kg.whirl': '파도 고리·소용돌이 돌진', 'kg.slam': '내려찍기', 'kg.roar': '해일 서핑 (페이즈)', 'kg.wave': '파도 고리 한 겹',
 'bear.ice': '얼음벽 금', 'bear.freeze': '빙결', 'bear.icebreak': '얼음 깨짐', 'bear.cast': '장벽·빙산 준비', 'bear.slam': '내려찍기·돌진 충돌', 'bear.spear': '빙창', 'bear.wind': '눈보라', 'bear.paw': '앞발 후려치기', 'bear.bump': '핀볼 튕김', 'bear.roar': '포효 (페이즈)',
 'rud.bell': '업보 가득·청련', 'rud.karma': '업보 폭발', 'rud.silence': '침묵', 'rud.lotus': '얼음 연꽃 폭발', 'rud.beads': '업보의 염주', 'rud.chant': '침묵의 진언·참회', 'rud.spike': '진언 얼음 줄', 'rud.claw': '할퀴기', 'rud.roar': '열반 (페이즈)',
 'cv.chain': '형벌의 쇠사슬 던지기', 'cv.bind': '쇠사슬에 묶임', 'cv.burst': '불타는 해골·폭발', 'cv.cast': '쇠사슬 준비', 'cv.atone': '속죄의 고통', 'cv.furnace': '용광로의 저주', 'cv.swing': '휘두르기', 'cv.roar': '사슬 풀림 (페이즈)', 'cv.slam': '돌진 끝 충돌', 'cv.aim': '돌진 조준',
 'sn.crack': '균열', 'sn.dig': '땅 파고들기', 'sn.inhale': '용광로 흡입', 'sn.hiss': '불길의 환영 포위', 'sn.bite': '물기', 'sn.emerge': '땅에서 솟구침', 'sn.roar': '종말의 똬리 (페이즈)', 'sn.pillar': '용암 기둥', 'sn.spit': '불덩이 뱉기', 'sn.slam': '내려찍기', 'sn.hit': '머리 맞음', 'sn.break': '포위 깨짐',
 'tg.quake': '수플렉스 지진', 'tg.stun': '기절', 'tg.claw': '할퀴기', 'tg.guard': '가드 자세', 'tg.roar': '수플렉스·포식자의 추적 (페이즈)', 'tg.snarl': '리듬 돌진 준비', 'tg.dash': '돌진', 'tg.step': '돌진 발걸음', 'tg.burst': '반격 폭발', 'tg.grab': '잡기', 'tg.slam': '내리꽂기',
 'lil.reflect': '거울 반사탄', 'lil.mirror': '거울 깨짐·화이트아웃', 'lil.cast': '거울 소환', 'lil.spin': '빙결 피루엣', 'lil.chand': '샹들리에', 'lil.blink': '순간이동', 'lil.waltz': '대공작의 왈츠',
 'lil.freeze': '동상·동결', 'lil.fan': '부채 베기', 'lil.ball': '백한의 무도회 (페이즈)', 'lil.turn': '회전 방향 전환', 'lil.crash': '샹들리에 추락',
 'vf.charm': '매혹', 'vf.chomp': '물어뜯기·포식의 덫', 'vf.skull': '해골 자폭', 'vf.cast': '붉은 포자 준비', 'vf.lure': '피의 유혹·끝없는 유혹', 'vf.trap': '포식의 덫 준비', 'vf.vomit': '해골 토해내기', 'vf.spore': '포자 발사', 'vf.roar': '끝없는 갈증 (페이즈)',
 'qn.root': '뿌리 솟음', 'qn.sack': '포자 주머니 폭발', 'qn.pop': '포자 버섯 터짐', 'qn.cast': '캐논·뿌리·산성 준비', 'qn.spore': '독성 포자', 'qn.acid': '산성 웅덩이', 'qn.lash': '덩굴 채찍', 'qn.bloom': '만개 (페이즈)',
 'grn.roar': '등장·만개', 'grn.bloom': '의식의 꽃', 'grn.cast': '패턴 준비', 'grn.pollen': '최면의 화분', 'grn.lash': '가시 덩굴 채찍', 'grn.glass': '유리 씨앗', 'grn.pop': '뿌리의 종복 자폭',
 'ab.roar': '등장·분노', 'ab.slam': '촉수 내려침', 'ab.cast': '촉수 준비', 'ab.lash': '촉수 채찍', 'ab.drop': '낙하',
 'tri.spawn': '등장', 'tri.cast': '패턴 시작', 'tri.dash': '돌진', 'tri.rune': '룬 원 폭발', 'tri.bomb': '하수인 자폭', 'tri.break': '순환 끊김', 'tri.phase': '무한 루프 (페이즈)', 'tri.hit': '가시',
 'whl.moan': '고래 울음 (패턴 준비)', 'whl.vortex': '심해의 소용돌이', 'whl.dive': '잠수', 'whl.breath': '해류 숨', 'whl.bones': '뼈 소환', 'whl.slam': '몸통박치기',
 'whl.roar': '원혼 폭주 (페이즈)', 'whl.bite': '물기', 'whl.emerge': '잠수 습격', 'whl.warn': '죽음의 파도 예고', 'whl.wave': '죽음의 파도',
 'dok.guard': '귀신의 흘리기 가드', 'dok.draw': '찰나의 쾌검 준비', 'dok.wave': '검기 파동', 'dok.gong': '검총의 결계', 'dok.cast': '무형검 낙하 준비', 'dok.roar': '분노 (페이즈)',
 'dok.counter': '흘리기 반격', 'dok.dash': '쾌검 돌진', 'dok.slash': '베기', 'dok.rain': '검의 비', 'dok.spin': '회전 베기', 'dok.parry': '가드 막음',
 'byu.judge': '판결', 'byu.cast': '죄상 노출·업경 재현', 'byu.blade': '칼날 벽', 'byu.gaze': '업경의 시선', 'byu.shard': '결정 기둥', 'byu.break': '깨진 업경 (페이즈)',
 'byu.swipe': '할퀴기', 'byu.beam': '시선 발사', 'byu.laser': '결정 레이저', 'byu.trail': '재현 칼날',
 'stl.stack': '철식 중첩', 'stl.magnet': '철이 끌려감', 'stl.chunk': '철 덩어리 떨어짐', 'stl.blow': '자력 폭주', 'stl.break': '철·기둥 파괴', 'stl.claw': '할퀴기', 'stl.cast': '대지 강타 준비', 'stl.slam': '융해된 대지 강타',
 'stl.rain': '강철비', 'stl.expose': '약점 노출', 'stl.forge': '폐철골 기둥', 'stl.sweep': '기둥 휩쓸기', 'stl.roar': '용광로 (2페이즈)', 'stl.dragon': '흑철룡 변신 (3페이즈)', 'stl.dash': '돌진',
 'stl.breath': '흑철 브레스', 'stl.spike': '가시 등뼈', 'stl.bite': '물기', 'stl.shard': '파편',
 'ttn.grav': '초중력', 'ttn.seal': '형틀의 사슬 (봉인)', 'ttn.rock': '바위 부서짐', 'ttn.fist': '주먹 내려침', 'ttn.cast': '사슬 채찍·대지 강타 준비', 'ttn.whip': '사슬 채찍', 'ttn.smash': '대지 강타', 'ttn.roar': '포효 (페이즈)', 'ttn.chain': '사슬 감김',
 'twa.bell': '봉인석 때림', 'twa.bellbreak': '봉인석 부서짐', 'twa.orb': '파동 발사', 'twa.purify': '정화', 'twa.blade': '가위 날', 'twa.palm': '손바닥 강타', 'twa.scissor': '여섯 팔 가위질',
 'twa.halo': '광륜 단두대', 'twa.chant': '종말의 찬가', 'twa.fall': '머리 추락', 'twa.fail': '찬가 실패 섬광', 'twa.intro': '등장', 'twa.drop': '피눈물', 'twa.stone': '팔 노출',
 'slm.land': '점액 도약 착지', 'slm.spit': '젤리 사출', 'slm.hop': '총총 뛰기', 'slm.split': '분열 포효', 'slm.splat': '분열', 'slm.call': '합체 신호', 'slm.stun': '합체 실패 경직', 'slm.merge': '합체', 'slm.pop': '몸 하나 쓰러짐',
 'hnt.lamp': '등불 켜짐', 'hnt.tele': '매복 예고', 'hnt.chain': '사슬 낫', 'hnt.douse': '소등 습격', 'hnt.black': '암전 (페이즈)', 'hnt.dark': '순간이동 베기 시작', 'hnt.slash': '베기', 'hnt.snare': '올가미에 걸림', 'hnt.sickle': '사슬 낫 적중',
}
OLDV = {'hit': 0.5, 'hurt': 0.75, 'shoot': 0.45, 'boom': 0.55, 'skill': 0.45, 'zap': 0.4, 'item': 0.4, 'chest': 0.6, 'snap': 0.55, 'chain': 0.5, 'draw': 0.5, 'orb': 0.28, 'evolve': 0.55, 'levelup': 0.5, 'roll': 0.5}


def main():
    sfxb = json.load(open(os.path.join(ROOT, 'build', 'sfx', 'sfxb.json'))); sfxs = json.load(open(os.path.join(ROOT, 'build', 'sfx', 'sfxs.json')))
    old = {}   # 키 → 예전 기본 키 (템플릿 호출부에서)
    for m in re.finditer(r"sfx\('(\w+)', '([\w.]+)'\)", open(os.path.join(ROOT, 'src', 'game_template.html'), encoding='utf-8').read()):
        old.setdefault(m.group(2), m.group(1))
    b64 = lambda f: 'data:audio/ogg;base64,' + base64.b64encode(open(os.path.join(ROOT, 'src', 'assets', 'sfx', f), 'rb').read()).decode()
    rows = []; cur = None
    for k in sfxb:
        g = k.split('.')[0]
        if g != cur:
            if cur: rows.append('</table>')
            rows.append(f'<h2>{BOSS.get(g, g)}</h2><table>'); cur = g
        o = old.get(k, 'hit' if k.startswith('pc.') else 'skill' if k.startswith('sk.') else ''); ob = f'<button class="o" onclick="playOld(\'{o}\')">예전</button>' if o in OLDV else ''
        rows.append(f'<tr><td>{LB.get(k, k)}</td><td><button onclick="play(\'{k}\')">새 소리</button> {ob}</td><td class="k">{k}</td></tr>')
    rows.append('</table>')
    html = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>효과음 미리 듣기 v{VER}</title>
<style>body{{background:#140a10;color:#f0e4d0;font:15px 'Malgun Gothic',sans-serif;max-width:820px;margin:24px auto;padding:0 16px}}h1{{font-size:22px;color:#ffd27a}}h2{{font-size:17px;color:#ffb27a;margin:22px 0 6px;border-bottom:1px solid #4a2a2a;padding-bottom:4px}}
table{{width:100%;border-collapse:collapse}}td{{padding:3px 6px;border-bottom:1px solid #2a1a1a}}td.k{{color:#7a6a60;font:12px monospace;text-align:right}}button{{background:#5a1a1a;color:#ffe0c0;border:1px solid #a04a3a;border-radius:4px;padding:3px 12px;cursor:pointer;font:inherit}}
button.o{{background:#2a2a30;border-color:#5a5a6a;color:#c8c8d8}}button:hover{{filter:brightness(1.3)}}#all{{margin:6px 0}}</style></head><body>
<h1>효과음 미리 듣기 (v{VER})</h1><p><small>마왕마다 패턴 소리를 새로 만들었다. [새 소리]는 누를 때마다 음높이가 조금 달라지고, 변형이 있으면 무작위로 바뀐다. [예전]은 지금까지 나던 공용 소리.<br>원숭이 마왕·각성한 원숭이 마왕은 바꾸지 않았다. 맨 아래에 캐릭터 기본 공격·스킬 소리(v10.96)가 있다.</small></p>
<p><small>음량 <input type="range" min="0" max="1" step="0.05" value="0.6" oninput="G&&(G.gain.value=this.value)"></small></p>
{''.join(rows)}
<p><small>원본: OpenGameArt CC0 묶음(StarNinjas · rubberduck · AntumDeluge · qubodup · artisticdude 외) · Kenney — 모두 CC0. 종·싱잉볼·합창·검기 울림 등은 직접 합성.</small></p>
<script>
let AC=null,G=null,BUF=null,OLD=null;const SB={json.dumps(sfxb, separators=(',', ':'))},SO={json.dumps(sfxs, separators=(',', ':'))},OV={json.dumps(OLDV)};
async function init(){{if(AC)return;AC=new AudioContext();G=AC.createGain();G.gain.value=0.6;G.connect(AC.destination);
const ld=u=>fetch(u).then(r=>r.arrayBuffer()).then(b=>AC.decodeAudioData(b));BUF=await ld('{b64('sfxb.ogg')}');OLD=await ld('{b64('sfx.ogg')}');}}
function pl(buf,c,vol){{const s=AC.createBufferSource(),g=AC.createGain();s.buffer=buf;s.playbackRate.value=1+(Math.random()*2-1)*0.04;g.gain.value=vol;s.connect(g);g.connect(G);s.start(0,c[0],c[1]);}}
async function play(k){{await init();if(AC.state==='suspended')AC.resume();const L=SB[k];pl(BUF,L[(Math.random()*L.length)|0],0.6/0.6);}}
async function playOld(k){{await init();const kk=k==='evolve'?'evolve2':k==='levelup'?'level':k;const L=SO[kk];if(!L)return;pl(OLD,L[(Math.random()*L.length)|0],(OV[k]||0.5)/0.6);}}
</script></body></html>'''
    dst = os.path.join(ROOT, 'build', 'sfx', f'효과음 미리듣기 v.{VER}.html')
    open(dst, 'w', encoding='utf-8').write(html); print(dst, os.path.getsize(dst) // 1024, 'KB', len(sfxb), '키')


if __name__ == '__main__':
    main()
