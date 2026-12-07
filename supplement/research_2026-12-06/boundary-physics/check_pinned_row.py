"""Microscopic Bloch solution for the sinusoidally pinned row. Run with NumPy and Matplotlib."""
from pathlib import Path
import json
import platform
import sys
import time

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
pi = np.pi
ell = (2/np.sqrt(3))**0.5
tau = 0.5+0.5j*np.sqrt(3)
theta_terms = np.arange(9)
odd = 2*theta_terms+1
theta_coeff = 2*(-1.)**theta_terms*np.exp(1j*pi*tau*(theta_terms+0.5)**2)
deriv = pi/ell*np.sum(theta_coeff*odd)


def primitive(z):
    """Magnetic theta section normalized to primitive mean square one."""
    z = np.asarray(z)
    a = np.sum(theta_coeff*np.sin(pi*z[..., None]*odd/ell), axis=-1)
    return (np.sqrt(2)/ell)**0.5*np.exp(pi*(z*z-abs(z)**2)/2)*a


def zero_shift(t):
    return -primitive(-t)/((np.sqrt(2)/ell)**0.5*deriv)


def symbols(t, cutoff):
    ns = np.arange(-cutoff, cutoff+1)
    a = ell*(ns[:, None]+tau*ns[None, :]).ravel()
    gauss = np.exp(-pi*abs(a)**2)
    theta = np.sum(gauss)
    kappa = pi**4*np.sum(abs(a)**4*gauss)-pi**2*theta
    x = np.exp(-pi*abs(a+t[..., None])**2)
    s = np.sum(x, axis=-1)
    c = np.sum(x*np.exp(2j*pi*np.imag(a.conj()*t[..., None])),axis=-1)
    return theta, kappa, 4*s-2*theta, c


def solve(m, halfrows, cutoff=6):
    length, width = m*ell, 2*halfrows/ell
    p = 1/length
    eta = np.arange(-halfrows,halfrows)/width
    t = -1j*(p+1j*eta)
    _, kap, diag, c = symbols(t,cutoff)
    d1, d2 = zero_shift(t), np.conj(zero_shift(-t))
    B = np.stack((np.stack((d1,d2),axis=-1),
                  np.stack((d1,-d2),axis=-1)/1j),axis=1)/2
    C = np.empty((len(t),2,2),dtype=complex)
    C[:,0,0] = C[:,1,1] = diag
    C[:,0,1], C[:,1,0] = 2*c,2*np.conj(c)
    blocks = B@np.linalg.solve(C, np.swapaxes(B.conj(),1,2))
    gram = np.sum(blocks,axis=0)
    normalized_energy = width*pi/(4*kap*p)*np.linalg.inv(gram)
    alpha = pi*p*width
    coth, correction = 1/np.tanh(alpha), alpha/np.sinh(alpha)**2
    expected = np.array([1/(coth-correction),1/(coth+correction)])
    return {
        "horizontal_sites":m, "width_over_wavelength":width/length,
        "energy_over_wide_limit": np.diag(normalized_energy).real.tolist(),
        "asymptotic_with_periodic_images":expected.tolist(),
        "max_imag_diagonal":float(np.max(abs(np.diag(gram).imag)))
    }, eta, blocks, gram


def direct_check():
    m, h = 8, 3
    L,W = m*ell, 2*h/ell
    t = -1j*(1/L+1j/W)
    z = (np.arange(160)[:,None]/160-.5)*L + 1j*(np.arange(128)[None,:]/128-.5)*W
    u = primitive(z)
    def shifted(t):
        return np.exp(1j*pi*np.imag(t.conjugate()*z))*primitive(z-t)
    c1,c2 = .38+.41j, -.15+.62j
    w = c1*shifted(t)+c2*shifted(-t)
    theta,_,diag,c = symbols(np.asarray(t),6)
    direct = np.mean(2*abs(u)**2*abs(w)**2+4*np.real(np.conj(u)*w)**2)-2*theta*np.mean(abs(w)**2)
    block = diag*(abs(c1)**2+abs(c2)**2)+4*np.real(c.conjugate()*c1*c2)
    assert abs(direct-block)<3e-12 and abs(np.mean(abs(u)**4)-theta)<3e-12
    # Independently displace a simple vortex using local complex Newton iteration.
    s = 1.e-5
    def field(z):
        return primitive(z)+s*(c1*np.exp(1j*pi*np.imag(t.conjugate()*z))*primitive(z-t)
                           +c2*np.exp(-1j*pi*np.imag(t.conjugate()*z))*primitive(z+t))
    site=ell
    zp=site
    for _ in range(5):
        zp -= field(zp)/((field(zp+1.e-6)-field(zp-1.e-6))/2.e-6)
    linear = c1*zero_shift(t)*np.exp(2j*pi/m)+c2*zero_shift(-t)*np.exp(-2j*pi/m)
    shift_error=abs((zp-site)/s-linear)
    assert shift_error<1.e-5
    return {"real_space_hessian":float(direct),"bloch_hessian":float(block),
            "vortex_derivative_error_at_step_1e-5":float(shift_error)}


def main():
    tic=time.perf_counter()
    checks=direct_check()
    sizes=(12,24,48,96,160)
    rows=[solve(m,round(2*ell**2*m))[0] for m in sizes]
    narrow=[solve(m,round(ell**2*m/4))[0] for m in sizes]
    m=sizes[-1]
    result,eta,blocks,gram=solve(m,round(2*ell**2*m))
    check8=solve(m,round(2*ell**2*m),8)[0]
    max_cutoff_diff=float(np.max(np.abs(np.array(result["energy_over_wide_limit"])-check8["energy_over_wide_limit"])))
    assert max_cutoff_diff<4e-6
    layers=np.arange(0,round(4*m*ell**2/(2*pi))+1)
    y=layers/ell
    s=y*2*pi/(m*ell)
    z=np.einsum("yn,nij,j->yi",np.exp(2j*pi*y[:,None]*eta),blocks,np.linalg.inv(gram)[:,0])
    blue,red="#006571","#a84923"
    fig,ax=plt.subplots(1,2,figsize=(8.0,3.25),layout="constrained")
    for j,(color,label) in enumerate(((blue,"parallel drive"),(red,"normal drive"))):
        for group,mark in ((rows,"o"),(narrow,"s")):
            ax[0].plot(sizes,[x["energy_over_wide_limit"][j] for x in group],color=color,marker=mark,
                       ls="-" if mark=="o" else "--",ms=3,label=label if mark=="o" else None)
    ax[0].axhline(1,color="#666666",ls=":",lw=1)
    ax[0].set(xlabel="Wavelength / row lattice period",ylabel="Line energy / wide-sample prediction",
              title="(a) Energy of the relaxed crystal")
    ax[0].set_xscale("log",base=2)
    ax[0].legend(frameon=False,fontsize=8)
    ax[1].axhline(0,color="#bbbbbb",lw=1)
    ax[1].plot(s,(1-s)*np.exp(-s),color=blue,label="along row (cosine)")
    ax[1].plot(s,s*np.exp(-s),color=red,label="across rows (sine)")
    ax[1].plot(s[::5],z[::5,0].real,"o",mfc="none",color=blue,ms=3.5)
    ax[1].plot(s[::5],-z[::5,1].imag,"s",mfc="none",color=red,ms=3.5)
    ax[1].set(xlabel=r"Depth $2\pi y/\lambda$",ylabel="Displacement / imposed amplitude",
              title="(b) Tangentially displaced pin row")
    ax[1].legend(frameon=False,fontsize=8)
    fig.savefig(ROOT/"pinned-row-figure.pdf",metadata={"CreationDate":None,"ModDate":None})
    fig.savefig(ROOT/"pinned-row-figure.png",dpi=175)
    result={"python":sys.version,"platform":platform.platform(),"numpy":np.__version__,
            "matplotlib":matplotlib.__version__,"wide":rows,"narrow":narrow,"direct":checks,
            "lattice_cutoffs_6_vs_8_difference":max_cutoff_diff,"random_seed":None,
            "wall_seconds":time.perf_counter()-tic,"units":"area one per vortex; finite Bloch Hessian in binary64"}
    (ROOT/"pinned-row-data.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(json.dumps({"compare":checks,"wide":rows[-1],"narrow":narrow[-1],"cutoff":max_cutoff_diff}))


if __name__=="__main__":
    main()
