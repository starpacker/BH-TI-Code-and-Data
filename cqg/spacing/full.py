"""Run independent jobs with an optional concurrency limit."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
out = here.parent / 'replay'
jobs = int(os.environ.get('CQG_JOBS', '1'))
if jobs < 1:
    raise ValueError("CQG_JOBS must be positive")

def run(args):
    print('Running', *args, flush=True)
    subprocess.run([sys.executable, *map(str,args)],check=True)

stationary = Path('reports/phase_07/goal75')
tasks = [
    [stationary/'replay_recovery.py','--six','--panels',64,'--order',52,'--out',out],
    ['src/phase6r_three_node.py','--root','.','--out',out/'fixed.json'],
    ['src/p3_v9_jost_certificate.py','--center','data/raw/p3/v9/jost_certificate_final.json','--out',out/'q4.json'],
    ['packet-checks/contractions.py','.',out/'A07.json'],
    ['packet-checks/ah2.py','--out',out/'AH2.json'],
]
for n in (160,128):
    tasks.append(['src/p6r_quadrupole_pole.py','--profile',n,'--out',out/f'q2-{n}.json'])
for grid in [(128,60,256),(64,52,192)]:
    for script in ('scan.py','narrow.py'):
        for d in (3,6,9,18,36,0):
            tasks.append([here/script,d,*grid])
with ThreadPoolExecutor(max_workers=jobs) as pool:
    list(pool.map(run,tasks))
run([stationary/'compare_recovery.py',stationary,out])
