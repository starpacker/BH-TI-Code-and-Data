"""Run with the v1.0.0 archive on PYTHONPATH. All errors for complex T4."""
from itertools import product
from pathlib import Path
import json
import sys
from flint import arb, arb_mat, ctx
import replay_recovery as rr

def scan(step, panels, order, bits):
    ctx.prec = bits
    nodes = [f"0.{j:03}" for j in ([809-step,809,809+step] if step else [809])]
    rows, shapes, _, change = rr.make_problem(Path.cwd(), panels, nodes)
    residual, weights, singular = rr.compute_design(rows, shapes, panels, order)
    transform = rr.submatrix(change, range(4), [2,3])
    gram = transform.transpose()*residual*transform
    radius = rr.eigenvalues(gram)[-1].sqrt()
    beta = weights*transform
    gains = []
    for signs in product([-1,1], repeat=len(rows)):
        z = arb_mat([list(signs)])*beta
        gains.append((z[0,0]**2 + z[0,1]**2).sqrt())
    gain = arb(max(g.lower() for g in gains)).union(max(g.upper() for g in gains))
    if not (radius > 0 and gain > 0):
        raise ArithmeticError('unresolved projection')
    return dict(nodes=nodes, panels=panels, order=order, bits=bits,
                radius=str(radius), gain=str(gain), beta=rr.as_strings(beta),
                residual=rr.as_strings(gram), trial_singular_values=singular.tolist(),
                bounds={str(k):str(radius+gain*arb(10)**k) for k in (-24,-22,-20,-18)})

if __name__ == '__main__':
    args = list(map(int,sys.argv[1:]))
    result = scan(*args)
    path = Path(__file__).with_name('scan_'+'_'.join(map(str,args))+'.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(path.name, result['radius'], result['gain'], flush=True)
