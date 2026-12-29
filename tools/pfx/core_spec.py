"""core_list.json {이름: [파일, 동작, 길이(초), fps, 반복, 화면 배율(굵은 도트 2), 색]} → specs_core.json"""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); out = []
for n, v in json.load(open(D + '/core_list.json')).items():
    f, m, d, fps, loop = v[:5]; o = dict(m=m, d=d)
    if len(v) > 6 and v[6]: o['c'] = v[6]
    out.append(dict(im='pfxp', name=n, id='hs/' + f, fps=fps, margin=1 if f == 'co-ln' else 2, t0=0 if loop else 0.5 / fps, t1=round(d - (1 if loop else 0.5) / fps + 1e-4, 4), opts=o))
json.dump(out, open(D + '/specs_core.json', 'w'), indent=0); print(len(out))
