"""Original field-line, orbit and loss-scaling SVG/PNG publication assets."""
from pathlib import Path
import hashlib
import json
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.constants import k,e,m_p,m_e,mu_0
from model import field,orbit

HERE=Path(__file__).resolve().parent
OUT=HERE.parents[1]/'publication/figures'
INK='#18324b';TEAL='#087e8b';GOLD='#d17a22';RED='#ba3c45';BG='#fbfaf6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,
 'axes.labelcolor':INK,'axes.edgecolor':'#aab5bc','axes.spines.top':False,'axes.spines.right':False,
 'figure.facecolor':BG,'axes.facecolor':BG,'svg.fonttype':'none','svg.hashsalt':'picket-fence-v1'})


def save(fig,name):
    OUT.mkdir(exist_ok=True,parents=True)
    fig.savefig(OUT/(name+'.svg'),bbox_inches='tight',metadata={'Date':None})
    fig.savefig(OUT/(name+'.png'),bbox_inches='tight',dpi=180)
    plt.close(fig)


def draw_field(ax,xlim=(-1.5,2.5),ylim=(-1.25,.65)):
    x=np.linspace(*xlim,420);y=np.linspace(*ylim,250)
    xx,yy=np.meshgrid(x,y);b=field(np.stack([xx,yy,np.zeros_like(xx)],axis=-1))
    mask=np.hypot(xx-np.round(xx),yy)<.065
    bx=np.ma.array(b[:,:,0],mask=mask);by=np.ma.array(b[:,:,1],mask=mask)
    ax.axhspan(ylim[0],0,color=TEAL,alpha=.055)
    ax.streamplot(x,y,bx,by,color='#899ca8',density=1.25,linewidth=.65,arrowsize=.7)
    for i in range(math.ceil(xlim[0]),math.floor(xlim[1])+1):
        ax.add_patch(Circle((i,0),.055,color=RED if i%2==0 else TEAL,zorder=6))
        ax.text(i,0,'⊙' if i%2==0 else '⊗',ha='center',va='center',fontsize=12,color='white',zorder=7)
    ax.axhline(0,color=INK,lw=.7,alpha=.4)
    ax.set(xlim=xlim,ylim=ylim,aspect='equal',xlabel='Along fence: x / a',ylabel='Normal to fence: y / a')


def main():
    cases=[('Turned back',.12,.05,(0.,1.,0.),TEAL),
           ('Through an open channel',.5,.05,(0.,1.,0.),RED),
           ('20× weaker field',.12,1.,(0.,1.,0.),GOLD)]
    runs=[(label,orbit(x,rho,velocity=v),col) for label,x,rho,v,col in cases]
    fig,axs=plt.subplots(1,2,figsize=(13,5.7),gridspec_kw={'width_ratios':[1.45,1]})
    fig.subplots_adjust(top=.79,bottom=.23,wspace=.28)
    draw_field(axs[0]);axs[0].text(-1.4,-1.12,'Weak-field interior',weight='bold',color=TEAL)
    axs[0].text(-1.4,.49,'Outside / collectors',color=INK)
    axs[0].annotate('Open line-cusp channel\n(extends along the wires)',xy=(.5,.05),xytext=(.9,-.65),
                    arrowprops={'arrowstyle':'->','color':INK},fontsize=9)
    d=np.linspace(.08,2,250)
    exact=np.linalg.norm(field(np.c_[np.full_like(d,.5),-d,np.zeros_like(d)]),axis=1)
    axs[1].semilogy(d,exact,color=TEAL,lw=2.5,label='Exact field midway between wires')
    axs[1].semilogy(d,2*np.exp(-np.pi*d),'--',color=GOLD,lw=2,label='Far from fence: 2 exp(−πd/a)')
    axs[1].axvline(1/np.pi,color=INK,ls=':',alpha=.6)
    axs[1].set(xlabel='Distance into plasma: d / a',ylabel='Field magnitude / B₀',ylim=(.002,2))
    axs[1].grid(alpha=.2);axs[1].legend(fontsize=8,frameon=False,loc='lower left')
    fig.suptitle('A thin magnetic fence still has open channels',fontsize=23,weight='bold')
    fig.text(.5,.86,'Calculated vacuum field of alternating straight currents  |  adjacent-wire pitch a; full period 2a',ha='center')
    fig.text(.5,.055,'⊙ current toward you; ⊗ current away. B₀ = μ₀I/(2a); penetration length ≈ a/π.\nThis local line-cusp geometry does not include plasma diamagnetism or specify a spherical coil network.',ha='center',fontsize=10)
    save(fig,'09-picket-fence-field')

    fig,axs=plt.subplots(1,2,figsize=(13,6),subplot_kw={},gridspec_kw={'width_ratios':[1.35,1]})
    fig.subplots_adjust(top=.79,bottom=.29,wspace=.3)
    draw_field(axs[0],(-.4,1.4),(-1.,.4))
    for label,result,col in runs:
        p=result['position']
        axs[0].plot(p[:,0],p[:,1],color=col,lw=2.5,label=f'{label}: ρ₀/a={result["rho_over_pitch"]:g}')
        axs[0].scatter(p[0,0],p[0,1],color=col,s=25,zorder=8)
        axs[0].scatter(p[-1,0],p[-1,1],color=col,s=45,marker='x',zorder=8)
        axs[1].plot(np.linspace(0,result['duration'],len(p)),p[:,2],color=col,lw=2.5)
    axs[0].legend(loc='lower left',bbox_to_anchor=(-.1,-.39),frameon=False,fontsize=9)
    axs[1].set(xlabel='Time / (a/v₀)',ylabel='Motion along the wires: z / a')
    axs[1].grid(alpha=.2)
    fig.suptitle('Particles do not simply trace magnetic field lines',fontsize=23,weight='bold')
    fig.text(.5,.86,'Integrated 3D Lorentz trajectories; same normalized speed; varied field strength; E = 0',ha='center')
    fig.text(.5,.035,'A magnetic field turns velocity without removing kinetic energy. One exact channel orbit escapes along B.\nThese selected collisionless trajectories are illustrations, not a thermal loss rate or a proof of long-term confinement.',ha='center',fontsize=10)
    save(fig,'10-picket-fence-orbits')

    fig,axs=plt.subplots(1,2,figsize=(12,5.8));fig.subplots_adjust(top=.78,bottom=.23,wspace=.32)
    ratio=np.geomspace(1e-6,.5,200)
    axs[0].loglog(ratio,np.minimum(1,ratio),color=RED,lw=2.5,label='One line opening per a: f ≈ w/a')
    axs[0].loglog(ratio,np.minimum(1,np.pi*ratio**2/4),color=TEAL,lw=2.5,label='One round opening per a²: f ≈ πw²/(4a²)')
    axs[0].set(xlabel='Assumed opening width / pitch: w/a',ylabel='Geometric open-area fraction f');axs[0].legend(frameon=False,fontsize=8)
    radii=np.geomspace(1e3,1e9,180);pitch=1.
    axs[1].loglog(radii/1000,4*np.pi*(radii/pitch)**2,color=GOLD,lw=2.5)
    axs[1].set(xlabel='Sphere radius (km)',ylabel='Illustrative cells: 4πR²/a², with a = 1 m')
    for ax in axs:ax.grid(alpha=.2,which='both')
    fig.suptitle('More surface means more openings to control',fontsize=23,weight='bold')
    fig.text(.5,.86,'Fixed pitch makes the total number of cells grow with area; it does not make their open fraction shrink',ha='center',fontsize=10)
    fig.text(.5,.045,'Point- and line-opening curves are geometric bookkeeping, not interchangeable cusp-loss theories.\nThe actual loss width, ambipolar potential, collisions and plasma-modified field must be solved together.',ha='center',fontsize=10)
    save(fig,'11-picket-fence-loss-geometry')
    summary={'geometry':'alternating infinite wires, pitch a, vacuum field; E=0',
             'model_sha256':hashlib.sha256((HERE/'model.py').read_bytes()).hexdigest(),
             'orbits':[{k:v for k,v in result.items() if k not in ('position','velocity')} for _,result,_ in runs],
             'reference':{'B0_T':30,'pitch_m':1,'wire_current_A':2*30/mu_0,
                          'magnetic_pressure_Pa':30**2/(2*mu_0),
                          'proton_rho_at_1keV_m':math.sqrt(2*m_p*1000*e)/(e*30),
                          'electron_rho_at_1keV_m':math.sqrt(2*m_e*1000*e)/(e*30)}}
    (HERE/'results/summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
