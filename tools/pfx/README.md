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
