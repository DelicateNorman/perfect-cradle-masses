import numpy as np
from scipy.optimize import root
def walk(z):
    masses=[1,*z,*z[-2::-1],1]
    n=len(masses)-1
    stack=[([1]+[0]*n,())]
    while stack:
        v,w=stack.pop()
        if n<=len(w)<=2*n+2 and max(w)>=n//2:yield w
        if len(w)==2*n+2:continue
        for i in range(n):
            dv=v[i]-v[i+1]
            if dv<=1.e-8 or (w and i+1<w[-1]):continue
            u=v.copy()
            u[i]-=2*masses[i+1]*dv/(masses[i]+masses[i+1])
            u[i+1]+=2*masses[i]*dv/(masses[i]+masses[i+1])
            stack.append((u,w+(i,)))

def f(z,w,test=False):
    M=[1,*z,*z[-2::-1],1]
    v=[1]+[0]*(len(M)-1)
    for i in w:
        dv=v[i]-v[i+1]
        if test and dv<1e-8:return False
        v[i]-=2*M[i+1]*dv/(M[i]+M[i+1])
        v[i+1]+=2*M[i]*dv/(M[i]+M[i+1])
    return True if test else [v[i]-v[-i-1] for i in range(len(z))]

def main():
    rng=np.random.default_rng(73)
    for d in [2,3,4]:
        best=0
        seen=set()
        starts=list(rng.uniform(.3,.99,(20,d)))
        starts.extend(rng.uniform(.35,.48,(10,d))*(1+np.arange(d)%2*.7))
        for z in starts:
            for w in walk(z):
                if w in seen:continue
                seen.add(w)
                r=root(f,z,args=(w,),tol=1e-10)
                if r.success and min(r.x)>best and max(r.x)<.999999 and np.linalg.norm(r.fun)<1e-9 and f(r.x,w,True):
                    print(d,len(seen),w,r.x,flush=True);best=min(r.x)
        print(d,len(seen),'largest observed minimum',best,flush=True)
if __name__=='__main__':main()
