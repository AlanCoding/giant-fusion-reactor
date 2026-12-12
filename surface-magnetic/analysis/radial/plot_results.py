"""Render bounded radial-model results as publication SVG/PNG figures."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.constants import h,k,m_e,e

HERE=Path(__file__).resolve().parent
STUDY=HERE.parents[1]
OUT=STUDY/'publication/figures'
INK='#18324b';TEAL='#087e8b';GOLD='#d17a22';RED='#ba3c45';BG='#fbfaf6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,
 'axes.labelcolor':INK,'axes.edgecolor':'#aab5bc','axes.spines.top':False,'axes.spines.right':False,
 'figure.facecolor':BG,'axes.facecolor':BG,'svg.fonttype':'none','svg.hashsalt':'radial-gray-v1'})

def save(fig,name):
    OUT.mkdir(parents=True,exist_ok=True)
    fig.savefig(OUT/f'{name}.svg',bbox_inches='tight',metadata={'Date':None})
    fig.savefig(OUT/f'{name}.png',bbox_inches='tight',dpi=180)
    plt.close(fig)


def main():
    data=json.loads((HERE/'results/summary.json').read_text())
    profiles=json.loads((HERE/'results/profiles.json').read_text())
    fig,ax=plt.subplots(figsize=(11,6.5));fig.subplots_adjust(top=.79,bottom=.22)
    for temp,col in [(1.,TEAL),(2.,GOLD)]:
        for mode,style,marker in [('radiative','--','o'),('efficient','-','s')]:
            rows=[r for r in data['sweep'] if r['status']=='photosphere_match' and r['kT_c_keV']==temp and r['convection']==mode]
            ax.loglog([r['n_c_m3'] for r in rows],[r['radius_m']/1000 for r in rows],style,
                      marker=marker,mfc=BG,lw=2.2,color=col,label=f'{temp:g} keV · '+('radiation + conduction' if mode=='radiative' else 'efficient convection'))
    transition=data['branch_transition_2keV']['matching_result']
    ax.scatter([transition['parameters']['central_n_m3']],[transition['radius_m']/1000],s=100,marker='*',color=INK,zorder=5,label='Refined 2 keV branch transition')
    t=2000*e/k
    ndeg=.1*2/(h/np.sqrt(2*np.pi*m_e*k*t))**3
    ax.axvspan(ndeg,1.3e34,color=INK,alpha=.055)
    ax.text(2e32,8e5,'Central degeneracy parameter > 0.1\nat 2 keV (and at lower temperatures)',fontsize=9,color=INK)
    ax.set(xlabel='Central proton density (m⁻³)',ylabel='Formal equilibrium radius (km)',xlim=(2.5e31,1.3e34),ylim=(5,2e6))
    ax.grid(alpha=.2);ax.legend(loc='lower left',frameon=False,fontsize=9)
    fig.suptitle('Formal thermal equilibria span very different sizes',fontsize=21,weight='bold')
    fig.text(.5,.87,'Perfect particle confinement · conditional equilibrium pp-I heating · ideal gas + LTE radiation',ha='center',fontsize=11)
    fig.text(.5,.055,'All matched cases have flagged physics. The smallest radii occur at the chosen high-density edge.\nThese curves do not establish a viable minimum; changing transport changes the branch.',ha='center',fontsize=10)
    save(fig,'05-radial-equilibrium-sizes')

    fig,axs=plt.subplots(2,2,figsize=(12,8));fig.subplots_adjust(top=.8,bottom=.14,hspace=.35,wspace=.32)
    for name,col,label in [('hot_convective',TEAL,'Efficient convection'),('hot_radiative',RED,'Radiation + conduction')]:
        z={key:np.array(value) for key,value in profiles[name].items()}
        x=z['radius']/z['radius'][-1]
        axs[0,0].semilogy(x,z['t']*k/(1000*e),color=col,lw=2.5,label=label)
        axs[0,1].semilogy(x,z['n']/z['n'][0],color=col,lw=2.5)
        axs[1,0].plot(x,z['luminosity']/z['luminosity'][-1],color=col,lw=2.5)
        axs[1,1].plot(x,z['frad']/z['flux'],color=col,lw=2.2,ls='--',label=label+' · radiation')
        axs[1,1].plot(x,z['fconv']/z['flux'],color=col,lw=2.2,label=label+' · convection')
    axs[0,0].set(ylabel='Temperature kT (keV)',ylim=(.001,3));axs[0,0].legend(frameon=False,fontsize=9)
    axs[0,1].set(ylabel='Density / central density')
    axs[1,0].set(ylabel='Enclosed nuclear luminosity / total',ylim=(-.02,1.04))
    axs[1,1].set(ylabel='Fraction of outward heat flux',ylim=(-.02,1.04));axs[1,1].legend(frameon=False,fontsize=7.5,loc='center left',title='Conduction is the remaining fraction',title_fontsize=8)
    for ax in axs.flat:
        ax.set(xlabel='Fraction of each solution’s radius',xlim=(0,1));ax.grid(alpha=.2)
    fig.suptitle('Transport changes the whole equilibrium',fontsize=23,weight='bold')
    a=data['selected']['hot_convective']['radius_m']/1000;b=data['selected']['hot_radiative']['radius_m']/1000
    fig.text(.5,.865,f'Same center: 2 keV and 4.5 × 10³¹ m⁻³  |  R = {a:,.0f} km with convection; {b:,.0f} km without it',ha='center',fontsize=11)
    fig.text(.5,.035,'Formal profiles only. Convection carries heat to an unresolved radiating transition layer.\nThe radiative/conductive solution is convectively unstable and develops a dense, nonclassical edge.',ha='center',fontsize=10)
    save(fig,'06-radial-equilibrium-profiles')
    print('Wrote two SVG/PNG pairs to',OUT)

if __name__=='__main__':main()
