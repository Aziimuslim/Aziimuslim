from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.animation import FuncAnimation, PillowWriter
out=Path(__file__).resolve().parents[1]/'assets'; out.mkdir(exist_ok=True)
navy='#071825'; gold='#CDA45E'; teal='#009EAD'; ivory='#F5EAD4'
plt.rcParams.update({'figure.facecolor':navy,'axes.facecolor':navy,'text.color':ivory,'axes.labelcolor':ivory,'xtick.color':ivory,'ytick.color':ivory,'font.size':10,'svg.fonttype':'path','svg.hashsalt':'asiacamp'})
cmap=LinearSegmentedColormap.from_list('brand',[navy,'#155579',teal,'#8ED9DC',gold,ivory]); corrmap=LinearSegmentedColormap.from_list('corr',[gold,navy,teal])
def axis(ax, title):
    ax.set_title(title,color=gold,pad=12,weight='bold'); ax.view_init(27,-58)
    for a in (ax.xaxis,ax.yaxis,ax.zaxis):
        a.set_pane_color((.035,.105,.16,1)); a._axinfo['grid']['color']=(.2,.45,.55,.25); a.line.set_color('#155579')
    ax.tick_params(labelsize=8,pad=1)
def save(fig,name):
    fig.savefig(out/(name+'.svg'),metadata={'Date':None}); fig.savefig(out/(name+'.png'),dpi=220); plt.close(fig)
rng=np.random.default_rng(42)
fig=plt.figure(figsize=(12,6)); a=fig.add_subplot(121,projection='3d'); b=fig.add_subplot(122,projection='3d')
for center,c in zip([(-2,-1,1),(2,0,-1),(0,2,2)],[gold,teal,'#8ED9DC']):
    p=rng.normal(center,.45,(100,3)); a.scatter(*p.T,s=15,c=c,alpha=.85,edgecolors='none')
axis(a,'01 / 3D feature clusters'); a.set(xlabel='Feature 1',ylabel='Feature 2',zlabel='Feature 3')
x=rng.normal(size=(400,5)); x[:,1]=.8*x[:,0]+.3*x[:,1]; x[:,3]=-.6*x[:,2]+.5*x[:,3]; r=np.corrcoef(x.T); i,j=np.meshgrid(np.arange(5),np.arange(5)); v=r.ravel(); b.bar3d(i.ravel()-.3,j.ravel()-.3,np.minimum(v,0),.6,.6,abs(v),color=corrmap((v+1)/2),shade=True); b.set(xticks=range(5),yticks=range(5),xticklabels=list('ABCDE'),yticklabels=list('ABCDE'),zlim=(-1,1),zlabel='Pearson r'); axis(b,'02 / 3D correlation matrix')
fig.suptitle('ASIACAMP CODE  /  SCIENTIFIC LAB',color=gold,fontsize=19,weight='bold',y=.96); fig.text(.5,.035,'SYNTHETIC DATA  /  GOLD: NEGATIVE CORRELATION  /  TEAL: POSITIVE',ha='center',color=ivory,fontsize=9); fig.subplots_adjust(left=.03,right=.94,bottom=.09,top=.88,wspace=.02); save(fig,'data-lab')
def loss(x,y): return .35*(x*x+y*y)+.5*np.sin(2*x)*np.cos(2*y)
u=np.linspace(-3,3,85); X,Y=np.meshgrid(u,u); Z=loss(X,Y)
def landscape():
    fig=plt.figure(figsize=(9,5.6)); ax=fig.add_subplot(111,projection='3d'); ax.plot_surface(X,Y,Z,cmap=cmap,linewidth=0,antialiased=True,rcount=65,ccount=65,alpha=.92); ax.contour(X,Y,Z,zdir='z',offset=-.7,levels=12,cmap=cmap,linewidths=.7); ax.set(xlabel='Parameter 1',ylabel='Parameter 2',zlabel='Illustrative loss',zlim=(-.7,7)); axis(ax,'03 / Optimization landscape'); fig.subplots_adjust(left=.06,right=.92,bottom=.08,top=.88); fig.text(.5,.035,'ASIACAMP CODE  /  SYNTHETIC OBJECTIVE FUNCTION',ha='center',color=gold,fontsize=9); return fig,ax
fig,ax=landscape(); save(fig,'loss-landscape')
fig,ax=landscape(); ax.set_title('04 / Gradient descent in 3D',color=gold,weight='bold'); p=np.array([2.7,2.4]); path=[p.copy()]
for _ in range(39):
    x,y=p; p=p-.13*np.array([.7*x+np.cos(2*x)*np.cos(2*y),.7*y-np.sin(2*x)*np.sin(2*y)]); path.append(p.copy())
p=np.array(path); z=loss(*p.T); line,=ax.plot([],[],[],color=ivory,lw=2.5); dot,=ax.plot([],[],[],marker='o',color=gold,markersize=8); label=ax.text2D(.04,.91,'',transform=ax.transAxes,color=ivory)
def update(k):
    line.set_data_3d(p[:k+1,0],p[:k+1,1],z[:k+1]+.07); dot.set_data_3d([p[k,0]],[p[k,1]],[z[k]+.09]); label.set_text(f'Step {k:02d}  |  Loss {z[k]:.3f}'); return line,dot,label
FuncAnimation(fig,update,frames=len(p),interval=140).save(out/'gradient-descent.gif',writer=PillowWriter(fps=7),dpi=95); plt.close(fig)
