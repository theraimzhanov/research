"""Exploratory specification checks, selected AFTER seeing the published result.
Not a preregistered analysis, independent trial, or mobile-framework comparison.
Run reproduce_metr.py first to retrieve the checksum-verified public data.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
REV = '7ff2d7670235f531dff77eff58355bd77392f396'
p = ROOT / '.cache' / 'metr' / REV / 'data_complete.csv'
expected = '1493fc46dc379b15d2c39273fa7a7ee98767ff0d90dea113f300d7338f165746'
assert hashlib.sha256(p.read_bytes()).hexdigest() == expected
raw = pd.read_csv(p)
assert len(raw) == 246 and raw.dev_id.nunique() == 16
BASE = 'np.log(total) ~ ai_treatment + np.log(predicted_time_no_ai)'

def prepare(frame, method='group_mean'):
    d = frame.copy()
    c = 'post_review_implementation_time'
    if method == 'complete_case':
        d = d.dropna(subset=[c])
    elif method == 'group_mean':
        d[c] = d[c].fillna(d.groupby('ai_treatment')[c].transform('mean'))
    elif method == 'group_median':
        d[c] = d[c].fillna(d.groupby('ai_treatment')[c].transform('median'))
    elif method == 'zero':
        d[c] = d[c].fillna(0)
    elif method == 'initial_only':
        d[c] = 0  # deliberately different outcome, not an imputation claim
    else:
        raise ValueError(method)
    d['total'] = d.initial_implementation_time + d[c]
    assert (d.total > 0).all() and d.total.notna().all()
    return d

rows=[]
for name,method,formula in [
    ('published_specification','group_mean',BASE),
    ('complete_case','complete_case',BASE),
    ('treatment_group_median_imputation','group_median',BASE),
    ('zero_review_time_for_missing','zero',BASE),
    ('initial_implementation_only','initial_only',BASE),
    ('developer_fixed_effects','group_mean',BASE+' + C(dev_id)'),
]:
    d=prepare(raw,method)
    model=smf.ols(formula,d).fit(cov_type='cluster',cov_kwds={'groups':d.dev_id},use_t=True)
    beta=float(model.params['ai_treatment']); ci=model.conf_int().loc['ai_treatment']
    rows.append({'specification':name,'n':len(d),'developers':int(d.dev_id.nunique()),
        'effect':float(np.expm1(beta)),'cluster_t_ci95_low':float(np.expm1(ci.iloc[0])),
        'cluster_t_ci95_high':float(np.expm1(ci.iloc[1])),
        'inference_df':float(model.df_resid_inference), 'formula':formula})
assert abs(rows[0]['effect']-0.1883999411634183)<1e-10

# Refit/reimpute after omitting each developer. These are influence diagnostics, not CIs.
loo=[]
for dev in sorted(raw.dev_id.unique()):
    d=prepare(raw[raw.dev_id!=dev]);m=smf.ols(BASE,d).fit()
    loo.append({'omitted_anonymous_dev_id':int(dev),'n':len(d),'effect':float(np.expm1(m.params['ai_treatment']))})

# Exploratory cluster bootstrap: resample 16 developers with replacement,
# carry all tasks per selected developer, recompute group-mean imputation in each sample.
rng=np.random.default_rng(20261205)
ids=sorted(raw.dev_id.unique()); groups=[raw[raw.dev_id==d] for d in ids]
effects=[]
for _ in range(2000):
    d=prepare(pd.concat([groups[i] for i in rng.integers(0,len(ids),len(ids))],ignore_index=True))
    X=np.column_stack([np.ones(len(d)),d.ai_treatment,np.log(d.predicted_time_no_ai)])
    assert np.linalg.matrix_rank(X)==3
    beta=np.linalg.lstsq(X,np.log(d.total),rcond=None)[0][1]
    effects.append(float(np.expm1(beta)))

missing=[]
for treatment,d in raw.groupby('ai_treatment'):
    missing.append({'ai_allowed':bool(treatment),'tasks':len(d),'missing_review_time':int(d.post_review_implementation_time.isna().sum()),
        'observed_review_mean_minutes':float(d.post_review_implementation_time.mean()),
        'observed_review_median_minutes':float(d.post_review_implementation_time.median())})
result={'generated_utc':datetime.now(timezone.utc).isoformat(),'source_commit':REV,'data_sha256':expected,
    'status':'exploratory_post_hoc','specifications':rows,'missingness_by_treatment':missing,
    'leave_one_developer_out':loo,
    'bootstrap':{'unit':'developer, all tasks retained','draws':2000,'seed':20261205,
      'imputation':'recomputed treatment-group means within each draw','percentile_interval95':np.quantile(effects,[.025,.975]).tolist(),
      'median':float(np.median(effects)), 'caveat':'Only 16 observed developer clusters; percentile interval is exploratory, not randomization inference or population validation.'}}
(ROOT/'results/metr-sensitivity.json').write_text(json.dumps(result,indent=2)+'\n')
pd.DataFrame(rows).to_csv(ROOT/'results/metr-specifications.csv',index=False)
print(pd.DataFrame(rows)[['specification','n','effect','cluster_t_ci95_low','cluster_t_ci95_high']].to_string(index=False))
print('Leave-one-out range:',min(x['effect'] for x in loo),max(x['effect'] for x in loo))
print('Bootstrap:',result['bootstrap'])
print('Missingness:',missing)
