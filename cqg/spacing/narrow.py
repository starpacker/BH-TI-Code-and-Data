"""Transport the weighted norm to the central half-annulus."""
from pathlib import Path
import sys
import json
import scan
from flint import arb

original = scan.rr.make_problem

def narrow(root, panels, nodes):
    rows, shapes, targets, change = original(root, panels, nodes)
    def transport(f):
        previous = None
        def evaluate(k, t):
            nonlocal previous
            if previous is not None:
                panel, point, value = previous
                if k == panel and point.contains(t) and t.contains(point):
                    return value
            s = arb(17)/4 + (t-4)/2
            value = f(panels//4 + k//2, s)/arb(2).sqrt()
            previous = k, t, value
            return value
        return evaluate
    return list(map(transport,rows)), list(map(transport,shapes)), list(map(transport,targets)), change

if __name__ == '__main__':
    scan.rr.make_problem = narrow
    args = list(map(int,sys.argv[1:]))
    data = scan.scan(*args)
    data['support'] = [4.25,4.75]
    path = Path(__file__).with_name('half_'+'_'.join(map(str,args))+'.json')
    path.write_text(json.dumps(data,indent=2)+'\n')
    print(path.name,data['radius'],data['gain'])
