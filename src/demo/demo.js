/* ===== v10.78 웹 데모 (--demo 빌드에만 들어간다 · src/demo/demo.js — build.py가 'window.__G = {' 바로 앞에 끼워 넣는다) =====
   지하 1~10층(1지옥 마왕성 · 2지옥 버섯 동굴)까지만 열린다. 3지옥 이후 · 보스 러시 · 지하 11층 이후 해금 조건은 '정식판'으로 잠근다.
   세이브 키는 본 게임 그대로 (데모 주소는 출처가 달라 깃허브 웹판 세이브와 섞이지 않는다). */
var DEMO_LINKS = { form: '', formEnv: '', donate: '' };   // ← 여기만 채운다: form = 구글 폼 '미리 채워진 링크' · formEnv = 환경 칸의 entry.숫자 · donate = 후원 주소 (빈 값이면 그 줄을 숨긴다)
var DEMO_BOSS = ['monkey', 'eye', 'slm', 'skel', 'angel', 'shk', 'tox'];   // 지하 1~10층에 나오는 마왕
var DEMO_KILL = { boss: 1, boss2: 1, boss27: 1, boss4: 1, boss6: 1, boss7: 1, boss8: 1, boss3: 1, boss5: 1, boss25: 1 };   // 데모 안에서 잡을 수 있는 마왕의 도감 키 (혈랑왕 · 챌린지 촉수마왕 · 삼위일체 포함)
function demoAch(a) {   // 업적 창에 보일 업적 (3지옥 이후 · 보스 러시 · 후반 마왕 업적은 숨기고 개수만 알린다)
  if (a.rush || a.manual) return false;
  if (typeof a.tier === 'number' && a.tier > OPEN_TIER) return false;
  if (a.heart) return a.heart === 'fw' || DEMO_BOSS.includes(a.heart);
  if (a.kill && /^boss\d*$/.test(a.kill)) return !!DEMO_KILL[a.kill];
  return true;
}
function demoDexOk(o, t) {   // 잠긴 도감 칸의 안내 문구를 그대로 둬도 되나 (3지옥 이후 이름·층·패턴이 드러나면 false)
  if (t === 'char') return true;
  if (t === 'heart') return o.name === '타락한 혈랑의 심장' || DEMO_BOSS.some(k => BH[k] && o.name === BH[k] + '의 심장');
  if (/온실주|뿌리 꽃봉오리/.test(o.name || '')) return false;   // 영원의 온실주(챌린지)는 데모에서 안 나온다
  const h = String(o.hint || ''), ns = [...h.matchAll(/지하 (\d+)/g)].map(m => +m[1]);
  if (ns.length) return ns.every(n => n <= OPEN_TIER + 1);
  return !h || /∞ 챌린지|판마다 15%|숨은 마왕|비밀 조건|타락천사 판|미니 보스 \(Lv|히든 마물|무한의 삼위일체/.test(h);
}
function demoDex(o, t) { if (!demoDexOk(o, t)) { o.on = false; o.trophy = false; o.hint = '<br>정식판'; } }   // 예전 세이브를 옮겨 와 이미 잡은 후반 마왕도 데모에선 가린다
function demoEnv() {   // 피드백 폼에 미리 넣는 환경 (개인 정보 없음): 버전 · 브라우저 · 현재/최고 층 · 캐릭터
  const ua = navigator.userAgent, m = ua.match(/(Edg|OPR|Firefox|Chrome|Version)\/(\d+)/), br = m ? ({ Edg: 'Edge', OPR: 'Opera', Version: 'Safari' }[m[1]] || m[1]) + ' ' + m[2] : 'unknown';
  const mob = /Mobi|Android|iPhone|iPad/.test(ua) ? ' (모바일)' : '';
  const cur = state !== 'menu' && P ? P.tier : SAVE.diff.sel | 0, ch = CHARS[(state !== 'menu' && P && P.char) || selChar];
  return `데모 ${GAME_VER} · ${br}${mob} · ${floorName(cur | 0)} / 최고 ${floorName(SAVE.diff.max | 0)} · ${ch ? ch.name : '-'}`;
}
function demoFormUrl() {
  const f = DEMO_LINKS.form; if (!f) return '';
  if (!DEMO_LINKS.formEnv) return f;
  return f + (f.includes('?') ? '&' : '?') + encodeURIComponent(DEMO_LINKS.formEnv) + '=' + encodeURIComponent(demoEnv());
}
function demoOpen(u) { if (!u) return; const w = window.open(u, '_blank', 'noopener'); if (w) w.opener = null; }
function demoBoxOpen() {
  if (!['menu', 'pause', 'dead', 'win'].includes(state)) return;   // 게임 중엔 일시정지(또는 결과 화면)에서만
  $('dFormRow').style.display = DEMO_LINKS.form ? '' : 'none';
  $('dDonRow').style.display = DEMO_LINKS.donate ? '' : 'none';
  $('dNone').style.display = DEMO_LINKS.form || DEMO_LINKS.donate ? 'none' : '';
  show('demoBox', true);
}
function demoEnd() {   // 지하 10층 마왕을 쓰러뜨린 결과 화면
  $('overStats').innerHTML += `<br><span class="demoend">데모는 여기까지다 — 지하 11층부터는 정식판에서 이어진다</span>`
    + `<br><button class="sm" id="dEndFb">${ic('note')}의견 보내기</button>`;
  $('dEndFb').onclick = () => { if (DEMO_LINKS.form) demoOpen(demoFormUrl()); else demoBoxOpen(); };   // 폼 링크가 아직 없으면 의견·후원 창
}
{
  $('demoBtn').addEventListener('click', demoBoxOpen);
  $('pDemoBtn').addEventListener('click', demoBoxOpen);
  $('dFormBtn').addEventListener('click', () => demoOpen(demoFormUrl()));
  $('dDonBtn').addEventListener('click', () => demoOpen(DEMO_LINKS.donate));
  $('demoClose').addEventListener('click', () => show('demoBox', false));
  const hh = $('hHelp'); if (hh) hh.innerHTML = hh.innerHTML.replace(/심장이 떨어지는 마왕 \d+종:[^.<]*?(?=<br>|\. |$)/, '심장이 떨어지는 마왕(데모): ' + DEMO_BOSS.filter(k => BH[k]).map(k => BH[k]).join(' · ') + ' — 나머지는 정식판');
  SAVE.diff.clr = Math.min(SAVE.diff.clr | 0, OPEN_TIER);   // 옮겨 온 예전 세이브의 깬 층 기록도 데모 범위로
  buildCards(); updateDiff(); try { chMenu(); } catch (_) {}
}
window.__DEMO = { links: DEMO_LINKS, formUrl: demoFormUrl, env: demoEnv, boxOpen: demoBoxOpen, rushReady: () => rushReady(), ach: demoAch, heart: () => openHeart(), gacha: () => openGacha() };   // 테스트(tools/tests/demo1078.py)용
