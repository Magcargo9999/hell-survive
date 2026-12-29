# 마왕 기술 선 그림 목록 → specs_boss2.json ([이름, 길이, fps, 기준 배율: 예전에 부르던 배율이 이 값이면 화면 2배])
import json,os
L=[('sk_slam',.85,16,2.3),('mk_slam',.85,16,2.2),('st_slam',.85,16,2),('sk_spike',.95,16,1.05),('by_blade',.95,16,1),('st_spike',.95,16,2),('frw_spike',.85,16,.85),('sk_pillar',1.1,16,1.45),('sn_pillar',1.1,16,1.4),('ex_rock',.9,16,1.4),('sn_burst',1.0,16,2.4),('st_claw',.45,20,2.8),('by_claw',.45,20,2.6),('eye_tent',1.2,12,1.35),('tox_gas',1.6,12,2.4),('tox_core',.7,18,2.4),('adm_boom',.85,16,1.5),('adm_blast',.75,16,1.5),('by_smite',.95,16,2),('gr_shatter',.7,16,1.6),('vf_bleed',.85,16,2.3),('mk_slash',.5,18,2.1),('mk_spin',.65,18,2.7),('grboom',.5,18,1.7),('vfsboom',.5,20,1.67),('adspawn',.7,16,1.6),('ttring',.65,18,1.8)]
N=float(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../src/game_template.html')).read().split('const STL = ')[1].split('slR: ')[1].split(',')[0])*.55/64   # 쇳물 웅덩이 기준 배율
L+=[('stpool',1.2,10,N),('sttrail',.8,10,2.8),('stbreath',.5,16,1.6),('fheat',1,12,2.2),('skwave',.3,20,1.9),('skpillar',.95,16,2),('skspike',.85,16,1.05),('grring',1.6,10,2.3),('grpollen',.85,15,3.2),('twpalm',.6,18,115/60),('twting',.35,20,1.6),('twabsg',.45,20,2),('twabsr',.45,20,2),('mgeject',.75,16,2),('adslash',.5,20,1),('bylaser',.4,20,1),('eylaser',.4,20,1),('ttwave',.5,16,1)]
KEEP=['frw_spike', 'ttring', 'ttwave', 'twabsg', 'twabsr', 'twpalm', 'twting', 'vfsboom']   # 검수에서 고른 것만 (v11.29)
L=[e for e in L if e[0] in KEEP]
TILE=('bylaser','eylaser','ttwave')
json.dump([{"im":"pfxx","name":n,"id":"hs/bx-ln","fps":f,"margin":0 if n in TILE else 1,"t0":0,"t1":round(d-1/f+.0005,4),"opts":{"m":n,"d":d}} for n,d,f,b in L],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'specs_boss2.json'),'w'),indent=0)
json.dump({n:b for n,d,f,b in L},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'boss2_base.json'),'w'))
