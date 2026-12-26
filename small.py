from fractions import Fraction as Q
from functools import lru_cache
@lru_cache(None)
def edge(a,b):return 2*b/(a+b)
@lru_cache(None)
def step(pref,a,b):
 return tuple(min(pref[j]*edge(x,y) for j,x in enumerate(a)) for y in b)
def fwd(B):
 p=(Q(1),Q(1))
 v=[]
 for a,b in zip(B,B[1:]):
    p=step(p,a,b)
    v.append(min(p))
 return v
q=(Q(1),Q(1))
def rec(B,depth=0):
 R=fwd(B[::-1])[::-1]
 L=fwd(B)
 if any(a+b>1 for a,b in zip(R,L)):return 1,depth
 if depth>=56:raise ArithmeticError(B,R,L)
 i=max(range(len(B)),key=lambda i:B[i][1]-B[i][0])
 l,r=B[i];c=(l+r)/2
 a,j=rec(B[:i]+((l,c),)+B[i+1:],depth+1)
 b,k=rec(B[:i]+((c,r),)+B[i+1:],depth+1)
 return a+b,max(j,k)
for n in range(2,8):
 print(n,rec((q,)+((Q(1,3),Q(1)),)*(n-1)+(q,)),flush=True)
x=(q,)+tuple((Q(334 if i%2 else 999,1000),)*2 for i in range(1,8))+(q,)
w=max(a+b for a,b in zip(fwd(x),fwd(x[::-1])[::-1]))
if w>=Q(97,100):raise ArithmeticError('incorrect example')
print('nine-particle necessary test maximum',float(w))
