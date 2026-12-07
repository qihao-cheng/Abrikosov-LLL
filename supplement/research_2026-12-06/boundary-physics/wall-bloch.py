"""Finite normal-width Bloch stability for the primitive open-cylinder wall."""
import argparse
import datetime
import hashlib
import importlib.util
import json
import platform
import socket
import time
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import eigh
from scipy.special import erfc, expit
from scipy.optimize import root


ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("wall_solver", ROOT / "wall-solver.py")
wall = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wall)


def gaussian(d, period):
    return np.exp(-np.pi / 2 * (d / period)**2)


def potential(centers, width):
    if width == 0:
        return wall.MU * erfc(np.sqrt(2*np.pi)*centers)
    if width < .2:
        raise ValueError("The fixed potential quadrature was chosen for w >= 0.2")
    h = .04
    offsets = h*np.arange(-88,89)
    weights = 2*wall.MU*h*np.sqrt(2)*np.exp(-2*np.pi*offsets**2)
    return expit(-(centers[:,None]+offsets)/width) @ weights


def pair_sum(run, labels):
    period = run["P"]
    cutoff = int(np.ceil(period * np.sqrt(2 * 78 / np.pi))) + 2
    d = np.arange(-cutoff, cutoff + 1)
    n = np.asarray(labels)[..., None]
    valid = (n + d) % 2 == 0
    j, k = (n + d) // 2, (n - d) // 2
    return np.sum(valid * gaussian(d, period) * wall.unpack(run, j) * wall.unpack(run, k), axis=-1)


def normal_matrix(run, ids, t):
    period = run["P"]
    cutoff = int(np.ceil(period * np.sqrt(2 * 78 / np.pi))) + 2
    n = np.arange(2 * min(ids) - cutoff, 2 * max(ids) + cutoff + 1)[:, None]
    k = n - ids
    linear = 2 * gaussian(ids + t - k, period) * wall.unpack(run, k)
    values = potential((ids+t+run["zeta"])/period, run["w"])
    return np.diag((values-wall.MU)/period) + linear.conj().T @ linear / (2 * period**2)


def hessian(run, width, t, cutoff_offset=0):
    period = run["P"]
    J = int(np.ceil(period * width)) + cutoff_offset
    if t == 0:
        jp = jm = np.arange(-J, J + 1)
    else:
        jp = np.arange(-J, J)
        jm = np.arange(1-J, J + 1)
    ap = normal_matrix(run, jp, t)
    am = normal_matrix(run, jm, -t)
    sums = jp[:, None] + jm
    ns = np.arange(sums.min(), sums.max()+1)
    cross = pair_sum(run, ns)[sums - ns[0]] * gaussian(jp[:, None] - jm + 2*t, period) / period**2
    matrix = np.block([[ap, cross], [cross.conj().T, am.conj()]])
    return matrix, jp, jm


def direct_check(run, t, rng):
    """Test generic and self-conjugate sectors against quartic supercell energies."""
    P, M = run["P"], 4
    width = run["width"]
    model = wall.Wall(P, M, width+1, run["w"])
    ids = model.ids
    c = np.zeros(len(ids), complex)
    ins = ids % M == 0
    c[ins] = np.sqrt(M)*wall.unpack(run, ids[ins]//M)
    H, jp, jm = hessian(run, min(width, 4.), t)
    x = rng.normal(size=len(jp))+1j*rng.normal(size=len(jp))
    x /= np.linalg.norm(x)
    q = int(round(M*t))
    pert = np.zeros_like(c)
    pert[M*jp+q-ids[0]] = np.sqrt(M)*x
    if t in (0., .5):
        # At the self-conjugate endpoints each physical orbital occurs once.
        y = x
        prediction_factor = 0.5
    else:
        y = rng.normal(size=len(jm))+1j*rng.normal(size=len(jm))
        y /= np.linalg.norm(y)
        pert[M*jm-q-ids[0]] = np.sqrt(M)*y
        prediction_factor = 1.
    v = np.r_[x, y.conj()]
    prediction = float(np.vdot(v, H@v).real * prediction_factor)
    def energy(a):
        z = c+a*pert
        return model.objective(np.r_[z.real,z.imag,run["zeta"]])[0]
    # Symmetric five-point formula is exact on quartics in exact arithmetic.
    h = .07
    observed = (-energy(2*h)+16*energy(h)-30*energy(0)+16*energy(-h)-energy(-2*h))/(24*h*h)
    assert abs(observed-prediction)<2.e-9, (t,observed,prediction)
    return dict(t=t,predicted=prediction,observed=observed,absolute_error=abs(observed-prediction))


def band_curvature_bound(run):
    """Schur norm bound for the second derivative of P H, all cutoffs and t."""
    period = run["P"]
    cmax = max(1, np.max(np.hypot(run["c_re"],run["c_im"])))
    a = np.pi/(2*period**2)
    S = 1+2*period
    m1 = 2*np.sqrt(a/np.e)
    m2 = (2+8/np.e)*a
    L = 2*cmax*S
    Q = cmax**2*S
    return float(8*np.pi*wall.MU/period**2 +
                 (L**2*(m2+m1**2)+4*Q*S*m2)/period)


def quartic_witness(P, H, jp, jm, v, t):
    """For generic t the integer, +2t and -2t second-order pair sums are distinct."""
    if any(np.isclose((k*t)%1,0.) for k in (1,2,3,4)):
        raise ValueError("Coincident or cubic-resonant pair channels")
    u,w=v[:len(jp)],v[len(jp):].conj()
    def channel_norm(ii,jj,aa,bb,shift):
        labels=ii[:,None]+jj
        terms=(aa[:,None]*bb)*gaussian(ii[:,None]-jj+shift,P)
        ix=(labels-labels.min()).ravel()
        accum=np.bincount(ix,terms.real.ravel())+1j*np.bincount(ix,terms.imag.ravel())
        return np.vdot(accum,accum).real
    b=(channel_norm(jp,jp,u,u,0)+channel_norm(jm,jm,w,w,0)
       +4*channel_norm(jp,jm,u,w,2*t))/(2*P**2)
    a=float(np.vdot(v,H@v).real)
    return dict(t=t,quadratic=a,quartic=float(b),amplitude=float(np.sqrt(-a/(2*b))),
                energy_change=float(-a*a/(4*b)))


def continuous_test(run, width, base_values):
    from fractions import Fraction
    from functools import lru_cache
    curvature = band_curvature_bound(run)
    P = run["P"]
    guard = 1e-10
    cache = {Fraction(t):row["lowest_three"][0] for t,row in base_values.items()}
    @lru_cache(maxsize=None)
    def at(t):
        if t in cache:
            return cache[t]
        H,_,_ = hessian(run,width,float(t))
        return float(P*eigh(H,eigvals_only=True,subset_by_index=[0,0],check_finite=False)[0])
    todo = [(Fraction(0),Fraction(1,2))]
    leaves = 0
    floor = np.inf
    failures = []
    while todo:
        a,b = todo.pop()
        lower = min(at(a),at(b)) - curvature*float(b-a)**2/8 - guard
        if lower>0:
            leaves+=1
            floor=min(floor,lower)
        elif b-a < Fraction(1,2**20) or min(at(a),at(b)) <= guard:
            failures.append([float(a),float(b),float(lower)])
        else:
            m=(a+b)/2
            todo.extend(((a,m),(m,b)))
    return dict(width=width,curvature_bound=curvature,
                numerical_guard=guard,distinct_evaluations=at.cache_info().misses,
                positive_intervals=leaves,minimum_interpolated_lower=float(floor),
                unresolved_intervals=failures)


def sweep(args):
    raw = args.data.read_bytes()
    runs = json.loads(raw)["runs"]
    use = {}
    for run in runs:
        if run["M"] != 1:
            continue
        if args.base_width is not None and run["width"] != args.base_width:
            continue
        key = (run["w"],run["angle"])
        if key not in use or run["width"] > use[key]["width"]:
            use[key] = run
    if not use:
        raise ValueError("The data contain no primitive-period states.")
    rng = np.random.default_rng(8675309)
    shifts = np.unique(np.r_[np.linspace(0,.5,args.intervals+1),.001,.0025,.005,.01])
    result = dict(host=socket.gethostname(),python=platform.python_version(),numpy=np.__version__,
                  scipy=scipy.__version__,seed=8675309,data_sha256=hashlib.sha256(raw).hexdigest(),
                  started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  normal_widths=args.widths,intervals=args.intervals,runs=[])
    start = time.monotonic()
    for key,run in sorted(use.items()):
        base = {k:run[k] for k in ("angle","P","w","width","energy","projected_grad_inf","zeta")}
        inputs = {k:run[k] for k in ("P","M","w","width","j0","zeta","c_re","c_im")}
        base["coefficient_sha256"] = hashlib.sha256(json.dumps(inputs,sort_keys=True).encode()).hexdigest()
        base["quartic_checks"] = [direct_check(run,t,rng) for t in (0.,.25,.5)]
        base["bands"] = []
        for width in args.widths:
            table = []
            for t in shifts:
                H, jp, jm = hessian(run,width,float(t))
                eig, vectors = eigh(H, subset_by_index=[0,2],check_finite=False)
                weights = np.abs(vectors[:,0])**2
                y = (np.r_[jp+t,jm-t]+run["zeta"])/run["P"]
                # Eigenvalues per norm of the perturbation per unit tangential length.
                row=dict(t=float(t),lowest_three=(run["P"]*eig).tolist(),
                         mass_within_two=float(weights[np.abs(y)<2].sum()),
                         mean_normal_position=float(weights@y))
                table.append(row)
            band = dict(perturb_width=width,values=table)
            if width in args.continuous_widths:
                band["continuous_test"] = continuous_test(run,width,{v["t"]:v for v in table})
            base["bands"].append(band)
            low = min(table,key=lambda v:v["lowest_three"][0])
            print(key,width,low,flush=True)
        result["runs"].append(base)
        result["elapsed_seconds"] = time.monotonic()-start
        args.output.write_text(json.dumps(result,indent=1)+"\n",encoding="utf8")


def refine_sharp_background(args):
    data=json.loads(args.data.read_bytes())["runs"]
    prior=next(r for r in data if r["angle"]==30 and r["w"]==0 and r["width"]==14 and r["M"]==1)
    P=prior["P"]
    start=time.monotonic()
    result=dict(host=socket.gethostname(),python=platform.python_version(),numpy=np.__version__,
                scipy=scipy.__version__,source_energy=prior["energy"],runs=[])
    for width in [14,22,30,38]:
        model=wall.Wall(P,1,width,0)
        ids=model.ids
        phase=wall.bulk(ids,1)
        guess=np.real(np.conj(phase)*wall.unpack(prior,ids))
        def state(z):
            c=z[:-1]*phase
            return np.r_[c.real,c.imag,z[-1]]
        def stationary(z):
            grad=model.objective(state(z))[1]
            complex_grad=grad[:len(ids)]+1j*grad[len(ids):-1]
            return np.r_[np.real(np.conj(phase)*complex_grad),grad[-1]]
        fit=root(stationary,np.r_[guess,prior["zeta"]],tol=1.e-11)
        z=state(fit.x)
        E,grad=model.objective(z)
        full_residual=float(np.max(np.abs(grad)))
        if full_residual>3.e-11 or not (0<z[-1]<1):
            raise RuntimeError((fit.message,E,full_residual))
        prior=dict(P=P,T=P,M=1,angle=30,w=0,width=width,energy=float(E),
                   j0=int(ids[0]),zeta=float(z[-1]),projected_grad_inf=full_residual,
                   c_re=z[:len(ids)].tolist(),c_im=z[len(ids):-1].tolist())
        bands=[]
        witnesses=[]
        for Y in [14,22,35,50,72]:
            rows=[]
            for t in [0,.001,.0025,.005,.01,.02,.03125,.05,.5]:
                H,jp,jm=hessian(prior,Y,t)
                vals,vec=eigh(H,subset_by_index=[0,0],check_finite=False)
                weight=abs(vec[:,0])**2
                centers=(np.r_[jp+t,jm-t]+z[-1])/P
                rows.append(dict(t=t,eigenvalue=float(P*vals[0]),mean_y=float(weight@centers),
                                 mass_within_two=float(weight[np.abs(centers)<2].sum())))
                if width==14 and Y==72 and t in (.01,.03125) and vals[0]<0:
                    witnesses.append(quartic_witness(P,H,jp,jm,vec[:,0],t))
            bands.append(dict(perturb_width=Y,values=rows))
        result["runs"].append(dict(background=prior,bands=bands,negative_trials=witnesses))
        print(width,E,full_residual,[min(z["eigenvalue"] for z in b["values"]) for b in bands],flush=True)
    result["elapsed_seconds"]=time.monotonic()-start
    args.output.write_text(json.dumps(result,indent=1)+"\n",encoding="utf8")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path,default=ROOT/"wall-data.json")
    parser.add_argument("--output",type=Path,default=ROOT/"wall-bloch.json")
    parser.add_argument("--widths",type=float,nargs="+",default=[7,13,22])
    parser.add_argument("--intervals",type=int,default=64)
    parser.add_argument("--base-width",type=float)
    parser.add_argument("--continuous-widths",type=float,nargs="*",default=[])
    parser.add_argument("--refine-sharp-30",action="store_true")
    arguments=parser.parse_args()
    if arguments.refine_sharp_30:
        refine_sharp_background(arguments)
    else:
        sweep(arguments)
