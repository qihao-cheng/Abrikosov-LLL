import numpy as np, time, sys
N=int(sys.argv[1]); iters=int(sys.argv[2]); seed=int(sys.argv[3]); h=float(sys.argv[4])
fn=f'/tmp/sim/X_{N}_{seed}.npy'; X=np.load(fn); a=np.sqrt(4*np.pi/N)
for it in range(iters):
    D=X[:,None,:]-X[None,:,:]; r2=(D**2).sum(-1); np.fill_diagonal(r2,np.inf)
    F=(D/r2[:,:,None]).sum(1); F-=(F*X).sum(1,keepdims=True)*X
    dx=h*a*a*F; n=np.linalg.norm(dx,axis=1,keepdims=True); dx*=np.minimum(1,0.1*a/(n+1e-15))
    X=X+dx; X/=np.linalg.norm(X,axis=1,keepdims=True)
fm=np.linalg.norm(F,axis=1); np.save(fn,X); print('max',fm.max(),'med',np.median(fm))
