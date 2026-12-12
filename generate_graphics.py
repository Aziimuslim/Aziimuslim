from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parents[1]/'assets'
navy='#071825'; gold='#CDA45E'; teal='#009EAD'; ivory='#F5EAD4'
plt.rcParams.update({'figure.facecolor':navy,'axes.facecolor':navy,'text.color':ivory,'axes.labelcolor':ivory,'xtick.color':ivory,'ytick.color':ivory,'axes.edgecolor':'#155579','font.size':10,'svg.fonttype':'none'})
rng=np.random.default_rng(42)
fig,ax=plt.subplots(1,2,figsize=(11,4),layout='constrained')
for center,c in zip([(-2,-1),(2,0),(0,2)],[gold,teal,'#8ED9DC']):
    x=rng.normal(center,.55,(100,2)); ax[0].scatter(*x.T,s=13,c=c,alpha=.75)
ax[0].set(title='Synthetic data clusters',xlabel='Feature 1',ylabel='Feature 2'); ax[0].grid(alpha=.12)
x=rng.normal(size=(400,5)); x[:,1]=.8*x[:,0]+.3*x[:,1]; x[:,3]=-.6*x[:,2]+.5*x[:,3]
im=ax[1].imshow(np.corrcoef(x.T),cmap='BrBG',vmin=-1,vmax=1); ax[1].set(title='Synthetic feature correlations',xticks=range(5),yticks=range(5),xticklabels=list('ABCDE'),yticklabels=list('ABCDE')); fig.colorbar(im,ax=ax[1],shrink=.75)
fig.suptitle('ASIACAMP CODE / DATA SCIENCE LAB — DEMO',color=gold,weight='bold'); fig.savefig(out/'data-lab.svg'); plt.close(fig)
fig=plt.figure(figsize=(10,4.5),layout='constrained'); ax=fig.add_subplot(projection='3d'); u=np.linspace(-3,3,70); X,Y=np.meshgrid(u,u); Z=.35*(X**2+Y**2)+.5*np.sin(2*X)*np.cos(2*Y); ax.plot_surface(X,Y,Z,cmap='viridis',linewidth=0,antialiased=True,alpha=.95); ax.set(xlabel='Parameter 1',ylabel='Parameter 2',zlabel='Illustrative loss'); ax.set_title('Optimization landscape / synthetic function',color=gold); fig.savefig(out/'loss-landscape.svg'); plt.close(fig)
