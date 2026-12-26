"""Chronological paths and the two-collision mass family."""
import numpy as np
import matplotlib.pyplot as plt
from direct import simulate
from pathlib import Path
import json
rows=json.loads(Path('examples.json').read_text())
t,z,v,w=simulate(rows[2],True)
t=np.array(t,float);z=np.array(z,float)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
   'axes.spines.right':False,'axes.edgecolor':'#b2bec7','text.color':'#16304A',
   'axes.labelcolor':'#16304A','xtick.color':'#365064','ytick.color':'#365064'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.6,3.6),width_ratios=[1.45,1.0],layout='constrained')
last=z[-1]+np.asarray(v[-1],float)*1.2
for i,r in enumerate(w):
    ax.plot(np.r_[t,t[-1]+1.2],np.r_[z[:,i],last[i]],color=('#00685E' if i%2 else '#16304A'),
            linewidth=.9+1.2*float(r))
for j,k in enumerate(rows[2]['word'],1):
    ax.plot(t[j],z[j,k],'o',ms=4.2,color='#C35625',markeredgewidth=0)
ax.set(xlabel='Time',ylabel='Position')
ax.set_title('A    Seven particles, twelve contacts',loc='left',fontweight='bold',fontsize=11)
for n,marker,c in [(6,'o','#00685E'),(24,'s','#16304A')]:
    t=np.pi/(n+3)
    a=np.arange(n+2)
    x=np.tan(t)*np.tan(a*np.pi/2-(a+1)*t/2)
    masses=1/(1+1/np.cos(t)+x[:-1]-x[1:])
    bx.plot(a[:-1]/n,masses,marker+'-',ms=4.5 if n<10 else 3.6,lw=1 if n<10 else .8,c=c,label=str(n+1)+' particles')
bx.axhline(1/3,color='#C35625',linestyle='--',lw=1)
bx.set(xlabel='Particle index / number of gaps',ylabel='Mass',ylim=(.23,1.04),yticks=[1/3,.5,.75,1],yticklabels=['1/3','0.50','0.75','1'])
bx.set_title('B    Mass profiles',loc='left',fontweight='bold',fontsize=11)
bx.legend(frameon=True,edgecolor='white',fontsize=9,loc='upper center')
for p in (ax,bx):p.set_axisbelow(True);p.grid(color='#dce5ed',lw=.5)
fig.savefig('paths.png',dpi=220)
