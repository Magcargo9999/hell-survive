"""v10.67 이모지 정리: 필요한 것은 도트 아이콘(ic/drawIc), 나머지는 삭제. 주석(//, /* */)과 PATCH 기록 줄은 건드리지 않는다."""
import re, sys
P = 'src/game_template.html'
s = open(P, encoding='utf-8').read()
NAMES = "lock unlock trophy syringe soul coin ticket stone heart snow fire bubble gear full book sparkle clock warn ok no sword skull chain mute wind crown note up dice drop sigil".split()
def sp(n): return f'<span class="pi pi-{n}"></span>'
def one(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (a[:80], c); s = s.replace(a, b)
# ---------- 1) 정적 HTML ----------
one('<button id="fsBtn">⛶ 전체화면</button>', f'<button id="fsBtn">{sp("full")}전체화면</button>')
one('title="업적">🏆 업적<i></i>', f'title="업적">{sp("trophy")}업적<i></i>')
one('<button id="setBtn">⚙ 설정</button>', f'<button id="setBtn">{sp("gear")}설정</button>')
one('style="border-color:#ff9a3a">⚔ 보스 러시</button>', f'style="border-color:#ff9a3a">{sp("sword")}보스 러시</button>')
one('class="sm">💠 영혼 상점</button>', f'class="sm">{sp("soul")}영혼 상점</button>')
one('class="sm">📚 수집</button>', f'class="sm">{sp("book")}수집</button>')
one('font-weight:700">⚠ 큰 대가, 큰 보상', f'font-weight:700">{sp("warn")}큰 대가, 큰 보상')
one('font-size:16px">🎲 무엇이 나올지는', 'font-size:16px">무엇이 나올지는')
one('<span style="color:#ff9a8a">☠ 정말 위험할', '<span style="color:#ff9a8a">정말 위험할')
one('<h2>✨ 스킨 가챠 ✨</h2>', '<h2>스킨 가챠</h2>')
one('font-weight:bold">🎫 보유 스킨 뽑기권', f'font-weight:bold">{sp("ticket")}보유 스킨 뽑기권')
one('<h2 style="color:#ff8aa8">💗 마왕 심장</h2>', '<h2 style="color:#ff8aa8">마왕 심장</h2>')
one('<h2>🏆 업적</h2>', '<h2>업적</h2>')
for e in '🎓 👹 😇 👼'.split(): one(f'<div class="etcrow"><div><b>{e} ', '<div class="etcrow"><div><b>')
s = s.replace('<small>◆ 1000</small>', f'<small>{sp("soul")}1000</small>').replace('<small>◆ 9000', f'<small>{sp("soul")}9000')
one(".dex.trophy::after { content: '🏆'; position: absolute; top: 2px; right: 4px; font-size: 16px; }",
    f".dex.trophy::after {{ content: ''; position: absolute; top: 3px; right: 4px; width: 16px; height: 16px; background: var(--uiIc) no-repeat; background-size: {16*len(NAMES)}px 16px; background-position: -{16*NAMES.index('trophy')}px 0; image-rendering: pixelated; }}")
# ---------- 2) JS 안의 HTML ----------
one("${u.cond.ok ? '✔ 조건 달성' : '🔒 조건 미달성'}", "${u.cond.ok ? ic('ok') + '조건 달성' : ic('lock') + '조건 미달성'}")
one("pk.textContent = u.locked ? '🔒 잠김' :", "pk.innerHTML = u.locked ? ic('lock') + '잠김' :")
one("x.textContent = '✕ 삭제'", "x.textContent = '삭제'")
one('싫은 카드는 ✕ 삭제', '싫은 카드는 [삭제]')
one("' 🔓 한계 돌파'", "' [한계 돌파]'")
one("b.textContent = '✔ 받음'", "b.textContent = '받음'")
one("b.textContent = '🔒 미달성'", "b.innerHTML = ic('lock') + '미달성'")
one('<span class="ai">${a.icon}</span>', '<span class="ai">${ic(a.icon, 2)}</span>')
one("const get = owned ? '✔ 보유 중' : C.cond ? `🔒 ${C.cond}", "const get = owned ? '보유 중' : C.cond ? `${ic('lock')}${C.cond}")
one("C.price ? `🔒 영혼 상점 ${C.price} 영혼 조각`", "C.price ? `${ic('lock')}영혼 상점 ${C.price} 영혼 조각`")
one("${C.name}${owned ? '' : ' 🔒'}</b>", "${C.name}${owned ? '' : ' ' + ic('lock')}</b>")
one("${SAVE.ch.tr[q.k] ? '✔' : '🔒'} <b>", "${SAVE.ch.tr[q.k] ? ic('ok') : ic('lock')}<b>")
one("$('rushBtn').textContent = ro ? '⚔ 보스 러시' : '⚔ 보스 러시 🔒'", "$('rushBtn').innerHTML = ic('sword') + '보스 러시' + (ro ? '' : ' ' + ic('lock'))")
one("$('chBtn').textContent = o ? '∞ 챌린지 모드' : '∞ 챌린지 🔒'", "$('chBtn').innerHTML = o ? '∞ 챌린지 모드' : '∞ 챌린지 ' + ic('lock')")
one("${a > m ? '🔒 ' : ''}", "${a > m ? ic('lock') : ''}")
one("${n > m ? '🔒 ' : ''}", "${n > m ? ic('lock') : ''}")
one("+ `<br><span style=\"color:#9be7ff\">💠 금화", "+ `<br><span style=\"color:#9be7ff\">${ic('soul')}금화")
one("`  ·  💉 주사기 +${chal.syrN}`", "`  ·  ${ic('syringe')}주사기 +${chal.syrN}`")
one("🏆 새 업적: ${chal.achNew.map(a => a.icon + ' ' + a.name)", "${ic('trophy')}새 업적: ${chal.achNew.map(a => ic(a.icon) + a.name)")
# 결과 화면(innerHTML)
for a, b in [('">⏱ ${rush.timeTxt()}', '">${ic(\'clock\')}${rush.timeTxt()}'), ('">🏅 보상 등급', '">보상 등급'), ('— 🎫 스킨 뽑기권 ×${rush.reward.tix} · 💎 ${HG[', "— ${ic('ticket')}스킨 뽑기권 ×${rush.reward.tix} · ${ic('stone')}${HG["),
             ('">💗 얻은 심장:', '">${ic(\'heart\')}얻은 심장:'), ('">🏆 업적 달성: ${rush.ach.name}  (시작 화면 🏆 업적에서', '">${ic(\'trophy\')}업적 달성: ${rush.ach.name}  (시작 화면 [업적]에서'),
             ('">🔓 ⚔ 보스 러시 모드 해금!', '">${ic(\'unlock\')}보스 러시 모드 해금!'), ('">✨ ${P.dropGot}', '">${P.dropGot}'), ('">☠ 새 난이도 [타락한 혈랑]', '">새 난이도 [타락한 혈랑]'),
             ('">🎁 보물 획득:', '">보물 획득:'), ('">⚔ 마왕에게 준 피해', '">마왕에게 준 피해')]:
    one(a, b)
s = s.replace('">🔓 ', '">${ic(\'unlock\')}')   # 해금 안내 줄들 (innerHTML)
one("const tbl = BR_REWARD.map(r => `${r.n}개 ${r.name}: 🎫${r.tix} · ${HG[r.stone].name} 마석 · 💉${", "const tbl = BR_REWARD.map(r => `${r.n}개 ${r.name}: ${ic('ticket')}${r.tix} · ${ic('stone')}${HG[r.stone].name} 마석 · ${ic('syringe')}${")
one("회 · 🎫 ${SAVE.rush.tix | 0} · 💉 ${SAVE.rush.s", "회 · ${ic('ticket')}${SAVE.rush.tix | 0} · ${ic('syringe')}${SAVE.rush.s")
one("<b>★ ${dexSkName(fk, k)}</b> · ⏱ 쿨타임", "<b>★ ${dexSkName(fk, k)}</b> · ${ic('clock')}쿨타임")
one("$('dexHelp').innerHTML = `🏆 트로피", "$('dexHelp').innerHTML = `${ic('trophy')}트로피")
one("${SAVE.ch.tr[t.k] ? '✔' : '🔒'}", "${SAVE.ch.tr[t.k] ? '○' : '×'}")
# ---------- 3) 캔버스: 아이콘으로 ----------
one("floatNum(e.x, e.y - e.r - 24, '❄' + e.cryoN, '#bfefff')", "floatNum(e.x, e.y - e.r - 24, '' + e.cryoN, '#bfefff', 'snow')")
one("floatNum(P.x, P.y - 130, '💗 ' + hTitle(h), HG[hg].col)", "floatNum(P.x, P.y - 130, hTitle(h), HG[hg].col, 'heart')")
one("floatNum(e.x, e.y - e.r * 2 - 14, '❄ 빙결', '#9fe0ff')", "floatNum(e.x, e.y - e.r * 2 - 14, '빙결', '#9fe0ff', 'snow')")
one("`+${v} 💠`, '#bff4ff')", "`+${v}`, '#bff4ff', 'soul')")
one("`+${n * v} 💰`, '#ffe28a')", "`+${n * v}`, '#ffe28a', 'coin')")
one("floatNum(P.x, P.y - 100, '🔒 스킬 봉인!', '#ffd08a')", "floatNum(P.x, P.y - 100, '스킬 봉인', '#ffd08a', 'lock')")
one("P.sealK === 'skill' ? `🔒 스킬 봉인 ${TTN.sealT}초` : `🔒 기본 공격 봉인 ${TTN.sealT}초`, '#ffd08a')", "P.sealK === 'skill' ? `스킬 봉인 ${TTN.sealT}초` : `기본 공격 봉인 ${TTN.sealT}초`, '#ffd08a', 'lock')")
one("floatNum(e.x, e.y - 190, '⚠ 5초 뒤 마왕 체력 회복!', '#ff9a9a')", "floatNum(e.x, e.y - 190, '5초 뒤 마왕 체력 회복', '#ff9a9a', 'warn')")
for g, n in [('❄', 'snow'), ('✨', 'sparkle'), ('☠', 'skull'), ('⛧', 'sigil'), ('💉', 'syringe')]:
    s = re.sub(r"(edgeArrow\([^;]*?, ')" + g + r"(', )", r"\g<1>" + n + r"\2", s)
one("ctx.fillStyle = '#10200c'; ctx.font = 'bold 15px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('☠', 0, -19);", "drawIc('skull', 0, -19, 1);")
one("ctx.fillStyle = '#9bff6a'; ctx.font = 'bold 17px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('☠', 0, 1);", "drawIc('skull', 0, 0, 1);")
one("{ name: '돌격병', ic: '⚡',", "{ name: '돌격병', ic: 'sword',"); one("{ name: '주술사', ic: '✦',", "{ name: '주술사', ic: 'sigil',"); one("{ name: '자폭병', ic: '💣',", "{ name: '자폭병', ic: 'fire',")
one("ctx.strokeText(Q.ic, x, y - top - (e.pfx ? 26 : 10)); ctx.fillText(Q.ic, x, y - top - (e.pfx ? 26 : 10));", "drawIc(Q.ic, x, y - top - (e.pfx ? 26 : 10) - 6, 2);")
one("ctx.font = '26px ' + FONT; ctx.textAlign = 'left'; ctx.fillStyle = '#fff'; ctx.fillText(q.a.icon, x + 10, y + 32);", "drawIc(q.a.icon, x + 26, y + 22, 2); ctx.textAlign = 'left';")
one("ctx.fillText('🏆 업적 달성!  ' + q.a.name", "ctx.fillText('업적 달성  ' + q.a.name"); one("보상 💠${q.a.reward", "보상 영혼 조각 ${q.a.reward")
# 업적 아이콘 → 아이콘 이름
AM = {'🏰':'crown','🍄':'crown','🌿':'crown','🌊':'crown','❄':'crown','🔥':'crown','⛓':'crown','🏮':'crown','⚔':'sword','💗':'heart','🩸':'drop','💃':'snow',
      '📿':'skull','🐍':'skull','👑':'crown','🪞':'skull','🐋':'skull','🐯':'skull','🪷':'sparkle','🍀':'dice','🎵':'note','🎶':'note','🥁':'note','🎸':'note','🎹':'note',
      '🎼':'note','🎤':'note','⏱':'clock','☠':'skull','🕰':'clock','⌛':'clock','🌌':'clock','📯':'up','📈':'up','🔱':'up','🌠':'up','🚨':'warn','🗡':'sword','💀':'skull',
      '🌋':'fire','💠':'soul','💎':'stone','🎇':'fire','🎰':'coin','🪙':'coin','⛧':'sigil','🔮':'sigil','♾':'sigil','💉':'syringe'}
def achfix(m):
    e = m.group(2); return m.group(1) + AM[e] + m.group(3)
s, n1 = re.subn(r"(icon: ')(\S+?)(')", lambda m: achfix(m) if m.group(2) in AM else m.group(0), s)
a0 = s.index('const CH_ACH = ['); a1 = s.index('];', a0)
blk = re.sub(r"(\['c_\w+', ')(\S+?)(')", lambda m: achfix(m), s[a0:a1]); s = s[:a0] + blk + s[a1:]
# 업적의 남은 특수 아이콘 (k_ttn 등 ⛓은 처치 업적 → 해골)
for k in ['k_ttn', 'k_stl', 'k_cvt', 'k_bear', 'k_tig', 'k_dok', 'k_rud', 'k_snk', 'k_byu', 'k_whl', 'k_slm', 'k_hnt']:
    s = re.sub(r"(id: '" + k + r"', icon: ')\w+(')", r"\1skull\2", s)
s = re.sub(r"(id: 'k_hnt', icon: ')\w+(')", r"\1skull\2", s)
# ---------- 4) ✦ / ✔ ✖ / ➜ ----------
s = s.replace("'✦ 레전더리 심장 출현! ✦'", "'레전더리 심장 출현'").replace("'✦ 레전더리 심장 획득! ✦'", "'레전더리 심장 획득'")
s = s.replace("`✦ EXP +", "`EXP +").replace("   ✦ EXP +", "   EXP +").replace("'💰 JACKPOT! 💰'", "'황금 비'")
s = s.replace('<i>➜</i>', '<i>→</i>')
# ---------- 5) 남은 이모지: 코드 부분에서 삭제 (주석·PATCH 줄 제외) ----------
EM = re.compile('(?:[\U0001F300-\U0001FAFF☀-⛿✀-➿⌀-⏿⬀-⯿]️?) ?')
SAFE = set('★◆●○▲▼◀▶♥☑☐')
out = []; inblk = False; cnt = 0
for line in s.split('\n'):
    st = line.lstrip()
    if st.startswith("['v") or st.startswith('//') or st.startswith('*') or st.startswith('/*') and '*/' not in st: 
        if st.startswith('/*') and '*/' not in st: inblk = True
        out.append(line); continue
    if inblk:
        if '*/' in line: inblk = False
        out.append(line); continue
    m = re.search(r"(?<![:'\"\\/])//(?![^'\"`]*['\"`]\s*[,)+;])", line)
    code, com = (line[:m.start()], line[m.start():]) if m else (line, '')
    def rep(mm):
        global cnt
        ch = mm.group(0).strip()
        if ch in SAFE: return mm.group(0)
        if ch == '✦': return '◆ '
        if ch == '✔': cnt += 1; return '○ '
        if ch == '✖': cnt += 1; return '× '
        cnt += 1; return ''
    code = EM.sub(rep, code)
    out.append(code + com)
s = '\n'.join(out)
open(P, 'w', encoding='utf-8').write(s)
print('generic removed', cnt)
