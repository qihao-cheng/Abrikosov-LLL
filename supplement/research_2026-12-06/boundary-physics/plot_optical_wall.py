"""Plot equilibrated LLL wall profiles and the paired orientation contrast."""
import json
import importlib.util
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.lines import Line2D

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("wallcheck",ROOT/"optical-wall-check.py")
wc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(wc)


def main():
    runs=json.loads((ROOT/"wall-data.json").read_text())["runs"]
    checked=json.loads((ROOT/"wall-realspace.json").read_text())["checks"]
    audit={r["run_index"]:r for r in checked}
    indexed=list(enumerate(runs))
    periods=sorted({r["M"] for r in runs})
    widths=sorted({r["width"] for r in runs})
    waists=sorted({r["w"] for r in runs})
    def pair(w,m,width):
        opts=[(i,r) for i,r in indexed if (r["w"],r["M"],r["width"])==(w,m,width)]
        if len({r["angle"] for i,r in opts})!=2:
            return None
        return tuple(min((x for x in opts if x[1]["angle"]==angle), key=lambda x:x[1]["energy"]) for angle in (0,30))

    # Choose the widest common strip with at least a doubled tangential period.
    examples=[(w,m,n,pair(w,m,n)) for w in waists for m in periods for n in widths if pair(w,m,n)]
    preferred=min(examples,key=lambda z:(abs(z[0]-.2),-z[2],-z[1]))
    w_plot,m_plot,width_plot,trial=preferred
    fig=plt.figure(figsize=(9.6,7.7),layout="constrained")
    grid=fig.add_gridspec(2,2,height_ratios=(1.15,1))
    cmap="viridis"; norm=Normalize(0,1.5)
    for j,(i,r) in enumerate(trial):
        ax=fig.add_subplot(grid[0,j])
        pf=wc.Profile(r)
        xs=np.linspace(0,3.1,330); ys=np.linspace(-.6,3.12,371)
        coeff=pf.norm*pf.c*np.exp(-np.pi*(ys[:,None]-pf.k)**2)
        image=np.abs(coeff @ np.exp(-2j*np.pi*pf.k[:,None]*xs))**2
        im=ax.imshow(image,origin="lower",extent=(xs[0],xs[-1],ys[0],ys[-1]),aspect="equal",cmap=cmap,norm=norm)
        for yindex in range(-6,12):
            by=(yindex+.5+pf.zeta)/pf.P
            if -.3<by<ys[-1]:
                bx=pf.P*((.75-yindex/2)%1)
                for xx in np.arange(bx-pf.P,4.2+pf.P,pf.P):
                    if 0<xx<xs[-1]:
                        ax.scatter(xx,by,marker="+",s=43,color="#e1e7f2",lw=1.05)
        for x,y,_ in audit[i]["visible_zeros"]:
            for xx in np.arange(x-pf.T,4.2+pf.T,pf.T):
                if 0<xx<xs[-1] and ys[0]<y<ys[-1]:
                    ax.scatter(xx,y,marker="o",s=38,edgecolor="#ffab45",facecolor="none",lw=1.25)
        ax.axhline(0,color="white",lw=1,ls="--")
        ax.set(xlim=(xs[0],xs[-1]),ylim=(ys[0],ys[-1]),xlabel=r"Along wall  $x/\sqrt{A_\Phi}$",
               ylabel=r"Into gas  $y/\sqrt{A_\Phi}$" if j==0 else "",title=f"({chr(97+j)})   {r['angle']}° crystal")
        if j==1:
            fig.colorbar(im,ax=ax,shrink=.75,label=r"Density / $\bar n$")
    ax=fig.add_subplot(grid[1,0])
    # Include all matched widths for doubled cells and a primitive comparison.
    styles=["#97baba","#378388","#00515b","#302854"]
    traces=[]
    for ridx,n in enumerate(widths):
        series=[(w,pair(w,2,n)) for w in waists if pair(w,2,n)]
        if series:
            x=[v[0] for v in series]; y=[v[1][1][1]["energy"]-v[1][0][1]["energy"] for v in series]
            ax.plot(x,y,"o-",ms=4,color=styles[min(ridx,len(styles)-1)],label=f"2 periods, depth {n:g}")
            traces.extend(y)
    series=[(w,pair(w,1,max(widths))) for w in waists if pair(w,1,max(widths))]
    if series:
        x=[v[0] for v in series];y=[v[1][1][1]["energy"]-v[1][0][1]["energy"] for v in series]
        ax.plot(x,y,"s--",mfc="none",color="#a85129",ms=5,label="1 period, largest depth")
        traces.extend(y)
    ax.axhline(0,color="#777777",lw=.8)
    ax.set(xlabel=r"Wall softness  $w/\sqrt{A_\Phi}$",ylabel=r"Line-energy difference  $\sigma_{30}-\sigma_0$",
           title="(c)   Competing bulk orientations")
    ax.legend(fontsize=7,frameon=False)
    ax=fig.add_subplot(grid[1,1])
    for j,(i,r) in enumerate(trial):
        pf=wc.Profile(r)
        y=np.linspace(-1.2,3.1,450)
        ax.plot(y,pf.mean_density(y),color=("#006771","#b04e23")[j],lw=1.6,label=f"{r['angle']}°")
    ax.axvline(0,color="#777777",lw=.8,ls="--")
    ax.set(xlabel=r"Into gas  $y/\sqrt{A_\Phi}$",ylabel="Density averaged along wall",
           title="(d)   Equilibrium edge profiles")
    ax.legend(frameon=False,fontsize=8)
    handles=[Line2D([],[],ls="none",marker="o",mfc="none",mec="#a85908",label="Relaxed vortex (visible density)"),
             Line2D([],[],ls="none",marker="+",color="#687887",label="Bulk lattice extrapolation")]
    fig.legend(handles=handles,loc="outside lower center",ncol=2,frameon=False,fontsize=9)
    fig.savefig(ROOT/"optical-wall-orientation.pdf",metadata={"CreationDate":None,"ModDate":None})
    fig.savefig(ROOT/"optical-wall-orientation.png",dpi=165)
    table=[r"\begin{tabular}{rrrr}",r"\toprule",
           r"$w$ & $\sigma_0$ & $\sigma_{30}$ & $\sigma_{30}-\sigma_0$ \\",r"\midrule"]
    for w in waists:
        vals=pair(w,2,width_plot)
        if vals:
            s0,s30=(r["energy"] for _,r in vals)
            table.append(f"{w:g} & {s0:.6f} & {s30:.6f} & {s30-s0:.6f} "+r"\\")
    table += [r"\bottomrule",r"\end{tabular}"]
    (ROOT/"wall-table.tex").write_text("\n".join(table)+"\n",encoding="utf-8")
    (ROOT/"wall-figure-settings.json").write_text(json.dumps({"w":w_plot,"depth":width_plot,"M":m_plot,"run_indices":[i for i,r in trial],
                 "density_visibility_floor":.1,"energy_units":"g nbar² sqrt(A_flux)"},indent=2)+"\n")


if __name__=="__main__":
    main()
