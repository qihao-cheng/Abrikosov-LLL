import numpy as np, sys
import matplotlib.tri as mtri
def degrees(X):
    N=len(X); deg=np.zeros(N,int); nbr=[set() for _ in range(N)]
    for sgn in (1,-1):
        z=sgn*X[:,2]; P=np.c_[X[:,0],sgn*X[:,1]]/(1-z)[:,None]
        T=mtri.Triangulation(P[:,0],P[:,1]).triangles
        use = z< 0  # far from projection pole
        for tri in T:
            for i in range(3):
                for j in range(3):
                    if i!=j and use[tri[i]]: nbr[tri[i]].add(tri[j])
    return np.array([len(s) for s in nbr]), nbr
if __name__=='__main__':
    X=np.load(sys.argv[1]); d,_=degrees(X)
    u,c=np.unique(d,return_counts=True); print(dict(zip(u,c)), 'charge', (6-d).sum())
