"""Probe a formal branch transition; this is not a minimum-size optimizer."""
from pathlib import Path
import json
import hashlib
import math
from model import NonidealEquilibrium,Parameters,HydrogenEOS,Opacity,match_surface

HERE=Path(__file__).resolve().parent


def main():
    eos=HydrogenEOS();op=Opacity();runs=[]
    for tolerance in [2e-7,2e-8]:
        low,high=4.5e31,6e31;trace=[]
        for i in range(21):
            mid=math.sqrt(low*high)
            eq=NonidealEquilibrium(Parameters(mid,2,convection='efficient',conduction=False,
                                              max_radius_m=1e12,rtol=tolerance),eos,op).solve()
            trace.append(dict(n_c_m3=mid,interior_status=eq.status))
            if eq.status=='photosphere_match':high=mid
            else:low=mid
        eq=NonidealEquilibrium(Parameters(high,2,convection='efficient',conduction=False,
                                          max_radius_m=1e12,rtol=tolerance),eos,op).solve()
        result=match_surface(eq)
        runs.append(dict(rtol=tolerance,nonmatching_density_m3=low,matching_density_m3=high,
                         trace=trace,result=result))
        print(tolerance,high,result.get('radius_m'),result['flags'],flush=True)
    out=dict(purpose='Branch sensitivity, not a qualified radius or a minimum',runs=runs,
             sha256={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                     ('model.py','microphysics.py','refine_branch.py','data-manifest.json')})
    (HERE/'results/branch-transition.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':main()
