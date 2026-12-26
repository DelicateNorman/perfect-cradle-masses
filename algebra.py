"""Check two-contact velocity and mass identities and both singular cases."""
import sympy as s
x,d=s.symbols('x d')
K=2+d
S=1+d
y=d*(K+x)/(d-x)
u=(K+x)/2
v=K-u
w=(K+y)/2
a=(x+d)/(x*(K-x))
b=(x-d)/(x*(K+x))
c=(y-d)/(y*(K+y))
def zero(f):
    if s.cancel(f)!=0:raise ArithmeticError('symbolic mismatch')
zero(a*v+b*u-1)
zero(a*v*v+b*u*u-1)
zero(1/b-K-x+y)
zero(b*(2*u-w)-c*w)
zero((v-(w-u))-(K-w))
zero(a*v+b*(w-u)-b*(K-w))
zero((1-a)*x*(K-x)+(x-d)*(x-1))
zero((K-1)**2-1-d*K)
zero(d*(K-d)/(2*d)-1)
zero(2-1/(1-1/(2+x))-x/(1+x))
print('pair invariants, collision updates and boundary identities verified')
