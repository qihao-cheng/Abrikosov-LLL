import numpy as np, time, sys, os
N=int(sys.argv[1]); iters=int(sys.argv[2]); seed=int(sys.argv[3])
fn=f'/tmp/sim/X_{N}_{seed}.npy'
if os.path.exists(fn): X=np.load(fn)
else:
    rng=np.random.default_rng(seed); X=rng.normal(size=(N,3)); X/=np.linalg.norm(X,axis=1,keepdims=True)
a=np.sqrt(4*np.pi/N); t=time.time()
for it in range(iters):
    D=X[:,None,:]-X[None,:,:]; r2=(D**2).sum(-1); np.fill_diagonal(r2,np.inf)
    F=(D/r2[:,:,None]).sum(1); F-=(F*X).sum(1,keepdims=True)*X
    fm=np.linalg.norm(F,axis=1)
    X=X+0.03*a*F/np.median(fm+1e-12)*0+ 0.03*a*F/ (fm.max()+1e-12)*3
    X/=np.linalg.norm(X,axis=1,keepdims=True)
    if it%1000==0: print(it, fm.max(), np.median(fm), time.time()-t, flush=True)
np.save(fn,X); print('saved', fm.max(), np.median(fm))
