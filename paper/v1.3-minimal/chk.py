import numpy as np
rng=np.random.default_rng(0); N=2_000_000
def qstate(n):
    v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); r=rng.uniform(.9,1,size=(n,1)); return v*r
def DB(r1,r2):
    tr=(1+(r1*r2).sum(1))/2; d1=(1-(r1**2).sum(1))/4; d2=(1-(r2**2).sum(1))/4
    F=tr+2*np.sqrt(np.clip(d1*d2,0,None)); return np.sqrt(np.clip(2-2*np.sqrt(np.clip(F,0,1)),0,None))
a,b=qstate(N),qstate(N)
for lam in (.05,.40):
    m=DB(a,b)-DB((1-lam)*a,(1-lam)*b); print("quantum lam",lam,"frac m>=0.02:",np.mean(m>=.02),"min m",m.min())
def cs(n):
    s=rng.uniform(.9,1,size=n)*rng.choice([-1,1],size=n); return s
def DH(s1,s2):
    p,q=(1+s1)/2,(1+s2)/2; bc=np.sqrt(p*q)+np.sqrt((1-p)*(1-q)); return np.sqrt(np.clip(2-2*bc,0,None))
s1,s2=cs(N),cs(N)
for lam in (.05,.40):
    k=1-lam; m=DH(s1,s2)-DH(k*s1,k*s2); print("classical lam",lam,"frac m>=0.02:",np.mean(m>=.02))
