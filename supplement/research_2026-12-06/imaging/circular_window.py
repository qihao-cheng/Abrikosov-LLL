"""Disk-window Abrikosov ratio of a single immobile triangular LLL field."""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.signal import convolve2d
from scipy.special import j1
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


ROOT = Path(__file__).resolve().parent
ELL = np.sqrt(2 / np.sqrt(3))
TAU = 0.5 + 0.5j * np.sqrt(3)
CENTERS = [(0.,0.), (1/3,1/3)]


def density_coefficients(cutoff):
    integers = np.arange(-cutoff,cutoff+1)
    p,q = np.meshgrid(integers,integers,indexing="ij")
    norm = p*p-p*q+q*q
    signs = 1 - 2*((p+q+p*q)%2)
    density = signs * np.exp(-np.pi*ELL**2*norm/2)
    fourth = convolve2d(density,density,mode="full")
    padded = np.zeros_like(fourth)
    padded[cutoff:3*cutoff+1,cutoff:3*cutoff+1] = density
    return padded, fourth


def multipliers(radii,shells):
    z = 2*np.pi*ELL*np.asarray(radii)[:,None]*np.sqrt(shells)[None,:]
    out = np.ones_like(z)
    np.divide(2*j1(z),z,out=out,where=z!=0)
    return out


def spectral(radii,centers,cutoff=6):
    density,fourth = density_coefficients(cutoff)
    integers = np.arange(-2*cutoff,2*cutoff+1)
    p,q = np.meshgrid(integers,integers,indexing="ij")
    shells,indices = np.unique((p*p-p*q+q*q).ravel(),return_inverse=True)
    groups2 = np.empty((len(shells),len(centers)))
    groups4 = np.empty_like(groups2)
    for i,(x,y) in enumerate(centers):
        phase = np.cos(2*np.pi*(p*x+q*y))
        groups2[:,i] = np.bincount(indices,weights=(density*phase).ravel())
        groups4[:,i] = np.bincount(indices,weights=(fourth*phase).ravel())
    filt = multipliers(radii,shells)
    second,four = filt@ groups2,filt@ groups4
    return four/second**2, float(fourth[2*cutoff,2*cutoff])


def center_average(radii,size):
    points = [(p/size,q/size) for p in range(size) for q in range(size)]
    curves,_ = spectral(radii,points)
    return np.mean(curves,axis=1)


def theta_density(z):
    # Reduce the argument by actual direct lattice periods before summing.
    y_frac = ELL*z.imag
    x_frac = z.real/ELL-y_frac/2
    z = ELL*(x_frac-np.floor(x_frac+0.5) +
             TAU*(y_frac-np.floor(y_frac+0.5)))
    theta = np.zeros_like(z)
    w = np.pi*z/ELL
    for k in range(9):
        theta += 2*(-1)**k*np.exp(1j*np.pi*TAU*(k+0.5)**2)*np.sin((2*k+1)*w)
    return np.sqrt(2)/ELL*np.exp(-2*np.pi*z.imag**2)*abs(theta)**2


def direct_disk(radius,center,nr,nphi):
    nodes,weights = leggauss(nr)
    r = (1+nodes)/2
    phase = np.exp(2j*np.pi*np.arange(nphi)/nphi)
    z0 = ELL*(center[0]+TAU*center[1])
    # Normalized disk area gives radial weights 2*r*dr.
    rho = theta_density(z0+radius*r[:,None]*phase[None,:])
    m2 = np.dot(weights*r,np.mean(rho,axis=1))
    m4 = np.dot(weights*r,np.mean(rho*rho,axis=1))
    return float(m4/m2**2)


def save_figure(radii,delta,mean_delta):
    plt.rcParams.update({"font.size":9.2,"font.family":"DejaVu Sans",
        "axes.spines.right":False,"axes.spines.top":False,"pdf.fonttype":42,
        "xtick.direction":"out","ytick.direction":"out"})
    fig,axes = plt.subplots(3,1,figsize=(7.05,6.35),layout="constrained")
    colors = ("#006D78","#B64926")
    handles=[Line2D([0],[0],color=c,lw=1.6) for c in colors]
    axes[0].legend(handles,["Vortex center","Triangle centroid"],frameon=False,
                   loc="upper right",ncol=2,handlelength=2)
    for ax,letter,title in zip(axes,("a","b","c"),
        ("Ratio on an observation disk","Oscillations at two fixed centers",
         "Mean over window centers")):
        ax.set_title(f"({letter})  {title}",loc="left",fontsize=10.2,pad=5)
        ax.axhline(0,color="#777777",lw=.65,zorder=1)
        ax.grid(axis="y",color="#DFE2E4",linewidth=.5)
    shown = radii<=12
    for j,c in enumerate(colors):
        axes[0].plot(radii[shown],delta[shown,j],color=c,lw=1.35)
        axes[1].plot(radii,radii**1.5*delta[:,j],color=c,lw=1.05)
    axes[0].set_ylabel(r"$\beta_R-\Theta_\triangle$")
    axes[0].set_xlim(radii[0],12)
    axes[1].set_ylabel(r"$R^{3/2}(\beta_R-\Theta_\triangle)$")
    axes[2].plot(radii,radii**3*mean_delta,color="#553B83",lw=1.05)
    axes[2].set_ylabel(r"$R^3(\langle\beta_R\rangle-\Theta_\triangle)$")
    for ax in axes[1:]:
        ax.set_xlim(radii[0],radii[-1])
    for ax in axes:
        ax.set_xlabel(r"Window radius $R$ (unit-flux cell area $=1$)",fontsize=9)
    fig.savefig(ROOT/"triangular-window.pdf",metadata={"Title":"Circular windows in a fixed triangular LLL crystal",
                                                       "CreationDate":None,"ModDate":None})
    fig.savefig(ROOT/"triangular-window.png",dpi=165)
    plt.close(fig)


if __name__=="__main__":
    radii = np.linspace(1.5,36,2209)
    ratios,theta = spectral(radii,CENTERS)
    mean = center_average(radii,24)
    mean32 = center_average(radii[::16],32)
    differences = []
    for r in (1.5,3.875,7.3,12.1):
        spec,_ = spectral([r],CENTERS)
        for j,center in enumerate(CENTERS):
            direct = direct_disk(r,center,116,704)
            coarse = direct_disk(r,center,76,416)
            differences.append({"radius":r,"center_uv":list(center),
                "fourier_ratio":float(spec[0,j]),"direct_theta_ratio":direct,
                "fourier_minus_direct":float(spec[0,j]-direct),
                "direct_coarse_minus_fine":coarse-direct})
    cutoff8,_ = spectral(radii[::16],CENTERS,8)
    maxdirect = max(abs(row["fourier_minus_direct"]) for row in differences)
    maxgrid = float(np.max(np.abs(mean[::16]-mean32)))
    maxcut = float(np.max(np.abs(cutoff8-ratios[::16])))
    assert maxdirect<2e-10 and maxgrid<1e-12 and maxcut<1e-12
    (ROOT/"checks.json").write_text(json.dumps({"theta":theta,
        "max_absolute_direct_error":maxdirect,"max_center_grid_24_vs_32":maxgrid,
        "max_fourier_cutoff_6_vs_8":maxcut,"direct_polar_checks":differences},
        indent=2)+"\n",encoding="utf-8")
    save_figure(radii,ratios-theta,mean-theta)
    print(f"Theta {theta:.15g}; max direct error {maxdirect:.3g}; grid error {maxgrid:.3g}; Fourier cutoff error {maxcut:.3g}.")
