"""Produce algebraic masses and round initial gaps for exact checking."""
from check import *
import sympy as s
import mpmath as mp
mp.mp.dps=100

def serialized(x):return list(map(str,x.coeffs())) or ['0']

def example(n):
    assert n%2==0 and n>=2
    theta=mp.pi/(n+3)
    c=2*mp.cos(theta)
    X=s.Symbol('X')
    p=P(list(map(int,reversed(s.Poly(s.minpoly(2*s.cos(s.pi/(n+3)),X),X).all_coeffs()))))
    l=Q(int(c*10**10),10**10);r=l+Q(1,10**10)
    K=Field(p,l,r)
    one=P([1])
    d=K.div(P([2,-1]),P([0,1]))
    A=d+2
    x=[-d,one]
    for i in range(1,n+1):
        x.append(K.div(d*(A+x[i]),d-x[i]))
    assert x[n]==-one and x[n+1]==d
    masses=[K.div(one,A+x[i]-x[i+1]) for i in range(1,n)]
    # Begin with contact 0 at time one and the second at time two.
    X=[mp.mpf(0),mp.mpf(1)]
    T=1
    B=1+2/c
    r0=mp.tan(theta)
    u=[(B+r0*mp.tan(i*mp.pi/2-(i+1)*theta/2))/2 for i in range(n+1)]
    g=0
    for j in range(1,n):
        dt=1 if j==1 else g/4
        X.append(X[-1]+u[j]*(T+dt-1))
        # T+dt-1 here is the flight time since the previous first contact.
        gap=g+(2*u[j]-B)*dt
        T=1+gap/(B-u[j+1])
        g=u[j]*(T-1)
    scale=10**22
    gaps=[[str(Q(int(mp.nint((b-a)*scale)),scale))] for a,b in zip(X,X[1:])]
    word=[0]+[i for j in range(1,n) for i in [j,j-1]]+[n-1]
    rec=dict(poly=serialized(p),bracket=[str(l),str(r)],middle=list(map(serialized,masses)),gaps=gaps,word=word)
    verify(rec,False)
    return rec

if __name__=='__main__':
    Path('examples.json').write_text(json.dumps([example(n) for n in [2,4,6,8,10,12,16,24]],indent=1)+'\n')
