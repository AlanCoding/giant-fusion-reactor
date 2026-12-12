"""Publication figures for the nonideal EOS and explicit atmosphere screen."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent;OUT=HERE.parents[1]/'publication/figures'
INK='#18324b';TEAL='#087e8b';GOLD='#d17a22';RED='#ba3c45';BG='#fbfaf6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,
 'axes.labelcolor':INK,'axes.edgecolor':'#aab5bc','axes.spines.top':False,'axes.spines.right':False,
 'figure.facecolor':BG,'axes.facecolor':BG,'svg.fonttype':'none','svg.hashsalt':'nonideal-gray-v1'})


def save(fig,name):
    fig.savefig(OUT/(name+'.svg'),bbox_inches='tight',metadata={'Date':None})
    fig.savefig(OUT/(name+'.png'),bbox_inches='tight',dpi=180);plt.close(fig)


def main():
    data=json.loads((HERE/'results/summary.json').read_text())
    profiles=json.loads((HERE/'results/profiles.json').read_text())
    fig,axs=plt.subplots(1,2,figsize=(12.5,6),gridspec_kw={'width_ratios':[1.25,1]})
    fig.subplots_adjust(top=.79,bottom=.23,wspace=.34)
    for temp,col in [(1.,TEAL),(2.,GOLD)]:
        for mode,style,marker in [('radiative','--','o'),('efficient','-','s')]:
            rows=[r for r in data['sweep'] if r['matched'] and r['parameters']['central_kT_keV']==temp and r['parameters']['convection']==mode]
            axs[0].loglog([r['parameters']['central_n_m3'] for r in rows],[r['radius_m']/1000 for r in rows],
                          style,marker=marker,mfc=BG,color=col,lw=2,label=f'{temp:g} keV · '+('radiation' if mode=='radiative' else 'efficient convection'))
    axs[0].set(xlabel='Central hydrogen-nucleus density (m⁻³)',ylabel='Formal matched radius (km)',ylim=(.7,1e6))
    axs[0].legend(frameon=False,fontsize=8,loc='lower left');axs[0].grid(alpha=.2)
    for j,(mode,label) in enumerate([('radiative','Radiative'),('efficient','Convective')]):
        old=next(r for r in data['ideal_no_conduction_controls'] if r['parameters']['central_n_m3']==1e32 and r['parameters']['central_kT_keV']==1 and r['parameters']['convection']==mode)
        new=data['selected']['1keV_1e+32_'+mode]
        for x,r,col in [(j-.17,old,INK),(j+.17,new,TEAL)]:
            value=r['radius_m']/1000
            axs[1].bar(x,value,width=.3,color=col,alpha=.85)
            axs[1].text(x,value*1.08,f'{value:,.0f}',ha='center',fontsize=9)
    axs[1].set(yscale='log',ylim=(8000,4e5),xticks=[0,1],xticklabels=['Radiative','Convective'],ylabel='Radius (km) at 1 keV, 10³² m⁻³')
    from matplotlib.patches import Patch
    axs[1].legend(handles=[Patch(color=INK,label='Ideal EOS, old boundary'),Patch(color=TEAL,label='Nonideal EOS + gray layer')],frameon=False,fontsize=8,loc='upper left')
    axs[1].grid(axis='y',alpha=.2)
    fig.suptitle('A better equation of state does not certify the small roots',fontsize=21,weight='bold')
    fig.text(.5,.86,'Published pure-hydrogen EOS; OPAL opacity where covered; electron conduction omitted in both comparison runs',ha='center',fontsize=10)
    fig.text(.5,.045,'Every matched case has failed physics checks. Dashed branches are convectively unstable;\nsolid branches retain nonradiative heat at the surface. Unsupported opacity is flagged, not accepted as data.',ha='center',fontsize=10)
    save(fig,'07-nonideal-equilibrium-sizes')

    fig,axs=plt.subplots(1,2,figsize=(12,5.7));fig.subplots_adjust(top=.79,bottom=.23,wspace=.3)
    for mode,col,label in [('radiative',RED,'Radiative continuation'),('efficient',TEAL,'Efficient-convection continuation')]:
        a=profiles['1keV_1e+32_'+mode]['atmosphere'];tau=np.array(a['tau'])
        axs[0].plot(tau,a['temperature_K'],color=col,lw=2.5,label=label)
        axs[1].semilogy(tau,np.maximum(a['radiation_fraction'],1e-14),color=col,lw=2.5)
    axs[0].set(ylabel='Matter temperature (K)');axs[0].legend(frameon=False,fontsize=8)
    axs[1].set(ylabel='Radiation flux / required total flux',ylim=(1e-10,3))
    axs[1].axhline(1,color=INK,ls=':',lw=1)
    axs[1].text(70,.04,'A temperature match alone\nis not an emitting surface.',fontsize=11)
    for ax in axs:
        ax.set(xlabel='Inward Rosseland optical depth τ',xlim=(100,0));ax.grid(alpha=.2)
    fig.suptitle('The surface must carry the heat, not merely match a temperature',fontsize=20,weight='bold')
    fig.text(.5,.86,'Resolved gray-layer calculation for central 1 keV and 10³² m⁻³; the exposed boundary is at τ = 0',ha='center',fontsize=10)
    fig.text(.5,.045,'The convective continuation delivers >99.999999% nonradiative flux to its top and fails the surface condition.\nThe radiative continuation carries the flux but is unstable and outside the supported envelope physics.',ha='center',fontsize=10)
    save(fig,'08-radiating-surface-test')
    print('Wrote two nonideal SVG/PNG pairs')


if __name__=='__main__':main()
