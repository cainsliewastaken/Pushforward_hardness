import numpy as np, sys
sys.argv=sys.argv[:1]
from ce_check import *
from scipy import optimize as so
y=np.array([0,0,1,0,1,1.])
# CE1 limit a->inf, w->0: logit -> affine alpha*x+gamma (tanh linear part). best affine logistic fit:
f=lambda v: np.mean(np.logaddexp(0,v[0]*x6+v[1])-y*(v[0]*x6+v[1]))
r=so.minimize(f,[1,0],method='BFGS',options=dict(gtol=1e-12))
print("CE1: best affine logistic fit loss =", r.fun, " (minimiser reported 4.12998978e-01; infimum not attained)")
tn=Net('tanh',x6,[1.0],[1.0],b=[0.1])
for s in [1e1,1e2,1e3,1e4]:
    # step toward the limit: a'=s*?,  w'=alpha/s... use logit a' tanh(w' x + b') ~ a'(w'x+b') for small args
    al,ga=r.x; ap=s; wp=al/s; bp=ga/s
    d=np.array([ap-1.0, wp-1.0, bp-0.1]); print(f"   a'={s:g}: J={CE(tn,y).J(d)[0]:.10f}  r(p)={tn.r(d[1:])[0]:.4f}")
gn=Net('gelu',x6,[1.0],[1.0],b=[0.1]); ysep=np.array([0,0,0,1,1.,1])
obj=CE(gn,ysep,lam=1e-2)
hl,hh=-6*np.ones(2),6*np.ones(2); box=(np.r_[-12,hl],np.r_[12,hh])
m=gmin(obj,box,N=61,K=12)
print("CE5 minima:"); [print(f"   J={J:.12f} d={d}") for J,d in m[:3]]
lap=laplace(obj,[1e8,1e9,1e10,1e11],box,N=61)
for o in lap: print(f"   beta={o['beta']:.0e} dbar={o['d']} J(dbar)={obj.J(o['d'])[0]:.12f}")
y=np.array([0,0,1,0,1,1.]); obj=CE(tn,np.array([0,0,0,1,1,1.]),lam=1e-2)
hl,hh=tn.bbox(); box=(np.r_[-12,hl],np.r_[12,hh]); m=gmin(obj,box)
for N in [61,101]:
    lap=laplace(obj,[1e6,1e7,1e8],box,N=N); print(f"CE3 N={N}: dist at 1e6,1e7,1e8:",[f"{np.linalg.norm(o['d']-m[0][1]):.2e}" for o in lap])
