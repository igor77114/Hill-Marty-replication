import math
def perf(r,a=0.5): return r**a
def sym(f,n,r,a=0.5):  return 1/((1-f)/perf(r,a) + f*r/(perf(r,a)*n))
def asym(f,n,r,a=0.5): return 1/((1-f)/perf(r,a) + f/(perf(r,a)+n-r))
def dyn(f,n,r,a=0.5):  return 1/((1-f)/perf(r,a) + f/n)
def best(fn,f,n,a=0.5,integer=True):
    if integer: rs=range(1,n+1)
    else: rs=[1+i*(n-1)/20000 for i in range(20001)]
    return max(((fn(f,n,r,a),r) for r in rs))
if __name__=="__main__":
    print("sym n=16 f=.9", best(sym,.9,16))
    print("sym n=16 f=.9 cont", best(sym,.9,16,integer=False))
    print("sym n=256 f=.975", best(sym,.975,256), best(sym,.975,256,integer=False))
    print("asym n=256 f=.975", best(asym,.975,256), best(asym,.975,256,integer=False))
    print("asym n=1024 f=.975", best(asym,.975,1024))
    print("dyn n=256 f=.99", best(dyn,.99,256), " asym n=256 f=.99", best(asym,.99,256))
    print("n/r cores for sym n=256,f=.975, r=7.1:", 256/7.1)
