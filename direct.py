"""Independent event simulation using trigonometric masses and absolute positions."""
import mpmath as m
import json
from pathlib import Path
m.mp.dps=110

def need(b):
    if not b:raise ArithmeticError('numerical disagreement')
def number(s):
    u=s.split('/')
    if len(u)==2:return m.mpf(u[0])/int(u[1])
    return m.mpf(s)
def simulate(row,trace=False):
    n=len(row['gaps'])
    t=m.pi/(n+3)
    K=1+1/m.cos(t)
    def x(j):return m.tan(t)*m.tan(j*m.pi/2-(j+1)*t/2)
    w=[1/(K+x(i)-x(i+1)) for i in range(n+1)]
    c=2*m.cos(t)
    def value(a):return m.polyval(list(map(number,a[::-1])),c)
    need(abs(value(row['poly']))<m.mpf('1e-80'))
    need(max(abs(value(z)-b) for z,b in zip(row['middle'],w[1:-1]))<m.mpf('1e-80'))
    need(abs(min(w)-(c-1)/(c+1))<m.mpf('1e-80'))
    z=[m.mpf(0)]
    for a in row['gaps']:z.append(z[-1]+value(a))
    v=[m.mpf(1)]+[m.mpf(0)]*n
    T=m.mpf(0)
    times=[T];position=[list(z)];motion=[list(v)]
    word=[]
    for _ in range(2*n):
        dt,i=min(((z[i+1]-z[i])/(v[i]-v[i+1]),i) for i in range(n) if v[i]-v[i+1]>m.mpf('1e-80'))
        need(dt>m.mpf('1e-50'))
        z=[a+dt*b for a,b in zip(z,v)]
        T+=dt
        cm=(w[i]*v[i]+w[i+1]*v[i+1])/(w[i]+w[i+1])
        v[i]=2*cm-v[i]
        v[i+1]=2*cm-v[i+1]
        need(abs(m.fsum(a*b*b for a,b in zip(w,v))-1)<m.mpf('1e-80'))
        word.append(i)
        times.append(T);position.append(list(z));motion.append(list(v))
    need(word==row['word'])
    need(max(abs(a) for a in v[:-1])+abs(v[-1]-1)<m.mpf('1e-80'))
    if trace:return times,position,motion,w
    print(n+1,'particles, minimum mass',m.nstr(min(w),12),'last time',m.nstr(T,10))

if __name__=='__main__':
    for row in json.loads(Path('examples.json').read_text()):simulate(row)
