import numpy as np
rng=np.random.default_rng(0)
viol=0; viol_sA=0; n=200000; looseness=[]
for t in range(n):
    # concave quadratic+small cubic stays concave on band: f(x)=-(x-x0)^2*c + d
    c=rng.uniform(0.1,5); x0=rng.uniform(-2,2); d=rng.normal()
    a,b,cc=-1.0,0.0,1.0
    f=lambda x: -c*(x-x0)**2+d
    xs=np.linspace(a,cc,401); fmax=f(xs).max()
    U=max(f(b),2*f(b)-f(cc),2*f(b)-f(a))
    if U<fmax-1e-12: viol+=1
    looseness.append(U-fmax)
    # s_A clause: s_A = x0 + noise (independent set); rule uses max(three pts, f(sA clipped))
    sA=x0+rng.normal(0,0.5)
    if a<=sA<=cc: m=max(f(a),f(b),f(cc),f(sA))
    else: m=max(f(a),f(b),f(cc))
    if m<fmax-1e-9: viol_sA+=1
# monotone convex increasing: tent alone fails, endpoints cover
g=lambda x: np.exp(2*x)
U=max(g(0),2*g(0)-g(1),2*g(0)-g(-1)); print("convex-monotone: tent",U,"true max",g(1),"five-point max",max(U,g(-1),g(0),g(1)))
print("concave: tent violations",viol,"of",n,"; median looseness",np.median(looseness),"max",np.max(looseness))
print("s_A clause under-reads band max in",viol_sA,"of",n)
