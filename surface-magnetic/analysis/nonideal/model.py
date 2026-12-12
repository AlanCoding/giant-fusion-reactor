"""Nonideal interior and explicit thin gray radiative/convective atmosphere.

The atmosphere is integrated in optical depth. A root must also have radiative
surface flux, small geometric thickness, and supported opacity to qualify.
"""
from pathlib import Path
import sys
import math
import numpy as np
from scipy.constants import k,e,m_p,mu_0,G,sigma,c
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from radial.model import Equilibrium as IdealEquilibrium, Parameters, Microphysics, A_RAD, KEV, Q_PP_EQ, Q_PP_PROMPT
try:
    from .microphysics import HydrogenEOS, Opacity, classical_degeneracy
except ImportError:
    from microphysics import HydrogenEOS, Opacity, classical_degeneracy


class NonidealEquilibrium(IdealEquilibrium):
    def __init__(self,p,eos=None,opacity=None):
        if p.conduction:
            raise ValueError('Nonideal runs require conduction=False until dense electron transport is implemented')
        self.p=p; self.eos=eos or HydrogenEOS(); self.opacity=opacity or Opacity()
        self.micro=Microphysics(p.opacity_factor)
        self.tc=p.central_kT_keV*KEV/k; self.rhoc=p.central_n_m3*m_p
        self.pgc=self.eos.pressure(self.rhoc,self.tc)
        self.pc=self.pgc+A_RAD*self.tc**4/3
        self.credit=Q_PP_EQ if p.heating=='equilibrium_ppI' else Q_PP_PROMPT
        self.qc=.5*p.central_n_m3**2*math.exp(float(self.micro.log_rate(self.tc)))*self.credit
        kr,kc,_,_=self.micro.transport(p.central_n_m3,self.tc)
        self.scale=min(math.sqrt((kr+(kc if p.conduction else 0))*self.tc/self.qc),
                       math.sqrt(self.pc/(4*math.pi*G*self.rhoc**2)))
        self.solution=None; self.outer_solution=None; self.status='not_run'

    def transport(self,rho,t):
        n=rho/m_p
        kr,kc,ext,lnl=self.micro.transport(n,t)
        kap=self.opacity.lookup(rho,t)
        supported=kap is not None
        if supported:
            ext=self.p.opacity_factor*kap*rho; kr=16*sigma*t**3/(3*ext)
        # Classical fallback is a tagged continuation, not a dense opacity law.
        return kr,kc,ext,lnl,supported

    def local(self,x,y):
        t=self.tc*math.exp(float(np.clip(y[0],-40,30)))
        pm=self.pgc*math.exp(float(np.clip(y[1],-100,100)))
        st=self.eos.state(t,pm);rho=st['rho'];n=rho/m_p
        radius=self.scale*math.exp(x);pressure=st['pressure']
        q=.5*n*n*math.exp(float(self.micro.log_rate(t)))*self.credit
        flux=self.qc*radius*max(y[3],0.)
        kr,kc,ext,lnl,opok=self.transport(rho,t)
        if not self.p.conduction:kc=0.
        fsat=.3*n*k*t*math.sqrt(2*k*t/9.1093837139e-31)
        grad=flux/(kr+kc)
        if kc*grad>fsat:grad=(flux-fsat)/kr
        dp=-4*math.pi*G*rho*self.rhoc*radius**2*y[2] if self.p.gravity else 0.
        nad=st['nad'] if np.isfinite(st['nad']) and 0<st['nad']<1 else .4
        ad=-nad*t/pressure*dp/radius
        unstable=bool(self.p.gravity and grad>ad*(1+1e-6))
        if self.p.convection=='efficient':grad=min(grad,ad)
        fc=min(kc*grad,fsat);fr=kr*grad
        fv=max(flux-fr-fc,0.) if self.p.convection=='efficient' else 0.
        gamma=st['gamma1'] if np.isfinite(st['gamma1']) and st['gamma1']>0 else 5/3
        return dict(t=t,pg=pm,n=n,rho=rho,radius=radius,pressure=pressure,q=q,flux=flux,
                    gradient=grad,dp=dp,frad=fr,fcond=fc,fconv=fv,extinction=ext,
                    coulomb_log=lnl,unstable=unstable,saturated=kc*grad>fsat,
                    sound_speed=math.sqrt(gamma*pressure/rho),eos_valid=st['eos_valid'],
                    opacity_supported=opok,nad=nad)

    def solve(self):
        def photosphere(x, y):
            f = max(self.qc*self.scale*math.exp(x)*y[3], 1e-300)
            return math.log(f/(sigma*self.tc**4))-4*y[0]-math.log(2.)
        def cold(x, y):
            return y[0]-math.log(self.p.minimum_temperature_K/self.tc)
        def dilute(x, y):
            return y[1]+40
        def steep(x, y):
            return -self.rhs(x, y)[0]-100.
        for ev in (photosphere, cold, dilute, steep):
            ev.terminal = True
        photosphere.direction, cold.direction, dilute.direction, steep.direction = 1, -1, -1, 1
        end = math.log(self.p.max_radius_m/self.scale)
        if end <= self.p.start_log_radius:
            raise ValueError('Maximum radius is below the central start radius')
        self.solution = solve_ivp(self.rhs, (self.p.start_log_radius, end),
                                  [0., 0., 1/3, 1/3], events=[photosphere, cold, dilute, steep],
                                  rtol=self.p.rtol, atol=self.p.rtol*1e-3,
                                  max_step=self.p.max_log_step, dense_output=True)
        self.status = 'radius_cap' if self.solution.success else 'integration_failed'
        for label, events in zip(('photosphere_match', 'temperature_floor', 'gas_pressure_floor'),
                                 self.solution.t_events[:3]):
            if len(events):
                self.status = label
        if len(self.solution.t_events[3]):
            # A thin cold edge can be smaller than floating-point resolution in r.
            # Change independent coordinate to u = -ln(T/Tc); r is now a variable.
            # This resolves the thermal boundary residual without claiming to resolve
            # an absolute sub-ulp radial shell thickness.
            start = self.solution.y[:, -1]
            u0 = -start[0]
            def outer_rhs(u, v):
                f = self.rhs(v[0], np.r_[-u, v[1:]])
                dxdu = -1/f[0]
                return [dxdu, f[1]*dxdu, f[2]*dxdu, f[3]*dxdu]
            def outer_photo(u, v):
                return photosphere(v[0], np.r_[-u, v[1:]])
            def outer_dilute(u, v):
                return v[1]+40
            def outer_cap(u, v):
                return end-v[0]
            for ev in (outer_photo, outer_dilute, outer_cap):
                ev.terminal = True
            outer_photo.direction = 1
            outer_dilute.direction = outer_cap.direction = -1
            self.outer_solution = solve_ivp(
                outer_rhs, (u0, math.log(self.tc/self.p.minimum_temperature_K)),
                np.r_[self.solution.t[-1], start[1:]],
                events=[outer_photo, outer_dilute, outer_cap],
                rtol=self.p.rtol, atol=self.p.rtol*1e-3,
                max_step=self.p.max_log_step, dense_output=True)
            self.status = 'temperature_floor' if self.outer_solution.success else 'integration_failed'
            for label, events in zip(('photosphere_match', 'gas_pressure_floor', 'radius_cap'),
                                     self.outer_solution.t_events):
                if len(events): self.status = label
        return self


    def state_at_ratio(self,ratio):
        """Find a base point F/(sigma T^4)=ratio along the computed interior."""
        def residual(x,y):return math.log(max(self.qc*self.scale*math.exp(x)*y[3],1e-300)/(sigma*self.tc**4))-4*y[0]-math.log(ratio)
        if residual(self.solution.t[-1],self.solution.y[:,-1])>=0:
            x=brentq(lambda x:residual(x,self.solution.sol(x)),self.solution.t[0],self.solution.t[-1],xtol=1e-13)
            y=self.solution.sol(x)
        elif self.outer_solution is not None:
            def res(u):
                v=self.outer_solution.sol(u);return residual(v[0],np.r_[-u,v[1:]])
            u=brentq(res,self.outer_solution.t[0],self.outer_solution.t[-1],xtol=1e-13)
            v=self.outer_solution.sol(u);x=v[0];y=np.r_[-u,v[1:]]
        else:raise ValueError('Requested ratio not reached')
        z=self.local(x,y)
        z['mass']=4*math.pi*self.rhoc*z['radius']**3*y[2]
        z['luminosity']=4*math.pi*self.qc*z['radius']**3*y[3]
        return z


def atmosphere(eq,base,tau_base=100.,points=151,rtol=2e-6):
    """Outward plane-parallel gray layer, with no nuclear or external heating.

    tau is measured inward. Radiation force is subtracted from the material
    pressure gradient through dPr/dtau. The efficient-convection cap follows
    the same total-entropy derivative as the interior. No material flux is
    silently converted at the top: a nonradiative top is a failed surface.
    """
    flux=base['luminosity']/(4*math.pi*base['radius']**2)
    g=G*base['mass']/base['radius']**2 if eq.p.gravity else 0.
    tbase=base['t'];pbase=base['pg']
    def local(tau,y):
        t=tbase*math.exp(float(np.clip(y[0],-20,20)))
        pm=pbase*math.exp(float(np.clip(y[1],-80,80)))
        st=eq.eos.state(t,pm)
        kr,kc,ext,lnl,opok=eq.transport(st['rho'],t)
        kap=ext/st['rho'];dp=g/kap
        # Kc is deliberately zero for the primary nonideal run. Optional
        # classical conduction comparisons must vanish at the emitting top.
        if not eq.p.conduction:kc=0.
        dtdtau=flux/((kr+kc)*ext)
        ad=max(st['nad'],0)*t/st['pressure']*dp if np.isfinite(st['nad']) else 0.
        unstable=dtdtau>ad*(1+1e-6)
        if eq.p.convection=='efficient':dtdtau=min(dtdtau,ad)
        fr=kr*ext*dtdtau;fc=kc*ext*dtdtau
        conv=max(flux-fr-fc,0.) if eq.p.convection=='efficient' else 0.
        return st,t,pm,ext,lnl,opok,dp,dtdtau,fr,fc,conv,unstable
    def rhs(tau,y):
        st,t,pm,ext,lnl,opok,dp,dt,*_=local(tau,y)
        return [dt/t,(dp-4*A_RAD*t**3/3*dt)/pm,-1/(ext*base['radius']),-1/ext*st['rho']]
    def floor(tau,y):return math.log(pbase)+y[1]-math.log(1.)
    def cold(tau,y):return math.log(tbase)+y[0]-math.log(3000.)
    floor.terminal=cold.terminal=True
    sol=solve_ivp(rhs,(tau_base,0.),[0.,0.,0.,0.],events=[floor,cold],
                  rtol=rtol,atol=[rtol*1e-3,rtol*1e-3,1e-14,1e-8],dense_output=True,max_step=tau_base/30)
    taus=np.unique(np.r_[np.linspace(tau_base,sol.t[-1],points),sol.t])[::-1]
    ys=sol.sol(taus);loc=[local(float(tau),y) for tau,y in zip(taus,ys.T)]
    t=np.array([z[1] for z in loc]);pm=np.array([z[2] for z in loc])
    fr=np.array([z[8] for z in loc]);fc=np.array([z[9] for z in loc]);fv=np.array([z[10] for z in loc])
    reached=bool(sol.success and sol.t[-1]==0.)
    return dict(reached_surface=reached,solver_message=sol.message,
                residual=math.log(2*sigma*t[-1]**4/flux),
                tau=taus.tolist(),temperature_K=t.tolist(),material_pressure_Pa=pm.tolist(),
                radius_offset_m=(ys[2]*base['radius']).tolist(),rho_kg_m3=[z[0]['rho'] for z in loc],
                radiation_fraction=(fr/flux).tolist(),conduction_fraction=(fc/flux).tolist(),
                convection_fraction=(fv/flux).tolist(),
                maximum_nonradiative_fraction=float(np.max((fc+fv)/flux)),
                surface_nonradiative_fraction=float((fc[-1]+fv[-1])/flux),
                thickness_over_radius=float(ys[2,-1]),
                mass_fraction=float(4*math.pi*base['radius']**2*ys[3,-1]/base['mass']),
                eos_supported=all(z[0]['eos_valid'] for z in loc),
                opacity_supported=all(z[5] for z in loc),
                any_convective_instability=any(z[-1] for z in loc),
                minimum_coulomb_log=min(z[4] for z in loc),
                flux_W_m2=flux,surface_pressure_Pa=float(pm[-1]),surface_temperature_K=float(t[-1]))


def match_surface(eq,tau_base=100.):
    if eq.status!='photosphere_match':return dict(status=eq.status,matched=False,flags=['interior_did_not_reach_surface_bracket'])
    cache={}
    def evaluate(logratio):
        if logratio not in cache:
            base=eq.state_at_ratio(math.exp(logratio))
            cache[logratio]=(base,atmosphere(eq,base,tau_base,points=81))
        return cache[logratio]
    brackets=[];trials=[]
    for ratio in np.geomspace(1e-5,1.999999999999,15):
        try:
            base,atm=evaluate(math.log(ratio))
            trials.append((math.log(ratio),atm['residual'],atm['reached_surface']))
        except (ValueError,OverflowError,ZeroDivisionError):continue
    for a,b in zip(trials[:-1],trials[1:]):
        if a[1]*b[1]<=0:brackets.append((a[0],b[0]))
    if not brackets:
        return dict(status='no_atmosphere_match',matched=False,flags=['no_surface_match_in_bracket'],trial_residuals=trials)
    lo,hi=brackets[-1]
    root=brentq(lambda x:evaluate(x)[1]['residual'],lo,hi,xtol=2e-7)
    base,atm=evaluate(root)
    flags=[]
    if not atm['reached_surface']:flags.append('atmosphere_did_not_reach_top')
    if abs(atm['residual'])>1e-4:flags.append('surface_energy_residual')
    if atm['surface_nonradiative_fraction']>.01:flags.append('nonradiative_flux_at_emitting_surface')
    if atm['thickness_over_radius']>.01:flags.append('thin_atmosphere_geometry_invalid')
    if atm['mass_fraction']>.01:flags.append('atmosphere_mass_not_negligible')
    if not atm['eos_supported']:flags.append('atmosphere_EOS_domain')
    if not atm['opacity_supported']:flags.append('atmosphere_opacity_outside_table')
    if eq.p.convection=='radiative' and atm['any_convective_instability']:flags.append('atmosphere_convectively_unstable')
    profile=eq.profile(points=601);inside=profile['t']>=base['t']*(1-1e-10)
    if not np.all(profile['eos_valid'][inside]):flags.append('interior_EOS_domain')
    if not np.all(profile['opacity_supported'][inside]):flags.append('interior_opacity_outside_table')
    if eq.p.convection=='radiative' and np.any(profile['unstable'][inside]):flags.append('interior_convectively_unstable')
    if eq.p.conduction and (atm['minimum_coulomb_log']<3 or classical_degeneracy(eq.rhoc,eq.tc)>.1):flags.append('classical_conduction_invalid')
    # Energy transport must match across the fit, not just temperature/pressure.
    jump=abs(base['frad']/base['flux']-atm['radiation_fraction'][0])
    if jump>.01:flags.append('transport_mismatch_at_fit')
    return dict(status='formal_atmosphere_match',matched=True,flags=flags,
                passes_implemented_checks=not flags,base_radius_m=base['radius'],
                radius_m=base['radius']*(1+atm['thickness_over_radius']),mass_kg=base['mass'],
                luminosity_W=base['luminosity'],boundary_field_T=math.sqrt(2*mu_0*atm['surface_pressure_Pa']),
                base_flux_ratio=math.exp(root),tau_base=tau_base,fit_radiation_fraction_jump=jump,
                atmosphere=atm)
