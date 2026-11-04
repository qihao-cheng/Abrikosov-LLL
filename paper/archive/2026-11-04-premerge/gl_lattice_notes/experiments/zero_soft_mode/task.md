# Phase-family zero displacement numerical check

Requested by the parent research task on 2026-11-04. Only this directory is modified.

With a=sqrt(2/sqrt(3)), tau=exp(i*pi/3), z0=a(1+tau)/2,
F0(z)=exp(pi*z^2/2)*theta3(pi*z/a,exp(i*pi*tau)), h=-a*tau/m,
eta=1/sqrt(2), phi(theta)=eta*cos(2*pi*theta), evaluate

F(theta,m;z)=sum_b i^b J_b(eta) exp(2*pi*i*b*theta)
  exp(pi*z*conj(b*h)-pi*abs(b*h)^2/2)*F0(z-b*h).

Locate the zero near z0 for m=8,16,32,64 and theta=0,1/4,1/2,3/4.
Test shift=h*phi'(theta)/(2*pi)+O(m^-2), not a global matching theorem.

Execution profile: reproducible; evidence: numerical-evidence only.
Primary mpmath run: 40 decimal digits, b=-20..20, root tolerance 1e-30.
Selected validation: 60 digits, b=-20..20 versus b=-30..30; direct theta
series compared with mpmath.jtheta; magnetic translation invariants and residuals.

Structure precheck: differentiating exp(i*phi(theta)) gives
sum_b b*i^b*J_b(eta)*exp(2*pi*i*b*theta)=phi'(theta)/(2*pi)*exp(i*phi(theta)),
which predicts the stated sign at a simple zero. No large-flux matrix is needed.

Feasibility: 16 primary roots, each using 41 Bessel-weighted theta terms,
plus 8 selected validation roots with 41/61 terms. Expected tens of seconds,
well below 100 MB memory and 1 MB output. No time-driven cancellation planned.

Backend route: high-precision-exploration and Python-native reproducible artifact.
The current tool list has no Wolfram evaluator; live backend inventory finds no
local Mathematica or native Sage. Anaconda Python 3.12.7 + mpmath 1.3.0 imports
and a Bessel operation succeeded. Primary: that interpreter. Concrete fallback
if theta evaluation is problematic: explicit rapidly convergent theta Fourier
series in the same live-verified mpmath environment. No certificate is requested.

Deliver code, JSON, concise README, and validated computation-record.json.
