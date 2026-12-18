"""Enclose the actual worst error of each fixed complex projection."""
import json
import sys
from pathlib import Path
from flint import arb, ctx

ctx.prec = 192
here = Path(__file__).resolve().parent
N = 2048
angles = [arb.pi()*i/N for i in range(N)]
directions = [(t.cos(),t.sin()) for t in angles]
loss = (arb.pi()/(2*N)).cos()
levels = [-24,-22,-20]

def enclose(record):
    S = [[arb(s) for s in row] for row in record['residual']]
    B = [[arb(b) for b in row] for row in record['beta']]
    pairs = []
    for x,y in directions:
        q = S[0][0]*x*x + 2*S[0][1]*x*y + S[1][1]*y*y
        pairs.append((q.nonnegative_part().sqrt(),sum(abs(a*x+b*y) for a,b in B)))
    result = {}
    for k in levels:
        eta=arb(10)**k
        vals=[r+eta*g for r,g in pairs]
        lo=max(v.lower() for v in vals)
        hi=max(v.upper() for v in vals)/loss
        assert lo > 0 and lo <= arb(record['bounds'][str(k)]).upper()
        result[k]=lo.union(hi)
    return result

def compare(prefix, filename, expected):
    results={}
    for d in (0,3,6,9,18,36):
        records=[json.loads((here/f'{prefix}_{d}_{grid}.json').read_text())
             for grid in ('64_52_192','128_60_256')]
        coarse,fine=records
        nodes = [809-d,809,809+d] if d else [809]
        for record, grid in zip(records, [(64,52,192),(128,60,256)], strict=True):
            assert record['nodes']==[f"0.{node:03}" for node in nodes]
            assert (record['panels'],record['order'],record['bits'])==grid
            assert len(record['beta'])==2*len(nodes)
            if prefix=='half':
                assert record['support']==[4.25,4.75]
        for key in ('radius','gain'):
            assert arb(coarse[key]).overlaps(arb(fine[key]))
        for key in ('beta','residual'):
            for x,y in zip(coarse[key],fine[key],strict=True):
                assert all(arb(i).overlaps(arb(j)) for i,j in zip(x,y,strict=True))
        a,b=map(enclose, records)
        assert all(a[k].overlaps(b[k]) for k in levels)
        results[d]=b
        print(d,*[str(b[k]*10**20) for k in levels])
    for k in levels:
        winners=[d for d in results if all(results[d][k]<results[j][k] for j in results if d!=j)]
        print(k,winners)
        if expected is not None:
            assert winners == [expected[k]]
    # Verify the outward intervals and separation thresholds printed in the frequency spacing comparison.
    checks = ([(-24,9,'1.34020','1.34022','1.3927'),
               (-22,36,'2.46840','2.46842','3.0357')] if prefix=='scan'
              else [(-24,36,'.02376','.02378','.02998')])
    for k,d,left,right,floor in checks:
        assert arb(left) < results[d][k]*10**20 < arb(right)
        assert all(row[k]*10**20 > arb(floor) for j,row in results.items() if j!=d)
    if '--check' in sys.argv:
        saved=json.loads((here/filename).read_text())
        assert set(saved)==set(map(str,results))
        for d,row in results.items():
            for k,value in row.items():
                assert arb(saved[str(d)][str(k)]).contains(value)
    else:
        (here/filename).write_text(json.dumps(results,default=str,indent=2)+'\n')
compare('scan','directional.json',{-24:9,-22:36,-20:36})
compare('half','half_errors.json',{-24:36,-22:36,-20:36})
