"""Finite disk moments in normalized complex monomials. Run from any directory."""
import argparse
import json
import math
import platform
import time
from pathlib import Path

import numba
import numpy as np
import scipy
from numba import njit
from scipy.optimize import minimize
from scipy.special import gammainc, gammaln
from threadpoolctl import threadpool_limits

OUT = Path(__file__).resolve().parent
THETA = 1.1595952669639284
SEED = 20261118


def degree(radius, margin):
    area = np.pi * radius**2
    return math.ceil(area + margin * np.sqrt(area) + margin)


class Disk:
    def __init__(self, radius, dim):
        self.area = np.pi * radius**2
        self.prob = gammainc(np.arange(dim) + 1, self.area)
        self.prob4 = gammainc(np.arange(2 * dim - 1) + 1, 2 * self.area)
        # The binomial weights are exponentially small off their diagonal.
        # Drop only entries smaller than 1e-22 *after* disk normalization.
        factorial = gammaln(1 + np.arange(2 * dim))
        starts, segments, offsets = [], [], [0]
        for s, prob in enumerate(self.prob4):
            j = np.arange(max(0, s + 1 - dim), min(dim - 1, s) + 1)
            logw = (factorial[s] - factorial[j] - factorial[s-j] -
                    (s + 1) * np.log(2) + np.log(prob) -
                    np.log(self.prob[j]) - np.log(self.prob[s-j])) / 2
            significant = np.flatnonzero(logw > np.log(1e-22))
            if len(significant):
                idx = slice(significant[0], significant[-1] + 1)
                segments.append(np.exp(logw[idx]))
                starts.append(j[idx][0])
            else:
                segments.append(np.empty(0))
                starts.append(0)
            offsets.append(offsets[-1] + len(segments[-1]))
        self.starts = np.array(starts)
        self.offsets = np.array(offsets)
        self.weights = np.concatenate(segments)

    def quartic(self, coeff):
        return quartic(coeff, self.weights, self.starts, self.offsets)

    def objective(self, vector):
        coeff = vector.view(np.complex128)
        q, grad = self.quartic(coeff)
        norm = np.vdot(coeff, coeff).real
        scale = self.area / norm**2
        return q * scale, (4 * scale * (grad - (q / norm) * coeff)).view(float)


@njit
def quartic(coeff, weights, starts, offsets):
    grad = np.zeros_like(coeff)
    value = 0.
    for s in range(len(starts)):
        term = 0.j
        for t in range(offsets[s], offsets[s+1]):
            j = starts[s] + t - offsets[s]
            term += weights[t] * coeff[j] * coeff[s-j]
        value += abs(term)**2
        for t in range(offsets[s], offsets[s+1]):
            j = starts[s] + t - offsets[s]
            grad[j] += weights[t] * term * coeff[s-j].conjugate()
    return value, grad


def triangular(z, shift):
    a = np.sqrt(2 / np.sqrt(3))
    w = z - shift
    x, y = w.real, w.imag
    center = np.rint(-a * y).astype(int)
    values = np.zeros_like(z, dtype=complex)
    for offset in range(-6, 7):
        k = center + offset
        values += np.exp(-np.pi * (y+k/a)**2 +
                         1j*np.pi*(0.5*(k % 2) + 2*k*x/a))
    return values * np.exp(1j*np.pi*(x*y + (z*shift.conjugate()).imag))


def taylor_state(dim, shift, meshfactor=3):
    # Read each frequency band on a radius close to its saddle point.
    angles = np.exp(2j*np.pi*np.arange(meshfactor*(dim+40))/(meshfactor*(dim+40)))
    coeff = np.zeros(dim, complex)
    start = 0
    while start < dim:
        end = min(dim, start+max(2, int(2*np.sqrt(start+1))))
        t = max(1., (start+end-1)/2)
        sample = triangular(np.sqrt(t/np.pi)*angles, shift)
        j = np.arange(start, end)
        scale = np.exp((t - j*np.log(t) + gammaln(j+1))/2)
        coeff[j] = np.fft.fft(sample)[j] / len(sample) * scale
        start = end
    return coeff


def core_statistics(disk, inner, coeff, ratio):
    norm = np.vdot(coeff, coeff).real
    q, _ = disk.quartic(coeff)
    # Changing the integration radius only changes the incomplete gamma factors.
    c = coeff * np.sqrt(inner.prob/disk.prob)
    core_norm = np.vdot(c, c).real
    core_q = inner.quartic(c)[0]
    amplitude2 = norm / q
    core_d = (amplitude2**2*core_q - 2*amplitude2*core_norm + inner.area)
    total_d = disk.area*(1-1/ratio)
    dtri = 1 - 1/THETA
    return dict(width=np.sqrt(disk.area/np.pi)-np.sqrt(inner.area/np.pi),
                mass_fraction=1-core_norm/norm, fourth_fraction=1-core_q/q,
                edge_discrepancy_density=(total_d-core_d)/(disk.area-inner.area),
                core_gain_per_disk_area=(dtri*inner.area-core_d)/disk.area,
                edge_gain_per_disk_area=(dtri*(disk.area-inner.area)-(total_d-core_d))/disk.area)


def direct_check(disk, coeff):
    # Polynomial-times-Gaussian on a Gauss-Legendre radial and uniform angle grid.
    t, w = np.polynomial.legendre.leggauss(96)
    t = (t+1)*disk.area/2
    w = w/2
    j = np.arange(len(coeff))
    angle_count = 2*len(j)+1
    vals = np.exp((-t[:,None] + np.log(t[:,None])*j - gammaln(j+1))/2) * coeff/np.sqrt(disk.prob)
    rho = abs(np.fft.ifft(vals, n=angle_count, axis=1)*angle_count)**2
    return np.dot(w,(rho**2).mean(axis=1))/np.dot(w,rho.mean(axis=1))**2


def checks():
    gen = np.random.default_rng(SEED)
    disk = Disk(2., 40)
    c = gen.standard_normal(40) + 1j*gen.standard_normal(40)
    c /= np.linalg.norm(c)
    v = gen.standard_normal(80)
    v /= np.linalg.norm(v)
    val, grad = disk.objective(c.view(float))
    step = 1e-6
    fd = (disk.objective(c.view(float)+step*v)[0] - disk.objective(c.view(float)-step*v)[0])/(2*step)
    mono = np.zeros(40,complex)
    mono[0] = 1
    return dict(gradient_abs=abs(fd - np.dot(grad,v)),
                quadrature_abs=abs(direct_check(disk,c)-val),
                constant_abs=abs(disk.objective(mono.view(float))[0] -
                                 disk.area*(1+np.exp(-disk.area))/(2*(-np.expm1(-disk.area)))),
                taylor_mesh_abs=float(np.max(abs(taylor_state(150, .18+.31j)-
                                                 taylor_state(150, .18+.31j,5)))))


def run(radius, margin, maxiter, starts):
    begin = time.perf_counter()
    dim = degree(radius, margin)+1
    disk = Disk(radius, dim)
    inner = Disk(radius-1., dim)
    rows = []
    best = np.inf
    for label in starts:
        shift = dict(triangle=.18+.31j, translated=.46+.12j, random=.0j)[label]
        rng = np.random.default_rng(SEED + int(radius*100) + int(10*margin))
        coeff = taylor_state(dim, shift)*np.sqrt(disk.prob)
        if label == "random":
            coeff = np.sqrt(disk.prob)*(rng.normal(size=dim)+1j*rng.normal(size=dim))
        coeff /= np.linalg.norm(coeff)
        initial = disk.objective(coeff.view(float))[0]
        start_edge = core_statistics(disk,inner,coeff,initial)
        fit = minimize(disk.objective, coeff.view(float), jac=True, method="L-BFGS-B",
                       options=dict(maxiter=maxiter, ftol=5e-15, gtol=3e-9, maxcor=12))
        c = fit.x.view(complex)
        c /= np.linalg.norm(c)
        val, grad = disk.objective(c.view(float))
        row = dict(start=label, initial=initial, beta=val, signed_gap=val-THETA,
                   niter=int(fit.nit), nfev=int(fit.nfev), reason=fit.message,
                   gradient_l2=float(np.linalg.norm(grad)),
                   initial_layer=start_edge, optimized_layer=core_statistics(disk,inner,c,val))
        if val < best:
            best = val
            np.save(OUT/f"best-R{radius:g}-m{margin:g}.npy",c)
        rows.append(row)
        print(radius,margin,label,round(initial,9),round(val,9),fit.nit,flush=True)
    record = dict(radius=radius, degree=dim-1, margin=margin, maxiter=maxiter, starts=rows,
                  seconds=time.perf_counter()-begin, versions=dict(python=platform.python_version(),
                  numpy=np.__version__,scipy=scipy.__version__,numba=numba.__version__),
                  seed=SEED, platform=platform.platform())
    (OUT/f"result-R{radius:g}-m{margin:g}.json").write_text(json.dumps(record,indent=2), encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--radii",type=float,nargs="+",required=True)
    p.add_argument("--margin",type=float,default=5.)
    p.add_argument("--maxiter",type=int,default=500)
    p.add_argument("--starts",nargs="+",default=["triangle","translated","random"])
    args = p.parse_args()
    with threadpool_limits(1):
        audit = checks()
        assert max(audit.values()) < 2e-7, audit
        (OUT/"checks.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
        for radius in args.radii:
            run(radius,args.margin,args.maxiter,args.starts)
