"""Check coarse and fine interval results and render CQG figures from archive root."""
from pathlib import Path
from decimal import localcontext
import json
import math
import render
import matplotlib.pyplot as plt
from flint import arb, ctx

ctx.prec = 256
here = Path(__file__).resolve().parent
out = here.parent/'working'/'figures'
out.mkdir(parents=True,exist_ok=True)
steps = [0,3,6,9,18,36]
radii, gains, table = [], [], []
def upper(x):
    n = math.ceil(float(x.upper())*1000)
    assert x.upper() <= arb(n)/1000
    return f"{n/1000:.3f}"
for d in steps:
    coarse, fine = [json.loads((here/f'scan_{d}_{g}.json').read_text())
                    for g in ('64_52_192','128_60_256')]
    assert coarse['nodes']==fine['nodes']
    for k in ['radius','gain']:
        assert arb(coarse[k]).overlaps(arb(fine[k]))
    for k in ['residual','beta']:
        for row, other in zip(coarse[k],fine[k],strict=True):
            for x,y in zip(row,other,strict=True):
                assert arb(x).overlaps(arb(y))
    r,g = (arb(fine[k]) for k in ['radius','gain'])
    radii.append(float(r))
    gains.append(float(g))
    label = f'{d/1000:.3f}' if d else 'Centre only'
    entries = [label,upper(r*10**20),upper(g)]
    for exponent in (-24,-22,-20):
        val=r+g*arb(10)**exponent
        assert val.overlaps(arb(fine['bounds'][str(exponent)]))
        entries.append(upper(val*10**20))
    table.append(' & '.join(entries)+r' \\')
print('\n'.join(table))
(out.parent/'scanrows.tex').write_text('\n'.join(table)+'\n')
plt.rcParams.update({'font.size':9,'axes.labelsize':9,'xtick.labelsize':8.5,'ytick.labelsize':8.5})
with localcontext() as ctxd:
    ctxd.prec=220
    fig=render.limits(render.Evidence(Path.cwd()))
fig.set_size_inches(6,3.6)
fig.subplots_adjust(left=.12,right=.98,wspace=.42,top=.86,bottom=.26)
for ax in fig.axes:
    for item in ax.get_legend().get_texts():
        item.set_fontsize(7.8)
    for item in ax.texts:
        item.set_fontsize(8.1)
fig.axes[0].get_legend().set_bbox_to_anchor((.94,.60))
fig.texts[0].set_fontsize(8)
fig.savefig(out/'figure3.pdf',metadata={'CreationDate':None})
fig,(a,b)=plt.subplots(1,2,figsize=(6,2.65))
fig.subplots_adjust(left=.105,right=.985,bottom=.22,top=.84,wspace=.44)
for ax,vals,title,col in [(a,[x*1e20 for x in radii[1:]],r'a   Noiseless radius  ($10^{-20}$)',render.BLUE),
                          (b,gains[1:],'b   Phase noise gain',render.ORANGE)]:
    ax.plot(steps[1:],vals,'o-',color=col,ms=5,lw=1.3)
    ax.set_xscale('log')
    ax.set_xticks(steps[1:],steps[1:])
    ax.minorticks_off()
    ax.set_title(title,loc='left',weight='bold',fontsize=8.7,pad=9)
    ax.set_xlabel(r'Node spacing  $10^3\Delta$')
    render.guide(ax)
a.set_ylim(1.2,2)
b.set_yscale('log')
b.set_ylim(40,10000)
fig.savefig(out/'figure4.pdf',metadata={'CreationDate':None})
