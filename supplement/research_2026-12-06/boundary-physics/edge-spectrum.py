"""Neumann edge energy near Hc3, unit field. Numerical (not interval) evaluation."""
from pathlib import Path
import json
import numpy as np
from scipy.special import pbdv
from scipy.integrate import simpson, cumulative_simpson, solve_bvp
from scipy.optimize import brentq

ROOT=Path(__file__).resolve().parent


def spectrum(end, nodes):
    root=brentq(lambda k:pbdv((k*k-1)/2,-np.sqrt(2)*k)[1],0.4,0.95,xtol=1e-14)
    t=np.linspace(0,end,nodes)
    x=np.sqrt(2)*(t-root)
    f,df=pbdv((root**2-1)/2,x)
    norm=np.sqrt(simpson(f*f,x=t))
    f,df=f/norm,np.sqrt(2)*df/norm
    I=simpson(f**4,x=t)
    Ip=f[0]**4-2*f[0]**2*I
    lpp=2*root*f[0]**2
    # -integral_t^end of phi(phi^3-I phi). This uses the decaying end,
    # avoiding loss from subtracting an almost complete integral near infinity.
    src=f**4-I*f**2
    primitive=-cumulative_simpson(src[::-1],x=-t[::-1],initial=0)[::-1]
    B=simpson((primitive/f)**2,x=t)
    return dict(k0=root,theta0=root**2,I=I,I_prime=Ip,lambda_second=lpp,
                resolvent_B=B,A2=1/(2*I),A3_profile=B/I**3,
                A3_momentum=Ip**2/(8*lpp*I**3),
                A3=(B+Ip**2/(8*lpp))/I**3,
                k_slope=-Ip/(2*lpp*I)),t,f,df


def nonlinear(eps,data,end):
    t=np.linspace(0,end,301)
    k0,mu=data["k0"],data["theta0"]+eps
    f,df=pbdv((k0*k0-1)/2,np.sqrt(2)*(t-k0))
    norm=np.sqrt(simpson(f*f,x=t))
    f,df=f/norm,np.sqrt(2)*df/norm
    def ode(t,u,p):
        k,z=p
        h,dh=u[:2]
        return np.array([dh,((t-k)**2-mu)*h+z*h**3,h*h,(t-k)*h*h])
    def bc(u,v,p):
        return np.array([u[1],v[0],u[2],v[2]-1,u[3],v[3]])
    init=np.array([f,df,cumulative_simpson(f*f,x=t,initial=0),
                   cumulative_simpson((t-k0)*f*f,x=t,initial=0)])
    sol=solve_bvp(ode,bc,t,init,p=[k0+data["k_slope"]*eps,eps/data["I"]],
                  tol=2e-10,max_nodes=12000)
    assert sol.success,sol.message
    fine=np.linspace(0,end,3001)
    h,dh=sol.sol(fine)[:2]
    k,z=sol.p
    energy=-z*z*simpson(h**4,x=fine)/2
    direct=simpson(z*(dh**2+((fine-k)**2-mu)*h*h)+z*z*h**4/2,x=fine)
    assert abs(direct-energy)<2e-11
    return dict(epsilon=eps,k=k,amplitude_squared=z,surface_energy=energy,
                energy_integral_minus_virial=direct-energy,
                cubic_coefficient_from_energy=(-energy-data["A2"]*eps**2)/eps**3,
                residual_over_eps_four=(energy+data["A2"]*eps**2+data["A3"]*eps**3)/eps**4)


if __name__=="__main__":
    data,t,phi,df=spectrum(10,10001)
    check,_,_,_=spectrum(9,6001)
    runs=[nonlinear(eps,data,10) for eps in (.04,.02,.01,.005,.0025)]
    result={"normalization":"unit field, g=1, inward distance t in magnetic lengths",
            "coefficients":data,"grid_check_max":max(abs(data[k]-check[k]) for k in data),
            "nonlinear_collocation":runs}
    (ROOT/"edge-spectrum.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
