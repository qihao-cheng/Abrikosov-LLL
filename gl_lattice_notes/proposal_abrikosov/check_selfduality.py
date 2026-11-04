import numpy as np
for N in (5,6,7):
  rng=np.random.default_rng(N); u=rng.normal(size=N)+1j*rng.normal(size=N)
  w=np.exp(2j*np.pi/N); X=np.roll(np.eye(N),1,axis=0); Z=np.diag(w**np.arange(N))
  M=np.zeros((N,N))
  for a in range(N):
    for b in range(N):
      T=np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b); M[a,b]=abs(np.vdot(u,T@u))**2
  F=np.zeros((N,N),complex)
  for a2 in range(N):
    for b2 in range(N):
      F[a2,b2]=sum(M[a,b]*w**(a*b2-b*a2) for a in range(N) for b in range(N))/N
  print(N, np.abs(F-M).max(), M.sum()/abs(np.vdot(u,u))**2)
