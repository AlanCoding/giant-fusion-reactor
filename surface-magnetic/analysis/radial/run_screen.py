"""Run the bounded radial screen and save compact, reproducible result cards."""
from pathlib import Path
from dataclasses import replace
import argparse
import hashlib
import json
import platform
import numpy as np
import scipy
from model import Equilibrium, Parameters

HERE=Path(__file__).resolve().parent


def compact(result):
    keys=['status','passes_implemented_checks','flags','radius_m','luminosity_W','mass_kg',
          'surface_temperature_K','surface_flux_W_m2','boundary_gas_field_T','gravity_pressure_fraction',
          'central_electron_degeneracy','maximum_electron_degeneracy','maximum_coupling',
          'central_He3_buildup90_years','energy_replacement_years','surface_balance_ratio',
          'independent_luminosity_relative_error','independent_mass_relative_error']
    return dict(n_c_m3=result['parameters']['central_n_m3'],
                kT_c_keV=result['parameters']['central_kT_keV'],
                convection=result['parameters']['convection'],
                **{key:result[key] for key in keys})


def run(config_path, output):
    config=json.loads(config_path.read_text())
    output.mkdir(parents=True,exist_ok=True)
    rows=[]
    for temperature in config['central_temperatures_keV']:
        for mode in config['transport_closures']:
            for density in config['central_densities_m3']:
                p=Parameters(density,temperature,convection=mode,
                             max_radius_m=config['maximum_radius_m'],
                             minimum_temperature_K=config['minimum_temperature_K'])
                eq=Equilibrium(p).solve()
                rows.append(compact(eq.summarize()))
            roots=[x for x in rows if x['kT_c_keV']==temperature and x['convection']==mode and x['status']=='photosphere_match']
            print(f'kT={temperature:g} keV, {mode}: {len(roots)}/{len(config["central_densities_m3"])} formal surface matches',flush=True)
    selected={}; profiles={}
    cases={
        'dilute_1keV': Parameters(1e20,1),
        'hot_convective': Parameters(4.5e31,2,convection='efficient'),
        'hot_radiative': Parameters(4.5e31,2),
        'compact_radiative': Parameters(1e32,1),
        'dense_convective': Parameters(1e32,1,convection='efficient'),
        'extreme_density': Parameters(1e34,1),
        'no_gravity_hot': Parameters(4.5e31,2,gravity=False),
    }
    baseline=cases['hot_convective']
    for name,changed in [('opacity_half',dict(opacity_factor=.5)),
                         ('opacity_double',dict(opacity_factor=2.)),
                         ('no_conduction',dict(conduction=False)),
                         ('prompt_heating',dict(heating='prompt_to_he3')),
                         ('tighter_tolerance',dict(rtol=2e-9,max_log_step=.025,start_log_radius=-16.)),
                         ('prompt_heating_denser',dict(heating='prompt_to_he3',central_n_m3=6e31)),
                         ('opacity_half_denser',dict(opacity_factor=.5,central_n_m3=6e31))]:
        cases[name]=replace(baseline,**changed)
    for name,p in cases.items():
        eq=Equilibrium(p).solve()
        selected[name]=eq.summarize(points=2401)
        if name in ['hot_convective','hot_radiative','compact_radiative','dense_convective','no_gravity_hot']:
            z=eq.profile(points=401)
            # Retain the physically informative outer thermal drop, including a
            # sparse selection of logarithmic-temperature coordinates there.
            indices=np.unique(np.r_[np.arange(0,len(z['radius']),max(len(z['radius'])//240,1)),len(z['radius'])-1])
            profiles[name]={key:np.asarray(z[key])[indices].tolist() for key in
                            ['radius','t','n','pressure','pg','luminosity','mass','frad','fcond','fconv','flux']}
        print(f'{name}: {selected[name]["status"]}; R={selected[name]["radius_m"]/1000:.6g} km',flush=True)
    # Locate a *formal branch transition*, not a viable minimum, at 2 keV.
    low,high=4e31,4.5e31
    trace=[]
    for _ in range(12):
        mid=(low*high)**.5
        eq=Equilibrium(replace(baseline,central_n_m3=mid)).solve()
        trace.append(dict(n_c_m3=mid,status=eq.status))
        if eq.status=='photosphere_match':high=mid
        else:low=mid
    transition_eq=Equilibrium(replace(baseline,central_n_m3=high)).solve()
    transition=transition_eq.summarize(points=2401)
    matches=[row for row in rows if row['status']=='photosphere_match']
    ranges={}
    for mode in config['transport_closures']:
        rr=[row['radius_m'] for row in matches if row['convection']==mode]
        ranges[mode]=dict(count=len(rr),sampled_radius_m_range=[min(rr),max(rr)] if rr else None)
    result=dict(model_version=config['model_version'], config=config,
                provenance=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                                model_sha256=hashlib.sha256((HERE/'model.py').read_bytes()).hexdigest(),
                                config_sha256=hashlib.sha256(config_path.read_bytes()).hexdigest()),
                conclusion='Formal steady thermal roots exist; no case passes all implemented checks; no credible minimum radius established.',
                counts=dict(cases=len(rows),formal_matches=len(matches),passes_implemented_checks=sum(row['passes_implemented_checks'] for row in rows)),
                formal_ranges=ranges,
                branch_transition_2keV=dict(nonmatching_n_c_m3=low,matching_n_c_m3=high,
                                           trace=trace,matching_result=transition),
                sweep=rows,selected=selected)
    # Never silently retain a stale blanket conclusion if future inputs improve.
    if result['counts']['passes_implemented_checks']:
        result['conclusion']='Some cases pass implemented screens; unmodeled boundary, kinetic and stability physics still preclude a credible minimum.'
    (output/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    (output/'profiles.json').write_text(json.dumps(profiles,separators=(',',':'),allow_nan=False)+'\n')
    print(json.dumps(result['counts']),flush=True)
    print(json.dumps(ranges),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--config',type=Path,default=HERE/'screen.json')
    parser.add_argument('--output',type=Path,default=HERE/'results')
    args=parser.parse_args()
    run(args.config,args.output)
