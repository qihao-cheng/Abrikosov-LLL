"""Compare registered smooth-edge and reconstructed terminations of the optical step."""
import json
import importlib.util
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize

root=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("wallcheck",root/"optical-wall-check.py")
wc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(wc)
challenges=json.loads((root/"wall-challenge.json").read_text())["runs"]


def registry_signal(pf,ys):
    x=np.arange(320)*pf.T/320
    coeff=pf.norm*pf.c*np.exp(-np.pi*(ys[:,None]-pf.k)**2)
    phase=np.exp(-2j*np.pi*pf.k[:,None]*x)
    density=abs(coeff@phase)**2
    shifted=abs((coeff*np.exp(-2j*np.pi*pf.k*pf.P))@phase)**2
    rms=np.sqrt(np.mean((shifted-density)**2,axis=1)/(2*np.mean(density**2,axis=1)))
    return np.where(pf.mean_density(ys)>=.1,rms,np.nan)


def bragg_amplitudes(pf,ys,harmonics):
    # Exact Fourier coefficients of the line density from orbital differences.
    coeff=pf.norm*pf.c*np.exp(-np.pi*(ys[:,None]-pf.k)**2)
    mass=pf.mean_density(ys)
    return np.stack([np.abs(np.sum(coeff[:,j:]*coeff[:,:-j].conj(),axis=1))/mass
                     for j in harmonics],axis=1)


def main():
    fig=plt.figure(figsize=(10.6,6.75),layout="constrained")
    grid=fig.add_gridspec(2,2,width_ratios=(1.63,1.))
    ys=np.linspace(-.55,7.18,470)
    sharp=[]; stats=[]
    i,r=min(((i,r) for i,r in enumerate(challenges) if r["angle"]==0 and r["w"]==0),key=lambda x:x[1]["energy"])
    sharp.append((i,r))
    branches=json.loads((root/"wall-incommensurate-branches.json").read_text())["runs"]
    thick=next(r for r in branches if (r["branch"],r["width"],r["w"])==("eight_seeded",14,0))
    sharp.append((None,thick))
    for l,(i,r) in enumerate(sharp):
        ax=fig.add_subplot(grid[l,0]);pf=wc.Profile(r)
        xmax=2*min(v["T"] for _,v in sharp)
        xs=np.linspace(0,xmax,850)
        coeff=pf.norm*pf.c*np.exp(-np.pi*(ys[:,None]-pf.k)**2)
        rho=abs(coeff@np.exp(-2j*np.pi*pf.k[:,None]*xs))**2
        im=ax.imshow(rho,origin="lower",extent=(0,xmax,ys[0],ys[-1]),aspect="equal",
                     cmap="viridis",norm=Normalize(0,1.55))
        ax.axhline(0,ls="--",color="white",lw=1)
        ax.axvline(pf.T,ls=":",color="white",lw=.8)
        for x,y,mass in pf.visible_zeros(lo=ys[0],hi=ys[-1]):
            xx=np.arange(x,xmax,pf.T)
            ax.scatter(xx,np.full_like(xx,y),s=22,marker="o",facecolor="none",edgecolor="#ffa53c",lw=.9)
        for row in range(-9,16):
            y=(row+.5+pf.zeta)/pf.P
            if -.3<y<ys[-1]:
                x0=pf.P*((.75-row/2)%1)
                xx=np.arange(x0,xmax,pf.P)
                ax.scatter(xx,np.full_like(xx,y),marker="+",s=17,color="#e3e7ee",lw=.72)
        ax.set(xlim=(0,xmax),ylim=(ys[0],ys[-1]),ylabel=r"Into gas  $y/\sqrt{A_\Phi}$",
               xlabel=r"Along wall  $x/\sqrt{A_\Phi}$" if l==1 else "",
               title=f"({chr(97+l)})  {r['angle']}° in the bulk, sharp optical step")
        if l==1: fig.colorbar(im,ax=ax,orientation="horizontal",shrink=.64,pad=.06,label=r"Density / $\bar n$")
        yq=np.linspace(-.6,7.,760)
        signal=registry_signal(pf,yq)
        peak=np.nanargmax(signal)
        stats.append({"angle":r["angle"],"w":0,"M":r["M"],"P":pf.P,"T":pf.T,
                      "energy":r["energy"],"peak_resolved_registry_signal":float(signal[peak]),
                      "peak_depth":float(yq[peak]),"visibility_floor":.1})

    ax=fig.add_subplot(grid[0,1])
    for name, marker, color in [("wall-crossing.json","o-","#006671"),
                                ("wall-crossing-depth22.json","s","#ac5325")]:
        scan=json.loads((root/name).read_text())
        energies={(r["w"],r["M"]):r["energy"] for r in scan["runs"]}
        widths=sorted({w for w,m in energies if m==4 and w<.1501})
        gaps=[1000*(energies[w,4]-energies[w,1]) for w in widths]
        ax.plot(widths,gaps,marker,color=color,mfc="white",ms=4,
                label=f"4 aligned rows, depth {scan['width']:.0f}")
    e={(r["w"],r["branch"]):r["energy"] for r in branches if r["width"]==14}
    xx=sorted({w for w,label in e if label=="eight_seeded" and (w,"primitive") in e and w<=.1501})
    ax.plot(xx,[1000*(e[w,"eight_seeded"]-e[w,"primitive"]) for w in xx],
            "--",color="#752f7a",label="5 aligned rows, depth 14",lw=1.4)
    w_cross=scan["crossings"][0]
    ax.axhline(0,color="#888888",lw=.75)
    ax.axvline(w_cross,color="#777777",ls=":",lw=1)
    ax.set(xlabel=r"Wall softness  $w/\sqrt{A_\Phi}$",
           ylabel=r"$10^3(\sigma_{\rm rec}-\sigma_{\rm prim})$",
           title="(c)  Competing edges with 30° bulk")
    factor=2*np.log(9)*np.sqrt(2*np.pi)
    sec=ax.secondary_xaxis("top",functions=(lambda w:factor*w,lambda d:d/factor))
    sec.set_xlabel(r"10–90% wall width in $\ell_B$")
    sec.set_xticks([0,.5,1.,1.5])
    ax.legend(fontsize=8,frameon=False,loc="upper left")
    ax=fig.add_subplot(grid[1,1])
    pf=wc.Profile(sharp[1][1])
    modes=[pf.M,sharp[1][1]["leading_harmonic"]]
    yp=np.linspace(-.3,10.,610)
    amps=bragg_amplitudes(pf,yp,modes)
    amps[pf.mean_density(yp)<.1,:]=np.nan
    for j,mode in enumerate(modes):
        ax.plot(yp,amps[:,j],color=("#006671","#ac5325")[j],
                label=f"Mode {mode} ({('bulk','edge')[j]} spacing)")
    ax.set(xlabel=r"Into gas  $y/\sqrt{A_\Phi}$",ylabel="Density amplitude / local mean",
           title="(d)  Fourier readout for 30° bulk")
    ax.legend(frameon=False,fontsize=8)
    stats[1]["tangential_harmonics"]=modes
    for yy in [1.,2.,3.,4.,5.,8.,10.]:
        stats[1].setdefault("density_harmonics_by_depth",{})[yy]=bragg_amplitudes(pf,np.array([yy]),modes)[0].tolist()
    fig.savefig(root/"wall-reconstruction.pdf",metadata={"CreationDate":None,"ModDate":None})
    fig.savefig(root/"wall-reconstruction.png",dpi=155)
    (root/"reconstruction-signal.json").write_text(json.dumps(stats,indent=2)+"\n")


if __name__=="__main__":
    main()
