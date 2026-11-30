import json
from openpyxl import load_workbook
from model import sym, asym, dyn, best
FN={"sym":sym,"asym":asym,"dyn":dyn}
wb=load_workbook("hill_marty_model.xlsx",data_only=True)
wf=load_workbook("hill_marty_model.xlsx",data_only=False)
sw=wb["Sweep"]; d=json.load(open("scen.json")); bad=0
for j,s in enumerate(d["scen"]):
    col=2+j
    n=sw.cell(4,col).value; f=sw.cell(5,col).value; a=sw.cell(6,col).value
    S,r=best(FN[s["m"]],f,int(n),a)
    xs,xr=sw.cell(7,col).value, sw.cell(8,col).value
    if abs(xs-S)>1e-9 or abs(xr-r)>0: bad+=1; print("MISMATCH",s,xs,xr,S,r)
print("scenarios checked:",len(d["scen"]),"mismatches:",bad)
rp=wb["Replication"]
for row in rp.iter_rows(min_row=2,max_row=13,values_only=True):
    print([ (round(x,3) if isinstance(x,float) else x) for x in row[:12]])
ex=wb["Explorer"]
print("Explorer best:",[[ex.cell(r,c).value for c in (4,5,6)] for r in (3,4,5)])
print("formula kept:", wf["Sweep"]["B10"].value[:60])
# error scan
errs=0
for ws in wb:
    for row in ws.iter_rows(values_only=True):
        for v in row:
            if isinstance(v,str) and v.startswith("#"): errs+=1
print("error cells:",errs)
