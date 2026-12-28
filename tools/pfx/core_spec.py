"""core_list.json {이름: [파일, 동작, 길이(초), fps, 반복]} → specs_core.json"""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); out = []
for n, (f, m, d, fps, loop) in json.load(open(D + '/core_list.json')).items():
    out.append(dict(im='pfxp', name=n, id='hs/' + f, fps=fps, margin=2, t0=0 if loop else 0.5 / fps, t1=round(d - (1 if loop else 0.5) / fps + 1e-4, 4), opts=dict(m=m, d=d)))
json.dump(out, open(D + '/specs_core.json', 'w'), indent=0); print(len(out))
