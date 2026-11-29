import numpy as np, sys
sys.argv=[sys.argv[0]]
from t49_check import *
import t49_check as T

def lap_nocont(net,Y,betas,lam=0.,box=None,N=301,thr=50.):
    out=[]
    for beta in betas:
        leaves=lap_box(net,Y,beta,lam,0.,np.array(box[0],float),np.array(box[1],float),N,thr)
        L=np.array([l['logZ'] for l in leaves]); Lm=L.max(); w=np.exp(L-Lm); Zs=w.sum(); w/=Zs
        d=np.concatenate([sum(a*l['a'] for a,l in zip(w,leaves)), sum(a*l['p'] for a,l in zip(w,leaves))])
        out.append((beta,d,-(Lm+np.log(Zs))/beta))
    return out

x5=np.array([-1,-.4,.1,.6,1.2]); noise=np.array([.02,-.01,.015,-.02,.01])
say("D' gelu on steep tanh targets, every beta from the full box (no continuation)")
net=Net('gelu',x5,[1.0],[1.0],b=[0.2]); Y=1.3*np.tanh(3*x5-.4)+noise
mins=global_min(net,Y,box=(-10*np.ones(2),10*np.ones(2)),K=16)
J0,d0=mins[0]; say(f"  minimiser J*={J0:.8e} d*={d0}")
for o in lap_nocont(net,Y,[1e4,1e6,1e7,1e8,1e9,1e10],box=(-6*np.ones(2),6*np.ones(2)),N=601,thr=200.):
    b,d,Jb=o; say(f"  beta={b:.0e} |dbar-d*|={np.linalg.norm(d-d0):.3e}  -logZ/beta-J*={Jb-J0:+.3e}  J(dbar)-J*={J_of_d(net,d,Y)-J0:+.3e}")
say("B tanh capped, finer grid N=801, polished minimiser")
net=Net('tanh',x5,[1.0],[1.0],b=[0.2]); Y=1.3*np.tanh(3*x5-.4)+noise
box=net.bbox(); m=global_min(net,Y,box=box,N=601,K=8); J0,d0=m[0]
# polish along the active edge: parametrise p on the line c_j.p = 1 of the active pair
j=np.argmax(np.abs(net.C@d0[1:])); c=net.C[j]*np.sign(net.C[j]@d0[1:]); t=np.array([-c[1],c[0]])/np.linalg.norm(c)
p0=c/np.dot(c,c)
f=lambda s: phi(net,(p0+s*t)[None],Y,0.,0.)[0][0]
r=so.minimize_scalar(f,bracket=(np.dot(d0[1:]-p0,t)-1e-2,np.dot(d0[1:]-p0,t)+1e-2),tol=1e-14)
pp=p0+r.x*t; Jp,ap=phi(net,pp[None],Y,0.,0.); dp=np.concatenate([ap[0]-net.a,pp])
say(f"  SLSQP d*={d0} J={J0:.10e};  edge-polished d*={dp} J={Jp[0]:.10e} r={net.r(pp)[0]:.12f}; shift {np.linalg.norm(dp-d0):.2e}")
for N in [301,801]:
    lp=laplace(net,Y,BETAS,box=box,N=N)
    say(f"  N={N}: |dbar-d*_polished| at beta=1e8,1e9,1e10: " + ", ".join(f"{np.linalg.norm(o['d']-dp):.2e}" for o in lp[-3:]))
