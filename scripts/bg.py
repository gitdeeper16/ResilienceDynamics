import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, RegularPolygon
fig=plt.figure(figsize=(8.27,11.69));fig.patch.set_facecolor("#FBF9F4")
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,8.27);ax.set_ylim(0,11.69);ax.axis("off")
for x in np.arange(0.4,8.27,0.4):ax.plot([x,x],[0,11.69],c="#EDE9DE",lw=0.3,zorder=0)
for y in np.arange(0.4,11.69,0.4):ax.plot([0,8.27],[y,y],c="#F0ECE2",lw=0.3,zorder=0)
cols={"b":"#C9D6E8","o":"#F0D9B8","g":"#CFE6D8"}
rng=np.random.default_rng(25034665)
def hexband(y0,y1):
    r=0.17;dx=r*1.732;row=0;y=y0
    while y<y1:
        x=0.3+(dx/2 if row%2 else 0)
        while x<8.0:
            if rng.random()<0.55:
                ax.add_patch(RegularPolygon((x,y),6,radius=r*0.95,orientation=0,fc="none",ec=cols[rng.choice(list("bog"))],lw=0.8,alpha=0.8))
            x+=dx
        y+=r*1.5;row+=1
hexband(10.95,11.5);hexband(0.2,0.75)
ax.add_patch(Rectangle((0.3,0.3),7.67,11.09,fc="none",ec="#9FB3D1",lw=0.8))
ax.add_patch(Rectangle((0.34,0.34),7.59,11.01,fc="none",ec="#D7C79B",lw=0.4))
fig.savefig("bg.png",dpi=110)
