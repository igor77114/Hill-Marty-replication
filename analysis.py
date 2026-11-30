import json, math, itertools
from model import sym, asym, dyn, best
FS=[.5,.9,.975,.99,.999]; NS=[16,64,256]
MODELS=(("symmetric",sym),("asymmetric",asym),("dynamic",dyn))
res={}
# T2 full grid at alpha=0.5
res["grid"]=[{"n":n,"f":f,"model":k,"S":best(fn,f,n)[0],"r":best(fn,f,n)[1]} for n in NS for f in FS for k,fn in MODELS]
# alpha sensitivity at n=256, f=.975 and f=.9
AL=[.3,.4,.5,.6,.7,.9]
res["alpha"]=[{"alpha":a,"f":f,"model":k,"S":best(fn,f,256,a)[0],"r":best(fn,f,256,a)[1]} for f in (.9,.975) for a in AL for k,fn in MODELS]
# non-core area sensitivity: n_eff = round(256*(1-u))
US=[0,.1,.2,.3,.4]
res["noncore"]=[{"u":u,"n_eff":round(256*(1-u)),"model":k,"S":best(fn,.975,round(256*(1-u)))[0],"r":best(fn,.975,round(256*(1-u)))[1]} for u in US for k,fn in MODELS]
# H2: same-r ranking check across grid, with alpha in (0,1]
viol=0; total=0; minmargin=1e9
for n in NS:
  for f in FS+[.2,.75,.95]:
    for a in [.1,.3,.5,.7,.9,1.0]:
      for r in range(1,n+1):
        s,a_,d=sym(f,n,r,a),asym(f,n,r,a),dyn(f,n,r,a); total+=1
        if not (s<=a_+1e-12 and a_<=d+1e-12): viol+=1
res["H2"]={"checked":total,"violations":viol}
# H2 for best-of-r maxima
mx=0
for n in NS:
  for f in FS:
    for a in AL:
      b=[best(fn,f,n,a)[0] for _,fn in MODELS]
      if not (b[0]<=b[1]+1e-9<=b[2]+2e-9): mx+=1
res["H2_best_violations"]=mx
# alpha>1 counterexample (non-physical)
res["alpha_gt1_example"]={"alpha":1.2,"n":64,"f":.9,"r":8,"sym":sym(.9,64,8,1.2),"asym":asym(.9,64,8,1.2)}
json.dump(res,open("results.json","w"),indent=1)
for k in ("alpha","noncore"):
    print(k)
    for row in res[k]: print({a:(round(b,2) if isinstance(b,float) else b) for a,b in row.items()})
print(res["H2"],res["H2_best_violations"],res["alpha_gt1_example"])
