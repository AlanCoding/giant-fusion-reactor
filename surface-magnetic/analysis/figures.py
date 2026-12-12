"""Rebuild original publication artwork as SVG and PNG (no external images)."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, FancyArrowPatch
from feasibility import state, KEV

OUT=Path(__file__).resolve().parents[1]/'publication/figures'
OUT.mkdir(parents=True,exist_ok=True)
INK='#18324b'; TEAL='#087e8b'; GOLD='#d17a22'; RED='#ba3c45'; BG='#fbfaf6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,
                     'axes.labelcolor':INK,'axes.edgecolor':'#aab5bc','axes.spines.top':False,
                     'axes.spines.right':False,'figure.facecolor':BG,'axes.facecolor':BG,
                     'svg.fonttype':'none','svg.hashsalt':'surface-magnetic-v1'})
def save(fig,name):
    fig.savefig(OUT/f'{name}.svg',bbox_inches='tight',metadata={'Date':None})
    fig.savefig(OUT/f'{name}.png',dpi=180,bbox_inches='tight')
    plt.close(fig)

# Schematic, deliberately not a solved coil topology or radial temperature solution.
fig,ax=plt.subplots(figsize=(12,7));ax.set_aspect('equal');ax.set_xlim(-3.4,5.4);ax.set_ylim(-2.8,2.8);ax.axis('off')
ax.add_patch(Circle((-.7,0),2.08,fill=False,lw=9,ec='#badbd9'))
ax.add_patch(Circle((-.7,0),1.99,fc='#ffe1ad',ec='none'))
ax.add_patch(Circle((-.7,0),1.2,fc='#efad69',alpha=.6,ec='none'))
for i,t in enumerate(np.linspace(0,2*np.pi,36,endpoint=False)):
    x,y=-.7+2.16*np.cos(t),2.16*np.sin(t)
    ax.add_patch(Circle((x,y),.085,fc=TEAL if i%2 else INK,ec='white',lw=.7))
ax.text(-.7,.45,'Hydrogen plasma',ha='center',fontsize=19,weight='bold')
ax.text(-.7,-.02,'Nearly field-free interior',ha='center',fontsize=12)
ax.text(-.7,-.45,'Hot core / cooler edge\nis a hypothesis to test',ha='center',fontsize=11)
ax.annotate('Distributed magnetic cells\nStrong field near the boundary',xy=(.68,1.65),xytext=(2.25,1.8),arrowprops={'arrowstyle':'-','color':TEAL},fontsize=12)
ax.annotate('Cusp leakage\nCharged-particle escape remains open',xy=(1.35,.4),xytext=(2.25,.5),arrowprops={'arrowstyle':'->','color':RED},fontsize=12)
ax.annotate('Photons cross magnetic fields\nOpacity must come from matter',xy=(.7,-.8),xytext=(2.25,-.8),arrowprops={'arrowstyle':'->','color':GOLD},fontsize=12)
ax.annotate('External support and cooling\nMust carry pressure and remove heat',xy=(.5,-1.8),xytext=(2.25,-2),arrowprops={'arrowstyle':'-','color':INK},fontsize=12)
fig.suptitle('A magnetic boundary around a hydrogen sphere',fontsize=22,weight='bold',x=.51,y=.98)
fig.text(.5,.025,'Conceptual cross-section • skin thickness exaggerated • cells do not specify a realizable magnetic topology',ha='center',fontsize=10)
save(fig,'01-magnetic-boundary')

fig,(a,b)=plt.subplots(1,2,figsize=(12,5.7));fig.subplots_adjust(wspace=.35,bottom=.19,top=.77)
ts=np.geomspace(.5,2,100);ss=[state(1e20,float(t)*KEV) for t in ts]
a.semilogy(ts,[s['brem_to_heating'] for s in ss],color=RED,lw=3)
a.set(xlabel='Temperature kT (keV)',ylabel='Thin bremsstrahlung / pp-I heating',xlim=(.5,2));a.grid(alpha=.2)
a.set_title('Radiation dominates in this screened range',fontsize=12)
b.axis('off');b.text(0,.9,'At 1 keV and n = 10²⁰ m⁻³',fontsize=14,weight='bold')
b.text(0,.67,'Conditional pp-I heating\n4.93 × 10⁻²² W / m³',fontsize=17,color=TEAL)
b.text(0,.35,'Optically thin bremsstrahlung\n5.34 × 10³ W / m³',fontsize=17,color=RED)
b.text(0,.04,'Both scale as density squared.\nTheir ratio does not improve with radius.',fontsize=12)
fig.suptitle('The optically thin radiation barrier',fontsize=22,weight='bold')
fig.text(.5,.05,'Unscreened, thermal hydrogen • equal ion and electron temperatures • equilibrium pp-I credit is conditional\nLow-energy nuclear expansion only; this plot makes no claim about higher temperatures.',ha='center',fontsize=10)
save(fig,'02-radiation-gate')

fig,ax=plt.subplots(figsize=(11,6));fig.subplots_adjust(bottom=.2,top=.81)
ns=np.geomspace(1e20,1e26,100);ss=[state(float(n),KEV) for n in ns]
for key,label,color,style in [('scattering_depth_one_R_m','Scattering depth = 1',TEAL,'-'),('effective_depth_one_R_m','Effective depth = 1 at photon energy kT',GOLD,'-'),('gravity_pressure_R_m','Uniform-sphere gravity equals gas pressure',INK,'--')]:
    ax.loglog(ns,[s[key]/1000 for s in ss],label=label,color=color,lw=2.6,ls=style)
ax.set(xlabel='Proton number density (m⁻³)',ylabel='Diagnostic radius (km)');ax.legend(frameon=False,fontsize=10);ax.grid(alpha=.2)
fig.suptitle('Opacity and gravity set different length scales',fontsize=21,weight='bold')
fig.text(.5,.88,'Hydrogen at 1 keV • separate diagnostic scales, not a solved equilibrium',ha='center',fontsize=12)
fig.text(.5,.045,'Effective depth uses free-free absorption + Thomson scattering at hν = kT, with Gaunt factor 1.\nCompton transport, profiles, radiation support, and an energy balance are still required.',ha='center',fontsize=10)
save(fig,'03-opacity-and-gravity')

fig,ax=plt.subplots(figsize=(11,6));fig.subplots_adjust(bottom=.2,top=.8)
f=np.geomspace(1,100,80)
for power,label,col in [(-.5,'Boundary field  ∝  f⁻½',TEAL),(1,'Radius and gross fusion power  ∝  f',GOLD),(2,'Plasma mass and thermal energy  ∝  f²',INK)]:
    ax.loglog(f,f**power,lw=3,label=label,color=col)
ax.set(xlabel='Dilution factor f  (density becomes n / f)',ylabel='Factor relative to the starting case');ax.grid(alpha=.2);ax.legend(frameon=False,fontsize=11)
fig.suptitle('Weaker magnets trade against a larger inventory',fontsize=22,weight='bold')
fig.text(.5,.865,'Conditional similarity: fixed temperature, R → fR, fusion ∝ n²R³, surface loss ∝ nR²',ha='center',fontsize=11)
fig.text(.5,.045,'Scalings only • opacity, gravity, support structure, and cell-size changes can break this family.\nA reduction in magnetic field does not establish a reduction in total plant mass.',ha='center',fontsize=10)
save(fig,'04-density-trade')
print('Wrote four SVG/PNG figure pairs to',OUT)
