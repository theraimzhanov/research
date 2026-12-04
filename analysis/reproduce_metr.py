"""Reproduce the authors' core regression; do not reinterpret it as mobile evidence."""
import hashlib
import importlib.metadata
import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
REV = '7ff2d7670235f531dff77eff58355bd77392f396'
BASE = f'https://raw.githubusercontent.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/{REV}/'
HASHES = {
    'regression.py': '41307fa0b2f617eb815fdaaf41ee18c04fb7332eab118e86c1556154f496afd6',
    'data_complete.csv': '1493fc46dc379b15d2c39273fa7a7ee98767ff0d90dea113f300d7338f165746',
}
cache = ROOT / '.cache' / 'metr' / REV
cache.mkdir(parents=True, exist_ok=True)
for name, expected in HASHES.items():
    path = cache / name
    if not path.exists():
        with urllib.request.urlopen(BASE + name, timeout=30) as response:
            content = response.read()
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f'Checksum mismatch: {name}')
        path.write_bytes(content)
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f'Cached checksum mismatch: {name}')

import pandas as pd
spec = importlib.util.spec_from_file_location('metr_original', cache / 'regression.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
raw = pd.read_csv(cache / 'data_complete.csv')
assert len(raw) == 246 and raw['issue_id'].nunique() == 246
assert raw['dev_id'].nunique() == 16
assert set(raw['ai_treatment']) == {0, 1}
assert raw['initial_implementation_time'].notna().all()
assert (raw['predicted_time_no_ai'] > 0).all()
missing = int(raw['post_review_implementation_time'].isna().sum())
df = module.add_total_implementation_time_column(
    module.impute_missing_post_review_time_values(raw.copy()))
assert (df['total_implementation_time'] > 0).all()
effect, cis = module.run_regression(df)
assert round(float(effect), 3) == 0.188, 'Core result differs from upstream README'
result = {
    'run_at_utc': datetime.now(timezone.utc).isoformat(),
    'source_commit': REV,
    'source_sha256': HASHES,
    'python': sys.version.split()[0],
    'packages': {p: importlib.metadata.version(p) for p in ['numpy', 'pandas', 'scipy', 'statsmodels']},
    'issues': len(raw),
    'developers': int(raw['dev_id'].nunique()),
    'ai_allowed_issues': int((raw['ai_treatment'] == 1).sum()),
    'ai_disallowed_issues': int((raw['ai_treatment'] == 0).sum()),
    'missing_post_review_times': missing,
    'missing_post_review_fraction': missing / len(raw),
    'adjusted_time_effect_exp_beta_minus_one': float(effect),
    'confidence_intervals_95': {k: list(v) for k, v in cis.items()},
    'interpretation': 'Positive effect means longer completion time with AI allowed; not a mobile-framework comparison.',
    'scope': 'Reproduction of released data/code, not independent replication or verification of data collection.',
}
(ROOT / 'results').mkdir(exist_ok=True)
(ROOT / 'results' / 'metr-reproduction.json').write_text(json.dumps(result, indent=2) + '\n')
completed = subprocess.run([sys.executable, str(cache / 'regression.py'), '--input-data', str(cache / 'data_complete.csv')], capture_output=True, text=True, check=True)
(ROOT / 'results' / 'metr-upstream-output.txt').write_text(completed.stdout)
print(json.dumps(result, indent=2))
print(completed.stdout)
