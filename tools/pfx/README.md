# pixelfx 스킬 이펙트 (v10.65)

`src/assets/pfx/pfx.webp` + `pfx.json`(템플릿 `PXL`)은 받은 도트가 아니라 pixelfx(https://github.com/patch-gg/pixelfx, MIT, `PIXELFX_LICENSE`)로
코드로 그려 구운 이펙트 시트다.

다시 만들기:
```bash
git clone --depth 1 https://github.com/patch-gg/pixelfx ~/ext/pixelfx
mkdir -p ~/ext/pixelfx/src/fx/hs && cp tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/   # 직접 그린 howl · berserk
mkdir -p ~/ext/hsfx && cp tools/pfx/export.mjs tools/pfx/pack.py tools/pfx/specs.json ~/ext/hsfx/
cd ~/ext/hsfx && node export.mjs specs.json && python3 pack.py <저장소>/src/assets/pfx
```
그다음 `pfx.json` 내용을 템플릿의 `const PXL = …;` 한 줄에 붙여 넣는다.
specs.json: 이름 · pixelfx 이펙트 id · 옵션(팔레트는 "PAL.blood" 식) · 잘라 쓸 시간 t0~t1 · fps · margin.

## 마왕 이펙트 둘째 시트 (v10.80)
코드로 그리던 마왕 작은 이펙트(내려찍기·가시·불기둥·폭발·촉수 등 22종)는 `src/assets/pfx/pfxb.webp` + `pfxb.json`(폭 4096).
템플릿의 `const PXLB = …;` 한 줄에 붙여 넣는다(항목마다 `im:'pfxb'`, `pfx()`가 그 그림을 씀). 사양은 `specs_boss.json`.
```bash
cd ~/ext/hsfx && node export.mjs specs_boss.json /root/ext/hsfx/rawb && python3 pack.py <저장소>/src/assets/pfx /root/ext/hsfx/rawb pfxb 4096
```
export.mjs 인자: 사양 파일 · 내보낼 폴더(기본 raw) / pack.py 인자: 출력 폴더 · 읽을 폴더 · 시트 이름 · 폭.
`pfx()` 옵션: `ang`(돌리기, 할퀴기 방향) · `dl`(늦게 시작, 초). 확인 스크린샷 `tools/tests/pfxb1080.py`(도트 확인 빌드 필요).

## 릴세르카 바닥 마법진 (v10.86)
`pfxl.webp`(폭 4096). 그림은 `hs/_lilcircle.js` + `hs/lil-zone.js`·`lil-ball.js`·`lil-spot.js`(위처럼 pixelfx `src/fx/hs/`에 복사).
```bash
cd ~/ext/hsfx && node export.mjs <저장소>/tools/pfx/specs_lil.json /root/ext/hsfx/rawl && python3 pack.py <저장소>/src/assets/pfx /root/ext/hsfx/rawl pfxl 4096
python3 <저장소>/tools/pfx/outline.py <저장소>/src/assets/pfx/pfxl.webp 0.7   # 밝은 얼음 바닥 위에서 보이게 1px 테두리
```
그다음 `pfxl.json`을 템플릿 `const PXLL = …;` 한 줄에.

## 스킬 카드 이펙트 (v10.88)
`pfxc.webp`(폭 2048). 그림은 `hs/k-*.js`(위처럼 pixelfx `src/fx/hs/`에 복사).
```bash
cd ~/ext/hsfx && node export.mjs <저장소>/tools/pfx/specs_card.json /tmp/rawk && NOFADE=1 python3 pack.py <저장소>/src/assets/pfx /tmp/rawk pfxc 2048
```
그다음 `pfxc.json`을 템플릿 `const PXLC = …;` 한 줄에. `NOFADE=1` = 칼날·구슬처럼 모양이 칸 끝까지 닿는 그림은 가장자리를 흐리지 않는다.

## 마왕 기술 이펙트 2차 (v11.06)
`pfxs.webp`(폭 2048). 불구렁이·영벌의 화염죄수(`hs/sn-*`·`cv-*`·`f-ember`, 팔레트 `_lavapal.js`) · 철식 강철이·반업수(`hs/st-*`·`by-*`, `_ironpal.js`) · 타락한 어인왕(`hs/kg-*`, `_seapal.js`).
```bash
cp tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/
cd ~/ext/hsfx && node export.mjs <저장소>/tools/pfx/specs_lava.json /tmp/rawv && NOFADE=1 python3 pack.py <저장소>/src/assets/pfx /tmp/rawv pfxs 2048
```
그다음 `pfxs.json`을 템플릿 `const PXLS = …;` 한 줄에. 이어 붙이는 타일(참호 `sntrench`·균열 `sncrack`·빛줄기 `bylaser`·자력선 `stmag`·고통의 줄 `cvbeam`)은 원점이 왼쪽 끝이고 가로가 정확히 주기(32 또는 16px)여야 한다 — 칸 밖으로 빛(`glow`)이 새면 잘라 낸 폭이 달라져 이음매가 생긴다. pixelfx는 반투명 점(`dot` 알파)을 체크 무늬로 그리므로, 바닥 빛은 어두운 색을 꽉 칠하고 게임에서 'lighter'로 더해 그린다(`fheat`).

## 마왕 기술 이펙트 3차 (v11.07)
`pfxt.webp`(폭 2048). 영원의 온실주(`hs/gr-*`) · 파리지옥(`hs/vf-*`) · 해군 제독(`hs/ad-*`) · 티탄(`hs/tt-*`), 팔레트 `_gardpal.js`(도트 하트 `heart()` 포함). 사양 `specs_gard.json`, 시트 이름 `pfxt`, 템플릿 `const PXLT = …;`. 호를 따라 늘어놓는 타일은 게임의 `pfxArc`, 한 번짜리 그림을 기존 효과 목록의 진행도로 그릴 땐 `pfxP`.

## 마왕 기술 이펙트 4차 (v11.08)
`pfxu.webp`. 스켈레톤(`hs/sk-*`) · 타락천사 심판의 빛(`hs/an-judge`) · 쌍두천사(`hs/tw-*`, 흐린 칼날 줄은 `tw-blade` + `opts.dim`, 흡수 고리 핏빛은 `tw-absorb` + `opts.red`) · 마안 안광(`hs/ey-laser`), 팔레트 `_holypal.js`. 사양 `specs_holy.json`, 템플릿 `const PXLU = …;`.


## v11.21 핵심 패시브 시트
`pfxp.webp`(폭 4096, v11.23에 전부 다시 그림 — 화면 1배). 도구 `_hq.js`(입체 명암·기운·결), 그림 `co-shade`·`co-blood`·`co-bow`·`co-deep`·`co-gun`·`co-liz`, 늑대 뼈대 `_shadewolf.js`. 목록은 `core_list.json`. **v11.24부터 터짐·참격·불길은 굵은 도트 도구 `_px.js`(한 점 = 화면 2px, 8색 고정)로 그린 `co-px.js`를 쓴다** — 목록 6번째 값 2 = 굵은 도트. 한 번에 굽기: `bash tools/pfx/core_bake.sh`.
```bash
python3 tools/pfx/core_spec.py                       # core_list.json → specs_core.json
python3 tools/pfx/core_prev.py tools/pfx/specs_core.json /tmp/prev.png 3 coshrun,cobite   # 미리보기 (배율, 이름들)
cp tools/pfx/hs/*.js ~/ext/pixelfx/src/fx/hs/ && cp tools/pfx/{export.mjs,pack.py} ~/ext/hsfx/ && cd ~/ext/hsfx
node export.mjs <저장소>/tools/pfx/specs_core.json /tmp/rawp && SORT=1 NOFADE=1 python3 pack.py <저장소>/src/assets/pfx /tmp/rawp pfxp 4096   # 1분쯤 · 시험 중엔 METHOD=2
```
그리고 `pfxp.json`을 템플릿 `const PXLP =` 줄에 붙인다.

## v11.26 플레이어 스킬 개편 시트
`pfxq.webp`(폭 4096) · 사양 `specs_skill.json` · 표 `PXLQ`. 한 점 = 화면 2px(배율 2로만). 굽기 `bash tools/pfx/skill_bake.sh` — 표를 템플릿에 자동으로 넣는다.

## v11.29 검수에서 고른 새 그림
`pfxr.webp`(플레이어 스킬 · `ln_spec.py` · 그림 `sk-ln.js`·`wv2.js`)와 `pfxx.webp`(마왕 · `boss_spec.py` · 그림 `bx-ln.js`). 굽기 `bash tools/pfx/ln_bake.sh`, `bash tools/pfx/ln_bake.sh boss2 pfxx PXLX`. 패시브는 `core_bake.sh`(파일이 `co-ln`이면 새 그림). 새로 그릴 땐 선이 아니라 속이 찬 덩어리와 빛으로 그린다.
