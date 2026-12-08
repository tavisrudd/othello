from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch

HERE = Path(__file__).parent
TEAL = '#156b70'
NAVY = '#193c52'
GOLD = '#ba7d36'
fig, axes = plt.subplots(1, 2, figsize=(8.1, 3.55))
G = [(i,(i+1)%10) for i in range(10)]+[(i,i+10) for i in range(10)]+[(i+10,(i+2)%10+10) for i in range(10)]
outer = [10,12,14,16,18]
angles = np.pi/2+2*np.pi*np.arange(5)/5
pos = {i:np.array([np.cos(t),np.sin(t)]) for i,t in zip(outer, angles)}
inner = sorted(set(range(20))-set(outer))
A = np.zeros((15,15)); B = np.zeros((15,2))
for k,i in enumerate(inner):
    neighbors = [v if u == i else u for u,v in G if i in (u,v)]
    A[k,k] = len(neighbors)
    for j in neighbors:
        if j in pos: B[k] += pos[j]
        else: A[k,inner.index(j)] -= 1
pos.update(dict(zip(inner,np.linalg.solve(A,B))))
ax = axes[0]
for i,j in G:
    p,q=pos[i],pos[j]
    ax.plot([p[0],q[0]],[p[1],q[1]],lw=1.45,color=GOLD,alpha=.92,zorder=1)
    midpoint=(p+q)/2
    ax.scatter(*midpoint,s=9,marker='D',color=GOLD,zorder=2)
ax.scatter(*np.array(list(pos.values())).T,s=61,c=TEAL,edgecolors='white',linewidths=.8,zorder=3)
ax.set_title('6 oscillators',fontsize=13,color=NAVY,weight='bold',pad=8)
ax.text(0,-1.17,'20 wells · 30 saddle passages',ha='center',fontsize=10,color=NAVY)
ax = axes[1]
p = np.array([(np.cos(t),np.sin(t)) for t in np.pi/2+np.arange(6)*np.pi/3])
for i in range(6):
    for j in range(i+1,6):
        a,b=p[i],p[j]; d=b-a; norm=np.array([-d[1],d[0]])/np.linalg.norm(d)
        # Two distinct arcs of the same equilibrium circle.
        for sign in [-1,1]:
            mid=(a+b)/2+sign*.14*norm
            path=MPath([a,mid,b],[MPath.MOVETO,MPath.CURVE3,MPath.CURVE3])
            ax.add_patch(PathPatch(path,facecolor='none',edgecolor=TEAL,lw=1.35,alpha=.78))
ax.scatter(*p.T,s=120,c=NAVY,edgecolors='white',linewidths=1.0,zorder=3)
ax.set_title('10 oscillators',fontsize=13,color=NAVY,weight='bold',pad=8)
ax.text(0,-1.17,'6 junctions · 30 flat arcs',ha='center',fontsize=10,color=NAVY)
for ax in axes:
    ax.set_aspect('equal');ax.set_xlim(-1.23,1.23);ax.set_ylim(-1.28,1.17);ax.axis('off')
fig.subplots_adjust(left=.02,right=.98,bottom=.02,top=.91,wspace=.05)
fig.savefig(HERE/'landscapes.pdf',bbox_inches='tight',pad_inches=.08)
plt.close(fig)
fig, ax = plt.subplots(figsize=(6.8,2.5))
t=np.linspace(0,np.pi/2,401)
l=3*(1-np.sqrt(1-8/9*np.sin(2*t)**2)); h=6-l
ax.plot(t,l,color=TEAL,lw=2.6,label='slow transverse modes (×3)')
ax.plot(t,h,color=GOLD,lw=2.2,label='fast transverse modes (×3)')
ax.plot(t,np.full_like(t,6),color=NAVY,lw=1.3,ls='--',label='constant modes (×2)')
ax.scatter([np.pi/4,np.pi/4],[2,4],color=[TEAL,GOLD],zorder=5,s=26)
ax.set_xlim(0,np.pi/2);ax.set_ylim(0,6.4);ax.set_xticks([0,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2],['0',r'$\pi/8$',r'$\pi/4$',r'$3\pi/8$',r'$\pi/2$']);ax.set_yticks([0,2,4,6]);ax.set_xlabel(r'Circle parameter $\tau$');ax.set_ylabel('Hessian rate');ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.15)
ax.legend(loc='center',bbox_to_anchor=(.5,-.35),frameon=False,ncol=2,fontsize=8)
fig.subplots_adjust(bottom=.34,top=.96,left=.12,right=.98);fig.savefig(HERE/'relaxation.pdf',bbox_inches='tight',pad_inches=.08)
