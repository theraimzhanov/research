"""Hypothetical break-even scenarios, never empirical cost estimates."""
from pathlib import Path
import csv,json,math
ROOT=Path(__file__).resolve().parents[1]
def threshold(r,s_native,s_cross,a_cross,extra_cost=0):
    if r<=0 or not 0<s_native<=1 or not 0<=s_cross<=1 or not 0<=a_cross<=1:
        raise ValueError('Invalid ratio/share/effect')
    return (r-1+s_cross*a_cross+extra_cost)/(r*s_native)
# Known boundary and example checks, including an impossible break-even case.
assert math.isclose(threshold(1,1,1,.2),.2)
assert math.isclose(threshold(200/120,1,1,.2),.52)
assert math.isclose(threshold(200/120,.6,.6,.2),.7866666666666667)
assert threshold(2,.4,.6,.2)>1
rows=[]
for share in [1,.8,.6,.4]:
 for ratio in [1,1.25,1.5,200/120,2,2.5]:
  for cross_gain in [0,.1,.2,.3,.4,.5]:
   a=threshold(ratio,share,share,cross_gain)
   # Verify direct substitution gives equal normalized cost at the threshold.
   assert math.isclose(ratio*(1-share*a),1-share*cross_gain,abs_tol=1e-12)
   rows.append({'scenario_type':'hypothetical_not_measured','native_to_cross_baseline_cost_ratio':ratio,
    'ai_addressable_share_both':share,'cross_platform_addressable_effort_reduction':cross_gain,
    'required_native_addressable_effort_reduction':a,
    'feasible_with_0_to_100_percent_reduction':0<=a<=1})
with (ROOT/'results/cost-sensitivity.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
print('PASS: 144 hypothetical scenarios and analytic break-even checks')
