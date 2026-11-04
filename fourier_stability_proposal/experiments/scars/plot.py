import numpy as np, sys, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from defects import degrees
X=np.load(sys.argv[1]); out=sys.argv[2]
d,nbr=degrees(X)
plt.rcParams.update({'font.family':'serif','font.size':9})
fig,axs=plt.subplots(1,2,figsize=(6.2,3.15))
def rot(X,th,ph):
    Rz=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]])
    Rx=np.array([[1,0,0],[0,np.cos(ph),-np.sin(ph)],[0,np.sin(ph),np.cos(ph)]])
    return X@Rz.T@Rx.T
for ax,(th,ph) in zip(axs,[(0.3,0.5),(0.3+np.pi,-0.5)]):
    Y=rot(X,th,ph); vis=Y[:,1]<0   # viewer at -y
    ax.add_patch(plt.Circle((0,0),1,fc='none',ec='0.6',lw=0.6))
    for i in np.where(vis)[0]:
        for j in nbr[i]:
            if j>i and vis[j]:
                ax.plot([Y[i,0],Y[j,0]],[Y[i,2],Y[j,2]],color='0.78',lw=0.35,zorder=1)
    depth=-Y[:,1]
    for k,c,s in [(6,'0.55',1.2),(5,'#c0392b',9),(7,'#1f4e9a',9)]:
        m=vis&(d==k); ax.scatter(Y[m,0],Y[m,2],s=s,c=c,zorder=3 if k!=6 else 2,lw=0)
    other=vis&((d<5)|(d>7)); ax.scatter(Y[other,0],Y[other,2],s=12,c='k',marker='s',zorder=4,lw=0)
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.03,1.03); ax.set_ylim(-1.03,1.03)
from matplotlib.lines import Line2D
h=[Line2D([],[],marker='o',ls='',color='#c0392b',ms=4,label='5 neighbours'),Line2D([],[],marker='o',ls='',color='#1f4e9a',ms=4,label='7 neighbours'),Line2D([],[],marker='o',ls='',color='0.55',ms=2,label='6 neighbours')]
fig.legend(handles=h,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(0.5,-0.01))
plt.subplots_adjust(left=0.01,right=0.99,top=0.99,bottom=0.08,wspace=0.04)
fig.savefig(out); fig.savefig(out.replace('.pdf','.png'),dpi=200)
u,c=np.unique(d,return_counts=True); print(dict(zip(u,c)))
