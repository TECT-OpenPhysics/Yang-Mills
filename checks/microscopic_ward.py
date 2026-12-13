"""Exact checks for the microscopic spatial clover insertion (standard library)."""
from fractions import Fraction as F
from functools import reduce
from itertools import product, permutations
from math import comb, prod
import json


def mul(p, q):
    a,b,c,d = p
    e,f,g,h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def star(q):
    return (q[0], -q[1], -q[2], -q[3])


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def tube():
    # Each connector appears twice. The four quaternion basis elements
    # integrate homogeneous degree two exactly. All words follow the cycle.
    basis = list(dict.fromkeys(permutations((1,0,0,0))))
    e,i,j,k = basis
    u = (F(3,5),F(4,5),0,0)
    v = (F(1,2),)*4
    for a,b in [((e,)*4,(e,)*4), ((i,j,k,u),(v,i,j,u)),
                ((i,j,k,e),(e,)*4), ((i,j,v,u),(k,j,u,v))]:
        edge = [{(x,y):reduce(mul,(a[t],y,star(b[t]),star(x)))[0]
                 for x,y in product(basis,repeat=2)} for t in range(4)]
        z = sum(prod(edge[t][h[t],h[(t+1)%4]] for t in range(4))
                for h in product(basis,repeat=4))
        assert F(z,256) == F(reduce(mul,a)[0]*reduce(mul,b)[0],64)
    assert F(1,64)*F(1,4) == F(1,256)


def graph():
    # Every length-four simple cycle through the origin on the actual torus.
    steps = [(i,d) for i in range(3) for d in (-1,1)]
    loops = []
    for path in product(steps,repeat=4):
        sites = [(0,0,0)]
        for i,d in path:
            sites.append(tuple((v+d*(i==j))%16 for j,v in enumerate(sites[-1])))
        if sites[-1]==sites[0] and len(set(sites[:4]))==4:
            assert len(set(i for i,_ in path))==2
            assert all(path[k][0]==path[k+2][0] for k in (0,1))
            loops.append(path)
    assert len(loops)==24
    return len(loops)


def haar(j):
    if j%2:
        return F(0)
    return F(comb(j,j//2), (j//2+1)*2**j)


def pin(n,j):
    return sum(comb(n,k)*haar(k+j) for k in range(n+1))/2**n


def contact(n):
    # Different route from the note: differentiate the pin directly instead
    # of integrating by parts. Condition on the real coordinate of q.
    z = pin(n,0)
    r = pin(n,1)/z
    a = (4*pin(n,2)/z-1)/3
    assert r == F(n,n+3) and a == F(n*(n-1),(n+3)*(n+4))
    t00 = (1-a**3)/8
    trace = (1+r**6)/2
    radial = F(n,2)*(pin(n-1,1)-pin(n-1,3))/z
    direct = radial*(t00-(trace-t00)/3)
    coeff = direct/256
    assert coeff == -a*(a**3+r**6)/512
    assert (coeff < 0) == (n >= 2)
    return coeff


def fifth():
    # Twice the 24-cell nodes, exact through degree 4 on S^3.
    nodes = [tuple(s*2*int(j==i) for j in range(4))
             for i in range(4) for s in (-1,1)] + list(product((-1,1),repeat=4))
    for i,j,k,l in product(range(4),repeat=4):
        total = sum(x[i]*x[j]*x[k]*x[l] for x in nodes)
        assert total == 16*((i==j and k==l)+(i==k and j==l)+(i==l and j==k))
    # n=1: three-link staple densities 1 +/- 4 r^3 H.A, r=1/4.
    # Integrate the q derivative, the terminal trace at the base and
    # each of the four spatial base action staples, before simplification.
    raw = [0]*4
    for q,a,d in product(nodes,repeat=3):
        weight = (32+a[1])*(32-d[1])
        aq,dq = dot(a,q),dot(d,q)
        xb = 4*(a[0]-d[0])-(aq-dq)*q[0]
        for j,s in enumerate((32*aq,32*dq,q[0],q[0])):
            raw[j] += weight*xb*aq*s
    terms = [F(t,24**3*32**2*16*4*128) for t in raw]
    assert terms == [0,0,-F(1,48*4**9),-F(1,48*4**9)]
    value = sum(terms)/256
    assert value == -F(1,1610612736)
    return value


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    tube()
    cases = list(range(1,33))+[64,101]
    coeffs = {n:contact(n) for n in cases}
    print(json.dumps(dict(status="PASS", oriented_cycles=graph(),
                          pin_orders=len(cases), fourth_n2=str(coeffs[2]),
                          fifth_n1=str(fifth()), finite_source_sign=None),
                     sort_keys=True))
