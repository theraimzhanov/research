"""Arithmetic audit of manually transcribed paper tables; NOT a model rerun."""
from pathlib import Path
import csv,json,hashlib
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'sources/extractions/mobiledev-table2.csv'
rows=list(csv.DictReader(p.open())); by=defaultdict(int)
for r in rows:by[r['framework']]+=int(r['tasks'])
assert len(rows)==19 and sum(by.values())==407
assert dict(by)=={'Flutter':63,'Android Native':328,'React Native':16}
sorted_rows=sorted(rows,key=lambda r:int(r['tasks']),reverse=True)
rates=[]
q=ROOT/'sources/extractions/mobiledev-table9.csv'
for r in csv.DictReader(q.open()):
    resolved=int(r['resolved']); denominator=int(r['nominal_tasks'])
    rates.append({'retrieval':r['retrieval'],'model':r['model'],'reported_percent':float(r['reported_rate_percent']),
        'resolved':resolved,'nominal_tasks':denominator,'all_407_task_percent':100*resolved/denominator})
result={'source':'S8; manually transcribed Tables 2 and 9, visually inspected PDF pages 5 and 21',
 'input_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest(),q.name:hashlib.sha256(q.read_bytes()).hexdigest()},
 'framework_counts':dict(by),'framework_percent':{k:100*v/407 for k,v in by.items()},
 'top_four_repositories':[{'repository':r['repository'],'tasks':int(r['tasks'])} for r in sorted_rows[:4]],
 'top_four_share':sum(int(r['tasks']) for r in sorted_rows[:4])/407,
 'flutter_zulip_share':51/63,'rn_nmf_share':11/16,
 'rates':rates,
 'interpretation':'All-407 rates are conservative denominator standardizations from published resolved counts, not reruns or corrections to the authors metric. Automated table caption excludes missing predictions; exact per-model denominators and oracle exclusions need released run records.'}
(ROOT/'results/mobiledev-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
