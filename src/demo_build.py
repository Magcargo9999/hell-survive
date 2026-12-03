"""v10.78 웹 데모 빌드 (build.py --demo 가 부른다). 정식 빌드 결과는 건드리지 않는다.
- patch(): 템플릿에서 바꿀 문자열을 하나씩 assert s.count(...) == 1 로 확인한 뒤 치환 + src/demo/의 CSS·HTML·JS를 끼워 넣는다
- minify(): 인라인 스크립트를 terser로 압축 (--demo-min)
- write(): demo/ 폴더(index.html · sw.js · og-image.jpg · index.html이 실제로 부르는 src/assets 파일만) + build/hell survive demo v.N.NN.zip
"""
import os, re, shutil, subprocess, sys, zipfile

MAX_FILE = 25 * 1024 * 1024   # Cloudflare Pages 파일 하나 한도 (25 MiB)


def R(s, a, b):
    assert s.count(a) == 1, ('데모 치환 대상이 정확히 1번 나와야 한다', s.count(a), a[:80])
    return s.replace(a, b)


def patch(s, here, demo_url):
    rd = lambda n: open(os.path.join(here, 'demo', n), encoding='utf8').read()
    # 1) 플래그 · 범위
    s = R(s, 'const DEMO = false;', 'const DEMO = true;')
    s = R(s, 'const OPEN_TIER = 44, TOP_TIER = 44;', 'const OPEN_TIER = 9, TOP_TIER = 44;')   # 지하 1~10층 (TOP_TIER는 그대로 → 3지옥 이후 탭은 '정식판' 잠금)
    s = R(s, "${n > OPEN_TIER ? '<small>준비 중</small>' : ''}", "${n > OPEN_TIER ? '<small>정식판</small>' : ''}")
    s = R(s, "n > OPEN_TIER ? '아직 준비 중인 층'", "n > OPEN_TIER ? '정식판에서 열린다'")
    s = R(s, "b.innerHTML = `${a > m ? ic('lock') : ''}${h + 1}지옥`;", "b.innerHTML = `${a > m ? ic('lock') : ''}${h + 1}지옥${a > OPEN_TIER ? '<small class=\"dfull\">정식판</small>' : ''}`;")
    s = R(s, "b.dataset.tip = `${HELL_SET[floorSet(a)] || ''} · 지하 ${a + 1}~${z + 1}층` + (a > m", "b.dataset.tip = a > OPEN_TIER ? '정식판에서 열린다' : `${HELL_SET[floorSet(a)] || ''} · 지하 ${a + 1}~${z + 1}층` + (a > m")
    s = R(s, '(지금 열린 곳: ${floorName(OPEN_TIER)}까지)', '(데모는 ${floorName(OPEN_TIER)}까지 · 이후는 정식판)')
    # 2) 보스 러시: 늘 잠김 (예전 처치 기록이 있어도)
    s = R(s, 'const rushReady = () => BRO || MBL ||', 'const rushReady = () => false && (BRO || MBL ||')
    s = R(s, '(SAVE.dex.kills.boss16 | 0) > 0 || (SAVE.dex.kills.boss19 | 0) > 0;', '(SAVE.dex.kills.boss16 | 0) > 0 || (SAVE.dex.kills.boss19 | 0) > 0);')
    s = R(s, "if (ro) delete $('rushBtn').dataset.tip; else $('rushBtn').dataset.tip = '지하 25층 마왕(릴세르카)을 쓰러뜨리면 열린다'; }",
          "$('rushBtn').innerHTML = ic('sword') + '보스 러시 ' + ic('lock') + '<small class=\"dfull\">정식판</small>'; $('rushBtn').dataset.tip = '정식판에서 열린다'; }")
    s = R(s, "'보스 러시: 지하 25층 마왕(팔한지옥의 대공작 릴세르카)을 쓰러뜨리면 열린다'", "'보스 러시는 정식판에서 열린다'")
    # 3) 해금 조건이 지하 11층 이후인 캐릭터 (마계 물고기)
    s = R(s, "cond: '지하 20층 마왕을 쓰러뜨리면 해금'", "cond: '정식판에서 해금'")
    s = R(s, 'if (!SAVE.chars.fish && rushOpen())', 'if (false && !SAVE.chars.fish && rushOpen())')
    s = R(s, "${c === 'ghost' ? '' : ' (유니크 마물은 한 판에 한 번씩 등장)'}", "${c === 'ghost' || c === 'fish' ? '' : ' (유니크 마물은 한 판에 한 번씩 등장)'}")
    # 4) ∞ 챌린지: 3지옥 이후 마왕·미니 보스와 영원의 온실주(정식 출시에서도 빠짐)를 뺀다
    s = R(s, "brPool().filter(k => !CH_FIELD_NO.includes(k)).concat(['ab', 'grn', 'tri']", "brPool().filter(k => !CH_FIELD_NO.includes(k) && DEMO_BOSS.includes(k)).concat(['ab', 'tri']")
    s = R(s, ", { k: 'adm', img: 'zom' }, { k: 'qn', img: 'lad' }, { k: 'lil', img: 'frw' }]", "]")
    # 5) 데모 끝 (지하 10층 마왕 처치 결과 화면)
    s = R(s, "  show('overBox', true);\n}\n/* v6.30 보스 등장 확률",
          "  if (win && !chal && !rush && !P.fwRun && (P.tier | 0) >= OPEN_TIER) demoEnd();\n  show('overBox', true);\n}\n/* v6.30 보스 등장 확률")
    # 6) 업적 · 도감 · 심장: 3지옥 이후 이름·층이 드러나지 않게
    s = R(s, 'const n = ACH.filter(a => SAVE.ach.done[a.id]).length;', 'const AL = ACH.filter(demoAch), n = AL.filter(a => SAVE.ach.done[a.id]).length;')
    s = R(s, '$(\'achSum\').textContent = `달성 ${n} / ${ACH.length}', '$(\'achSum\').textContent = `달성 ${n} / ${AL.length} · 정식판 업적 ${ACH.length - AL.length}개 더')
    s = R(s, '  for (const a of ACH) {\n    const done = !!SAVE.ach.done[a.id]', '  for (const a of AL) {\n    const done = !!SAVE.ach.done[a.id]')
    s = R(s, '  const add = (gr, o) => {\n    const S3 = ST[curT];', '  const add = (gr, o) => {\n    demoDex(o, curT);\n    const S3 = ST[curT];')
    s = R(s, "    gr = sec(BH[bk] + '의 심장');", "    gr = sec(DEMO_BOSS.includes(bk) ? BH[bk] + '의 심장' : '??? 의 심장 · 정식판');")
    # 7) 버전 · 제목 · 공유 태그
    s = R(s, "$('setVer').textContent = GAME_VER;", "$('setVer').textContent = '데모 ' + GAME_VER;")
    s = R(s, '<title>먹이에서 마왕까지</title>', '<title>먹이에서 마왕까지 — 데모</title>')
    s = R(s, '<meta property="og:title" content="먹이에서 마왕까지 | From Prey to Demon Lord">', '<meta property="og:title" content="먹이에서 마왕까지 — 데모 | From Prey to Demon Lord">')
    s = R(s, '<meta property="og:url" content="https://magcargo9999.github.io/hell-survive/">\n', f'<meta property="og:url" content="{demo_url}">\n' if demo_url else '')
    img = (demo_url + 'og-image.jpg?v=3') if demo_url else 'og-image.jpg?v=3'
    s = R(s, '<meta property="og:image" content="https://magcargo9999.github.io/hell-survive/og-image.jpg?v=3">', f'<meta property="og:image" content="{img}">')
    s = R(s, '<meta name="twitter:image" content="https://magcargo9999.github.io/hell-survive/og-image.jpg?v=3">', f'<meta name="twitter:image" content="{img}">')
    # 8) 의견·후원: 오른쪽 위 버튼 · 일시정지 버튼 · 창 · Esc
    s = R(s, '<div id="topBtns">', '<div id="topBtns"><button id="demoBtn"><span class="pi pi-note"></span>의견·후원</button>')
    s = R(s, '<button id="quitBtn" class="sm">그만두기</button></div>', '<button id="pDemoBtn" class="sm">의견·후원</button><button id="quitBtn" class="sm">그만두기</button></div>')
    s = R(s, '<div class="overlay" id="overBox">', rd('demo.html') + '\n<div class="overlay" id="overBox">')
    s = R(s, "  if (e.code === 'Escape' && isOpen('routeBox')) show('routeBox', false);\n  else if (e.code === 'Escape' && isOpen('setBox'))",
          "  if (isOpen('demoBox')) { if (e.code === 'Escape') show('demoBox', false); return; }\n  if (e.code === 'Escape' && isOpen('routeBox')) show('routeBox', false);\n  else if (e.code === 'Escape' && isOpen('setBox'))")
    s = R(s, '</head>', '<style>\n' + rd('demo.css') + '</style>\n</head>')
    s = R(s, 'window.__G = {', rd('demo.js') + '\nwindow.__G = {')
    return s


def minify(s):
    """가장 큰 인라인 <script>(게임 본체)를 terser로 압축한다. 이름은 그대로 두고(mangle 끔: 전역 이름을 테스트·데모 코드가 쓴다) 공백·주석만 줄인다."""
    m = max(re.finditer(r'<script>(.*?)</script>', s, re.S), key=lambda q: len(q.group(1)))
    src = m.group(1)
    tmp = os.path.join(os.path.dirname(__file__), '..', 'build', '_demo_src.js'); os.makedirs(os.path.dirname(tmp), exist_ok=True)
    open(tmp, 'w', encoding='utf8').write(src)
    out = subprocess.run(['npx', '--yes', 'terser', tmp, '--compress', 'passes=1', '--ecma', '2020', '--comments', 'false'], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr[:2000]
    return s[:m.start(1)] + out.stdout + s[m.end(1):]


def write(s, root, here, drop, assets):
    out = os.path.join(root, 'demo')
    if os.path.isdir(out): shutil.rmtree(out)
    os.makedirs(out)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(s)
    for f in ('sw.js', 'og-image.jpg'): shutil.copy(os.path.join(root, f), os.path.join(out, f))
    used = sorted(set(re.findall(r"src/assets/([^'\"?\s)]+)\?v=", s)))   # index.html이 실제로 부르는 그림·글꼴만
    for p in used:
        d = os.path.join(out, 'src', 'assets', p); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy(os.path.join(here, 'assets', p), d)
    ofl = os.path.join(here, 'assets', 'font', 'Galmuri_OFL.md')   # 글꼴 라이선스(SIL OFL)는 같이 배포
    if os.path.exists(ofl) and any(p.startswith('font/') for p in used): shutil.copy(ofl, os.path.join(out, 'src', 'assets', 'font', 'Galmuri_OFL.md'))
    big = []; total = 0; n = 0
    for dp, _, fs in os.walk(out):
        for f in fs:
            p = os.path.join(dp, f); z = os.path.getsize(p); total += z; n += 1
            if z > MAX_FILE: big.append((p, z))
    assert not big, ('Cloudflare Pages 한도(25 MiB)를 넘는 파일', big)
    ver = re.search(r"const GAME_VER = 'v([\d.]+)'", s).group(1)
    zp = os.path.join(root, 'build', f'hell survive demo v.{ver}.zip'); os.makedirs(os.path.dirname(zp), exist_ok=True)
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        for dp, _, fs in os.walk(out):
            for f in sorted(fs):
                p = os.path.join(dp, f); z.write(p, os.path.relpath(p, out))   # zip 맨 위에 index.html
    print(out, f'파일 {n}개 · {total / 1048576:.1f} MB · 그림 {len(used)}개 (빠진 3지옥 이후 그림 {len(drop)}종)')
    print(zp, f'{os.path.getsize(zp) / 1048576:.1f} MB')
