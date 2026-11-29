import torch, yardstick_seq as ys, series
torch.manual_seed(0)
p = {k: v.double() for k, v in ys.init(5).items()}; u = {k: 0.01*torch.randn_like(v) for k,v in p.items()}
x = torch.randint(0, ys.V, (4, ys.T), device=ys.DEV)
zs, r = series.taylor(p, u, x, 8)
print("rate", r, "radius", 1/r)
for e in (0.1/r, 0.5/r, 0.9/r):
    tr = ys.fwd({k: p[k]+e*u[k] for k in p}, x)
    print("eta=%.3g " % e + " ".join("o%d %.1e" % (kk, float((sum(e**j*zs[j] for j in range(kk+1))-tr).abs().max())) for kk in (1,2,4,6,8)))
