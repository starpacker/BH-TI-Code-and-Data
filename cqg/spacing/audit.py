"""Check the manuscript's pole bounds and archived six-row noise numbers."""
from pathlib import Path
from itertools import product
import ast
import json
from flint import arb, ctx
import replay_recovery as rr

ctx.prec = 512
out = Path(__file__).resolve().parent.parent/'replay'
old = rr.verify_certificate(rr.POLE2)
for tag in ('128','160'):
    new = rr.verify_certificate(out/f'q2-{tag}.json')
    for field in ['center','derivative','parent']:
        assert old[field].overlaps(new[field]), field
    assert new['Rouche_left_upper'] < arb('4.28e-23')
    assert new['Rouche_right_lower'] > arb('8.02e-18')
    assert abs(new['parent']) > arb('6.10')
    print('q2',tag,'passed')
q = json.loads((out/'q4.json').read_text())
ref = json.loads(rr.POLE4.read_text())
assert q['center_binary']==ref['center_binary']
for key in ['D','Dprime']:
    assert rr.parse_acb_ball(q[key]).overlaps(rr.parse_acb_ball(ref[key]))
for d in [q,ref]:
    assert d['rouche_strict'] and arb(d['rouche_lhs']) < arb('1.37e-34')
    assert arb(d['rouche_rhs']) > arb('1.18e-24')
p = next(x for x in json.loads(rr.PARENTS4.read_text())['records'] if arb(x['a']).overlaps(arb(1)/4))
assert arb(p['q_box_radius']) > arb(q['radius'])
assert abs(rr.parse_acb_ball(p['determinant'])) > arb('.742')
print('q4 passed with archived shifted parent')
frozen = Path('reports/phase_06_r/reproduction/annular-three-node-v1.json')
def families(path):
    return json.loads(path.read_text())['estimator_families']
for j,(row,run) in enumerate(zip(families(frozen),families(out/'fixed.json'),strict=True)):
    assert row['estimator']==run['estimator']
    D=ast.literal_eval(row['estimator'])
    gains=[]
    for signs in product((-1,1),repeat=6):
        gains.append(sum(sum(s*arb(v[k]) for s,v in zip(signs,D))**2 for k in range(2)).sqrt())
    g=max(gains,key=float)
    assert abs(g-arb(('70.384975','691.795378')[j>0])) < arb('.000001')
    assert arb(run['componentwise_noise_gain_upper']) < arb(('71.98','722.95')[j>0])
    assert arb(run['unit_radius_error_upper']) < arb(('1.805e-18','1.303e-20')[j>0])
    print(j,'vertex gain',float(g),'sum bound',float(arb(run['componentwise_noise_gain_upper'])))
