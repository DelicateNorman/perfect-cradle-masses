"""Chronological perfect-transfer certificates in one ordered algebraic field."""
from flint import fmpq as Q,fmpq_poly as P,arb as R,ctx
from pathlib import Path
import sys,json

def need(ok):
    if not ok:raise ValueError('invalid or inconclusive record')

def rat(x):
    need(type(x) is str)
    return Q(x)

def poly(x):
    need(type(x) is list and x)
    return P([rat(y) for y in x])

def interval(p,z):
    v=R(0)
    for a in reversed(p.coeffs()):v=v*z+R(a)
    return v

class Field:
    def __init__(self,p,l,r,bits=400):
        need(type(bits) is int and bits>=160)
        ctx.prec=bits
        need(l<r and p.degree()>=1 and p(l)*p(r)<0)
        factors=p.factor()[1]
        need(len(factors)==1 and factors[0][1]==1)
        v=interval(p.derivative(),R(l).union(R(r)))
        need(v>0 or v<0)
        for i in range(bits-40):
            u=(l+r)/2
            if p(u)==0:
                l=r=u
                break
            if p(u)*p(l)<0:r=u
            else:l=u
        self.root=R(l).union(R(r))
        self.p=p

    def sign(self,x):
        x=x%self.p
        if not x:return 0
        w=interval(x,self.root)
        need(w>0 or w<0)
        return 1 if w>0 else -1

    def div(self,x,y):
        d,a,_=y.xgcd(self.p)
        need(d==1)
        return (x*a)%self.p

def verify(data,challenge=True,bits=400):
    need(type(data) is dict and set(data)=={'poly','bracket','middle','gaps','word'})
    need(type(data['bracket']) is list and len(data['bracket'])==2)
    K=Field(poly(data['poly']),*map(rat,data['bracket']),bits=bits)
    p=K.p
    pos=lambda x:K.sign(x)>0
    one=P([1]);zero=P()
    need(all(type(data[key]) is list for key in ['middle','gaps','word']))
    m=[one]+[poly(a)%p for a in data['middle']]+[one]
    n=len(m)-1
    need(n>=2)
    for a in m[1:-1]:
        need(pos(one-a) and pos(3*a-one if challenge else a))
    g=[poly(a)%p for a in data['gaps']]
    need(len(g)==n and all(pos(x) for x in g))
    v=[one]+[zero]*n
    visits=[0]*n
    for i in data['word']:
        need(type(i) is int and 0<=i<n and pos(g[i]))
        dv=v[i]-v[i+1]
        need(pos(dv))
        dt=K.div(g[i],dv)
        g=[(g[j]+dt*(v[j+1]-v[j]))%p for j in range(n)]
        need(not g[i] and all(pos(h) for j,h in enumerate(g) if j!=i))
        u=K.div(2*dv,m[i]+m[i+1])
        v[i],v[i+1]=((v[i]-u*m[i+1])%p,(v[i+1]+u*m[i])%p)
        visits[i]+=1
    need(v==[zero]*n+[one])
    return n,visits

if __name__=='__main__':
    if len(sys.argv)>1:
        print('strict counterexample',verify(json.loads(Path(sys.argv[1]).read_text()),bits=int(sys.argv[2]) if len(sys.argv)>2 else 400))
    else:
        for row in json.loads(Path('examples.json').read_text()):
            n,a=verify(row,False)
            need(a==[2]*n)
            print(n+1,'particles',len(row['word']),'collisions, exact transfer')
