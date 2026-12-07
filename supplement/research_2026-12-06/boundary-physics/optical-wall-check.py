"""Independent real-space audit of saved LLL half-cylinder profiles."""
from pathlib import Path
import argparse
import json
import numpy as np
from scipy.special import expit
from scipy.optimize import root
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parent
THETA = 1.159595266963928


class Profile:
    def __init__(self, run):
        self.run = run
        self.P = float(run["P"])
        self.M = int(run["M"])
        self.T = self.M*self.P
        self.zeta = float(run["zeta"])
        self.w = float(run["w"])
        self.width = float(run["width"])
        self.Y = max(10, self.width+5, 36*self.w)
        begin = int(run["j0"])
        active = np.asarray(run["c_re"])+1j*np.asarray(run["c_im"])
        self.j = np.arange(begin,max(begin+len(active),int(np.ceil((self.Y+9)*self.T))+5))
        self.c = np.zeros(len(self.j),complex)
        self.c[:len(active)]=active
        keep=(self.j>=begin+len(active)) & (self.j%self.M==0)
        self.c[keep]=np.sqrt(self.M)*np.where((self.j[keep]//self.M)%2==0,1.,1j)
        self.k=(self.j+self.M*self.zeta)/self.T
        self.norm=2**.25/self.T**.5

    def fields_grid(self, y, nx):
        y=np.atleast_1d(y)
        coeff=self.norm*self.c*np.exp(-np.pi*(y[:,None]-self.k)**2)
        assert nx>2*(self.j[-1]-self.j[0])
        return np.fft.fft(coeff,n=nx,axis=1)

    def mean_density(self,y):
        return self.norm**2*np.sum(abs(self.c)**2*np.exp(-2*np.pi*(np.asarray(y)[...,None]-self.k)**2),axis=-1)

    def check(self, panelsize=.4):
        # Average the far spatial cutoff uniformly over a physical normal period.
        Y=self.Y
        ends=[min(-7.,self.k[0]-5),0.,Y,Y+1/self.P]
        z,w=leggauss(12)
        er=force=slope=0.
        nx=2**int(np.ceil(np.log2(2*len(self.j)+3)))
        for a,b in zip(ends[:-1],ends[1:]):
            grid=np.linspace(a,b,int(np.ceil((b-a)/panelsize))+1)
            y=((grid[:-1,None]+grid[1:,None])/2+np.diff(grid)[:,None]/2*z).ravel()
            weights=(np.diff(grid)[:,None]/2*w).ravel()
            for off in range(0,len(y),96):
                yy,ww=y[off:off+96],weights[off:off+96]
                dens=abs(self.fields_grid(yy,nx))**2
                m2=dens.mean(axis=1)
                m4=(dens**2).mean(axis=1)
                V=2*THETA*expit(-yy/self.w) if self.w>0 else 2*THETA*(yy<0)
                mask=np.clip(1-self.P*(yy-Y),0,1)
                er+=np.dot(ww*mask, .5*m4+(V-THETA)*m2+THETA/2*(yy>0))
                if self.w>0:
                    F=2*THETA/self.w*expit(-yy/self.w)*expit(yy/self.w)
                    force+=np.dot(ww,F*m2)
                    slope+=np.dot(ww,yy/self.w*F*m2)
        if self.w==0:
            force=2*THETA*self.mean_density(0.)
        return {"grand_energy_realspace":float(er),"grand_energy_solver":float(self.run["energy"]),
                "difference":float(er-self.run["energy"]),"normal_force":float(force),
                "pressure_error":float(force-THETA/2),"d_sigma_dw":float(slope) if self.w>0 else None,
                "density_at_turning_line":float(self.mean_density(0.))}

    def evaluate(self,x,y):
        return self.norm*np.sum(self.c*np.exp(-np.pi*(y-self.k)**2-2j*np.pi*self.k*x))

    def visible_zeros(self,lo=-.8,hi=3.5,threshold=.10):
        # Integer windings on a fine rectangular mesh give initial brackets;
        # subsequent root finding uses the complex field, not a density threshold.
        nx=max(31,int(20*self.T))
        xs=(np.arange(nx+1)+.173)*self.T/nx
        ys=np.arange(lo+.009,hi+.041,.039)
        zz=self.norm*(self.c*np.exp(-np.pi*(ys[:,None]-self.k)**2)) @ np.exp(-2j*np.pi*self.k[:,None]*xs)
        phase=lambda x:np.angle(x)
        turns=(phase(zz[:-1,1:]*zz[:-1,:-1].conj())+phase(zz[1:,1:]*zz[:-1,1:].conj())
               +phase(zz[1:,:-1]*zz[1:,1:].conj())+phase(zz[:-1,:-1]*zz[1:,:-1].conj()))/(2*np.pi)
        out=[]
        for iy,ix in np.argwhere(turns>.5):
            def fun(xy):
                val=self.evaluate(*xy)
                return (val.real,val.imag)
            rt=root(fun,[np.mean(xs[ix:ix+2]),np.mean(ys[iy:iy+2])],tol=1e-10)
            x,y=rt.x
            if abs(self.evaluate(x,y))>1e-8 or not lo<y<hi:
                continue
            md=float(self.mean_density(y))
            if md>=threshold and not any(abs(((x-v[0]+self.T/2)%self.T)-self.T/2)<1e-5 and abs(y-v[1])<1e-5 for v in out):
                out.append([float(x%self.T),float(y),md])
        return sorted(out,key=lambda r:(r[1],r[0]))


def main():
    opts=argparse.ArgumentParser()
    opts.add_argument("--input",default="wall-data.json")
    opts.add_argument("--output",default="wall-realspace.json")
    args=opts.parse_args()
    runs=json.loads((ROOT/args.input).read_text(encoding="utf-8"))["runs"]
    results=[]
    for i,row in enumerate(runs):
        field=Profile(row)
        item={"run_index":i,"P":field.P,"M":field.M,"width":field.width,"w":field.w,
              "zeta":field.zeta,**field.check()}
        item["visible_zeros"]=field.visible_zeros()
        results.append(item)
    (ROOT/args.output).write_text(json.dumps({"theta":THETA,"visibility_threshold":.1,"checks":results},indent=2)+"\n",encoding="utf-8")
    print("cases",len(results),"max energy mismatch",max(abs(r["difference"]) for r in results))


if __name__=="__main__":
    main()
