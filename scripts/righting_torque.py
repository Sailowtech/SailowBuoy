import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch, Arc
plt.rcParams['font.family']='Arial'
RED='#D0392B'; BLUE='#2f6fd6'; DARK='#413C3A'; GREY='#8a8f94'; WATER='#d8ecf7'
def R(p,th):
    c,s=np.cos(th),np.sin(th); x,y=p; return np.array([x*c+y*s,-x*s+y*c])
L=1.6  # drawn ballast length
def panel(ax,th,mode,title):
    ax.set_xlim(-1.6,1.6); ax.set_ylim(-2.35,1.75); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(plt.Rectangle((-1.6,-2.35),3.2,2.35,fc=WATER,ec='none',zorder=0))
    ax.plot([-1.6,1.6],[0,0],color='#5b9bd5',lw=1.5,zorder=1)
    hull=[R(p,th) for p in [(-0.6,-0.18),(0.6,-0.18),(0.6,0.18),(-0.6,0.18)]]
    ax.add_patch(Polygon(hull,fc='#f08a3c',ec=DARK,lw=1.5,zorder=3))
    m0,m1=R((0,0.18),th),R((0,1.25),th); ax.plot([m0[0],m1[0]],[m0[1],m1[1]],color=DARK,lw=3,zorder=3)
    st=R((0,1.3),th); ax.add_patch(plt.Circle(st,0.09,fc='#cccccc',ec=DARK,zorder=4))
    for sgn in (-1,1):
        a,b=R((sgn*0.15,0.2),th),R((sgn*0.75,0.95),th); ax.plot([a[0],b[0]],[a[1],b[1]],color='#22445A',lw=5,zorder=2)
    A=R((0,-0.18),th)
    if mode=='rigid':
        bb=R((0,-0.18-L),th); ax.plot([A[0],bb[0]],[A[1],bb[1]],color=GREY,lw=4,zorder=2)
        G=R((0,-0.75),th)
    else:
        bb=A+np.array([0,-L]); ax.plot([A[0],bb[0]],[A[1],bb[1]],color=GREY,lw=1.5,ls=(0,(4,2)),zorder=2)
        G=R((0,0.25),th)
    ax.add_patch(plt.Rectangle((bb[0]-0.13,bb[1]-0.16),0.26,0.16,fc=DARK,zorder=4))
    ax.text(bb[0]+0.2,bb[1]-0.08,'ballast',fontsize=10,color=DARK,va='center')
    B=np.array([0.0,-0.09]) if th==0 else np.array([0.22,-0.11])
    # forces
    ax.annotate('',xy=(B[0],B[1]+0.75),xytext=B,arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=2.5),zorder=6)
    ax.annotate('',xy=(G[0],G[1]-0.75),xytext=G,arrowprops=dict(arrowstyle='-|>',color=RED,lw=2.5),zorder=6)
    ax.plot(*B,'o',color=BLUE,ms=9,zorder=7); ax.plot(*G,'o',color=RED,ms=9,zorder=7)
    ax.text(B[0]+0.08,B[1]+0.45,'buoyancy',color=BLUE,fontsize=10,bbox=dict(fc='white',ec='none',pad=1,alpha=0.85))
    ax.text(G[0]+0.08,G[1]-0.68,'weight',color=RED,fontsize=10)
    ax.text(B[0]+0.1,B[1]-0.02,'B',color=BLUE,fontsize=13,weight='bold',va='top')
    ax.text(G[0]-0.22,G[1]+0.08,'G',color=RED,fontsize=13,weight='bold',va='center')
    if mode=='rope':
        ax.annotate('',xy=(A[0],A[1]-0.5),xytext=A,arrowprops=dict(arrowstyle='-|>',color='#7a3fb0',lw=2),zorder=6)
        ax.text(A[0]-0.08,A[1]-0.55,'pull of the rope\n= weight of the ballast,\napplied at A',color='#7a3fb0',fontsize=8.5,ha='right',va='top')
        ax.plot(*A,'s',color='#7a3fb0',ms=7,zorder=7); ax.text(A[0]+0.07,A[1]-0.12,'A',color='#7a3fb0',fontsize=11,weight='bold')
    if th!=0:
        y=-1.95 if mode=='rigid' else 0.95
        ax.plot([G[0],G[0]],[G[1],y],color=RED,lw=0.8,ls=':'); ax.plot([B[0],B[0]],[B[1],y],color=BLUE,lw=0.8,ls=':')
        ax.annotate('',xy=(B[0],y),xytext=(G[0],y),arrowprops=dict(arrowstyle='<->',color=DARK,lw=1.2))
        ax.text((G[0]+B[0])/2,y+(-0.13 if mode=='rigid' else 0.07),'d',ha='center',fontsize=12,weight='bold',color=DARK,va='center')
        rot='rights the buoy (large d)' if mode=='rigid' else 'much weaker (small d, whatever the rope length)'
        col='#1e8a4c' if mode=='rigid' else '#c77700'
        sign=1 if mode=='rigid' else -1
        ax.add_patch(FancyArrowPatch((0.95,0.3*sign+0.6),(0.55,1.25 if sign>0 else -0.1),connectionstyle=f'arc3,rad={0.35*sign}',arrowstyle='-|>',mutation_scale=18,color=col,lw=2.2,zorder=8) if False else plt.Circle((0,0),0,fc='none'))
        ax.text(1.55,1.62,f'torque {rot}',ha='right',fontsize=10,color=col,weight='bold')
    ax.set_title(title,fontsize=12,color=DARK,weight='bold',pad=6)
fig,axs=plt.subplots(1,3,figsize=(15,6.6),dpi=160)
th=np.radians(20)
panel(axs[0],0,'rigid','1. Upright: G and B on the same vertical\n→ the two forces cancel, no torque')
panel(axs[1],th,'rigid','2. Tilted, ballast on a RIGID link:\nG (low) moves to the other side of B')
panel(axs[2],th,'rope','3. Tilted, ballast on a ROPE:\nthe rope stays vertical, the ballast only pulls at A,\nso G is as if the ballast were at A')
fig.text(0.5,0.03,'Weight and buoyancy stay vertical and equal; only their horizontal distance d changes when the buoy tilts.   '
         'Righting torque  M = m·g·d = m·g·(z_B − z_G)·sin θ   (simplified: shift of B neglected).   Schematic, not to scale.',
         ha='center',fontsize=10,color=DARK)
fig.subplots_adjust(left=0.01,right=0.99,top=0.88,bottom=0.08,wspace=0.04)
fig.savefig('righting_torque.png',facecolor='white')
print('ok')
