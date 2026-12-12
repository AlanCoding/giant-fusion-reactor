"""Bounded nonideal scan and optical-depth/convergence sensitivity checks."""
from pathlib import Path
from dataclasses import asdict,replace
import hashlib
import json
import platform
import numpy as np
import scipy
from model import NonidealEquilibrium,Parameters,HydrogenEOS,Opacity,match_surface,IdealEquilibrium

HERE=Path(__file__).resolve().parent


def main():
    eos=HydrogenEOS();opacity=Opacity();rows=[];profiles={};selected={}
    densities=[1e30,1e31,3e31,4.5e31,6e31,1e32,3e32,1e33,3e33,1e34]
    def calculate(name,p,tau=100.,save=False):
        eq=NonidealEquilibrium(p,eos,opacity).solve()
        result=match_surface(eq,tau_base=tau)
        row=dict(name=name,parameters=asdict(p),interior_status=eq.status,
                 central_material_pressure_Pa=eq.pgc,
                 **{key:val for key,val in result.items() if key!='atmosphere'})
        if result['matched']:
            a=result['atmosphere']
            row['surface']={key:val for key,val in a.items() if not isinstance(val,list)}
        if save:
            selected[name]=row
            z=eq.profile(points=301)
            if result['matched']:
                base=eq.state_at_ratio(result['base_flux_ratio']);mask=z['t']>=base['t']
            else:mask=np.ones(len(z['t']),dtype=bool)
            indices=np.flatnonzero(mask)[::max(int(np.sum(mask))//240,1)]
            profiles[name]=dict(interior={key:z[key][indices].tolist() for key in
                                        ('radius','t','rho','pg','mass','luminosity','frad','fconv','flux','opacity_supported','eos_valid')},
                                atmosphere=result.get('atmosphere'))
        print(name,result['status'],round(result.get('radius_m',0)/1000,2),result['flags'],flush=True)
        return row
    for temp in [1.,2.]:
        for mode in ['radiative','efficient']:
            for n in densities:
                name=f'{temp:g}keV_{n:g}_{mode}'
                save=(temp==1 and n in [1e32,1e34]) or (temp==2 and n in [4.5e31,6e31])
                p=Parameters(n,temp,convection=mode,conduction=False,max_radius_m=1e12,rtol=2e-6)
                rows.append(calculate(name,p,save=save))
    sensitivities=[]
    for mode in ['radiative','efficient']:
        p=Parameters(1e32,1,convection=mode,conduction=False,max_radius_m=1e12,rtol=2e-6)
        for tau in [10.,1000.]:
            sensitivities.append(calculate(f'tau{tau:g}_{mode}',p,tau=tau))
        sensitivities.append(calculate(f'tight_{mode}',replace(p,rtol=2e-8,max_log_step=.025)))
        for factor in [.3,3.]:
            sensitivities.append(calculate(f'opacity{factor:g}_{mode}',replace(p,opacity_factor=factor)))
    controls=[]
    for n,temp in [(1e32,1),(1e34,1),(4.5e31,2),(6e31,2)]:
        for mode in ['radiative','efficient']:
            old=IdealEquilibrium(Parameters(n,temp,convection=mode,conduction=False,max_radius_m=1e12)).solve().summarize()
            controls.append({key:old[key] for key in ('parameters','status','radius_m','mass_kg','luminosity_W','flags')})
    matches=[r for r in rows if r['matched']]
    result=dict(model_version='nonideal-gray-atmosphere-v1',
                provenance=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                                sha256={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                                        ('model.py','microphysics.py','run_screen.py','data-manifest.json')}),
                configuration=dict(central_temperatures_keV=[1,2],central_densities_m3=densities,
                                   tau_base=100,conduction=False,maximum_radius_m=1e12),
                counts=dict(cases=len(rows),formal_atmosphere_matches=len(matches),
                            passes_implemented_checks=sum(r.get('passes_implemented_checks',False) for r in rows)),
                sweep=rows,selected=selected,sensitivities=sensitivities,ideal_no_conduction_controls=controls)
    (HERE/'results/summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    (HERE/'results/profiles.json').write_text(json.dumps(profiles,separators=(',',':'),allow_nan=False)+'\n')
    print(json.dumps(result['counts']))


if __name__=='__main__':main()
