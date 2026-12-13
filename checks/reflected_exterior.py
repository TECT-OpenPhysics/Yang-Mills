"""Finite algebra / geometry and hostile checks only. Prints JSON, no writes."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def shift(x, a, s=1):
    return tuple((v+s*(a == i)) % 16 for i, v in enumerate(x))


def plaquette(x, a, b):
    return frozenset(((x, a), (shift(x, a), b), (shift(x, b), a), (x, b)))


def incident(edge):
    x, a = edge
    return {plaquette(y, a, b) for b in range(4) if b != a
            for y in (x, shift(x, b, -1))}


def reflect(edge):
    (t, *x), a = edge
    return (((-t-(a == 0)) % 16, *x), a)  # temporal orientation reversed


def geometry():
    q = ((0,1,1,1), 2)
    zp = ((1,1,1,1), 1)
    zm = reflect(zp)
    assert zm == ((15,1,1,1), 1) and reflect(q) == q
    for t, a in product(range(16), range(4)):
        edge = ((t,1,1,1), a)
        assert reflect(reflect(edge)) == edge
    pp, pm, base = map(incident, (zp, zm, q))
    assert len(pp) == len(pm) == len(base) == 6
    assert {frozenset(map(reflect, p)) for p in pp} == pm
    assert pp.isdisjoint(pm) and base.isdisjoint(pp | pm)
    assert plaquette(zp[0], 1, 2) in pp and plaquette(zm[0], 1, 2) in pm
    for p in pp:
        for x, a in p:
            assert 0 <= x[0] <= (1 if a == 0 else 2)
    used = set()
    for x in product(range(0, 16, 2), repeat=3):
        for i in range(3):
            used.update([(x,i+1), (shift(x,i),i+1)])
    assert len(used) == 3072 and (zp[0][1:],1) not in used
    # Hostile controls: deleting a same-axis copy would hit the mark;
    # the reflected plaquette is visible after one deletion, not two.
    assert not incident((zp[0],2)).isdisjoint(base)
    assert zp not in plaquette(zm[0],1,2) and zm in plaquette(zm[0],1,2)
    return len(used)


def trim(v, mass, count, reverse=False):
    ans = F(0)
    for i in sorted(range(len(v)), key=v.__getitem__, reverse=reverse):
        take = min(count, mass[i])
        ans += take*v[i]
        count -= take
    assert count == 0
    return ans


def compositions(n):
    for a,b,c in combinations(range(n+3),3):
        yield a,b-a-1,c-b-1,n+2-c


def robust():
    # Independent exhaustive integer transport with 1/8 mass units.
    # Values include both endpoints, so all the trimmed bounds are attained.
    v = (F(-1), F(-2,7), F(1,3), F(1))
    rows = list(compositions(8))
    means = [sum(x*w for x,w in zip(v,r))/8 for r in rows]
    assert len(rows) == 165
    checks = 0
    for p, mu in zip(rows, means):
        candidates = [(sum(abs(x-y) for x,y in zip(p,q)),z)
                      for q,z in zip(rows,means)]
        for k in range(9):
            vals = [z for d,z in candidates if d <= 2*k]
            lo = mu - (k+trim(v,p,k,True))/8
            hi = mu + (k-trim(v,p,k))/8
            assert (min(vals),max(vals)) == (lo,hi)
            assert mu-F(k,4) <= lo <= mu <= hi <= mu+F(k,4)
            checks += 1
    return checks


def hostile():
    # Abstract exact quadrature: two distinct boundary weights, nonconstant
    # pin and centering, exchangeable reflected halves only in symmetric runs.
    rows = [(F(1,3), F(1,4), F(1,5), F(2,7)),
            (F(2,3), F(4,5), F(3,4), -F(1,9))]
    b = sum(w*pin for w,pin,_,_ in rows)
    vals = [F(-1), F(1)]
    def calc(t, rp, rm):
        out = {}
        for j,(w,pin,p,c) in enumerate(rows):
            def law(r):
                den = 1-p+p*r
                return [(1-t)*(1-p)+t*(1-p)/den, (1-t)*p+t*p*r/den]
            for i,k in product(range(2),repeat=2):
                out[j,i,k] = w*pin*law(rp)[i]*law(rm)[k]/b
            assert sum(m for (l,_,_),m in out.items() if l == j) == w*pin/b
        assert sum(out.values()) == 1
        return out
    def mean(row, side):
        return sum(m*(vals[key[side]]-rows[key[0]][3]) for key,m in row.items())
    def exterior(row):
        return {(j,k):sum(row[j,i,k] for i in range(2))
                for j,k in product(range(2),repeat=2)}
    ref = calc(F(0),1,1)
    mw = mean(ref,1)
    signs = []
    for r in (F(1,3),F(1),F(3)):
        for t in (F(1,16),F(1,2),F(1)):
            row = calc(t,r,r)
            assert all(m > 0 and m == row[j,k,i] for (j,i,k),m in row.items())
            assert mean(row,1) == mean(row,2)
            assert (exterior(row) == exterior(ref)) == (r == 1)
            # For each boundary and the combined form check the 2x2 Gram minors.
            assert all(row[j,0,0]*row[j,1,1] == row[j,0,1]**2 for j in range(2))
            mat = {(i,k):sum(row[j,i,k] for j in range(2))
                   for i,k in product(range(2),repeat=2)}
            assert mat[0,0]*mat[1,1] >= mat[0,1]**2
        signs.append(mean(row,1)-mw)
    assert signs[0] < 0 == signs[1] < signs[2]
    bad = calc(F(1),F(3),F(1))
    assert exterior(bad) == exterior(ref) and mean(bad,1) != mw
    assert mean(bad,2) == mw
    # With identical one-deletion exterior, the omitted odd term is essential.
    delta = sum(m*(vals[i]-vals[k]) for (j,i,k),m in bad.items())
    assert mean(bad,1)-mw == delta > 0
    return list(map(str,signs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(json.dumps(dict(used_spatial_links=geometry(), trimmed_extrema=robust(),
                          abstract_shifts=hostile(), actual_source_sign=None,
                          status="PASS"), sort_keys=True))
