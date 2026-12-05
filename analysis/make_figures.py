"""Render audit figures. Hypothetical costs are kept separate from study data."""
import os
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'.cache/matplotlib'))
os.environ.setdefault('XDG_CACHE_HOME',str(ROOT/'.cache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
out=ROOT/'results/figures';out.mkdir(exist_ok=True)
s=json.loads((ROOT/'results/metr-sensitivity.json').read_text())
labels=['Published specification','Complete cases','Group-median imputation','Missing review set to zero','Initial implementation only','Developer fixed effects']
r=s['specifications']; y=np.arange(len(r))
e=np.array([v['effect'] for v in r])*100
lo=np.array([v['cluster_t_ci95_low'] for v in r])*100
hi=np.array([v['cluster_t_ci95_high'] for v in r])*100
fig,ax=plt.subplots(figsize=(9,4.5),layout='constrained')
ax.errorbar(e,y,xerr=[e-lo,hi-e],fmt='o',color='#176b86',capsize=4)
ax.axvline(0,color='#a12d3d',linestyle='--',linewidth=1)
ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlabel('Adjusted completion-time change with AI allowed (%)')
ax.set_title('METR released data: exploratory sensitivity checks\n95% developer-clustered t intervals; 16 developers',loc='left')
fig.savefig(out/'metr-sensitivity.png',dpi=180);plt.close(fig)
a=json.loads((ROOT/'results/mobiledev-audit.json').read_text())
fig,ax=plt.subplots(figsize=(8,4.2),layout='constrained')
keys=['Android Native','Flutter','React Native'];values=[a['framework_counts'][k] for k in keys]
b=ax.barh(keys,values,color=['#176b86','#548c57','#ad8439']);ax.invert_yaxis()
ax.bar_label(b,labels=[f'{n} ({n/407:.1%})' for n in values],padding=5)
ax.set_xlim(0,390);ax.set_xlabel('Published task count (407 total)')
ax.set_title('MobileDev-Bench: unequal framework coverage\nTable 2 audit; native iOS absent; models not rerun',loc='left')
fig.savefig(out/'mobiledev-composition.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4.8),layout='constrained')
x=np.linspace(1,2.5,151)
for s0 in [1,.8,.6,.4]:
 required=(x-1+s0*.2)/(x*s0)
 ax.plot(x,required*100,label=f'{s0:.0%} of baseline effort affected by AI')
ax.axhline(100,color='#a12d3d',linestyle='--',linewidth=1)
ax.text(1.03,103,'Above 100%: infeasible under these assumptions',fontsize=9,color='#a12d3d')
ax.set_ylim(0,180);ax.set_xlim(1,2.5)
ax.set_xlabel('Dual-native / cross-platform baseline effort ratio')
ax.set_ylabel('Required reduction in AI-addressable native effort (%)')
ax.set_title('Hypothetical cost break-even — not observed data\nCross-platform reduction: 20% of addressable effort; equal shares',loc='left')
ax.legend(loc='upper left',bbox_to_anchor=(0,0.98),fontsize=8,frameon=False)
fig.savefig(out/'hypothetical-cost-thresholds.png',dpi=180);plt.close(fig)
print('Rendered 3 standalone figures')
