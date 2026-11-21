"""Exact rational replay of the derivative algebra; not a Wilson quadrature."""
from fractions import Fraction as F
from itertools import combinations, product
import json
from random import Random


def prodjets(a, b):
    return (a[0]*b[0], a[1]*b[0]+a[0]*b[1],
            a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])


def normalize(a, z):
    f0 = a[0]/z[0]
    f1 = (a[1]-f0*z[1])/z[0]
    return f0, f1, (a[2]-2*f1*z[1]-f0*z[2])/z[0]


def add(jets):
    return tuple(sum(column) for column in zip(*jets))


def private_rows(rng, count):
    result = []
    for _ in range(count):
        w = tuple((F(rng.randint(1,6)), F(rng.randint(-5,5)), F(rng.randint(-7,7)))
                  for _ in range(2))
        result.append(w)
    return result


def test(rng):
    num, den, retained = [], [], []
    for _ in range(3):
        rows = private_rows(rng, 3)
        ext = (F(rng.randint(1,6)), F(rng.randint(-5,5)), F(rng.randint(-7,7)))
        marg = [add(row) for row in rows]
        weight = ext
        for total in marg:
            weight = prodjets(weight, total)
        probs, c, d = [], [], []
        for row, z in zip(rows, marg):
            p = [normalize(a, z) for a in row]
            probs.append([a[0] for a in p])
            c.append([a[1]/a[0] for a in p])
            d.append([a[2]/a[0] for a in p])
        ef, ef1, ef2 = F(0), F(0), F(0)
        loc = []
        for y in product(range(2), repeat=3):
            w, mass = ext, F(1)
            for p, i in enumerate(y):
                w = prodjets(w, rows[p][i])
                mass *= probs[p][i]
            g = tuple(F(rng.randint(-4,4)) for _ in range(3))
            num.append(prodjets(w, g))
            den.append(w)
            C = sum(c[p][i] for p,i in enumerate(y))
            D = sum(d[p][i] for p,i in enumerate(y)) + 2*sum(
                c[p][y[p]]*c[q][y[q]] for p,q in combinations(range(3),2))
            ef += mass*g[0]
            ef1 += mass*(g[1]+g[0]*C)
            ef2 += mass*(g[2]+2*g[1]*C+g[0]*D)
            loc.append((y,mass))
        retained.append((weight, ef, ef1, ef2, loc, c, d))
    z = add(den)
    direct = normalize(add(num), z)[2]
    Zs = z[1]/z[0]
    fbar = sum(w[0]*f/z[0] for w,f,*_ in retained)
    split = F(0)
    for w,f,f1,f2,loc,c,d in retained:
        s = w[1]/w[0] - Zs
        a = w[2]/w[0] - (w[1]/w[0])**2
        split += (w[0]/z[0])*(f2+2*f1*s+(f-fbar)*(a+s*s))
        terms = [lambda y,p=p: d[p][y[p]]+2*s*c[p][y[p]] for p in range(3)]
        terms += [lambda y,p=p,q=q: 2*c[p][y[p]]*c[q][y[q]]
                  for p,q in combinations(range(3),2)]
        for j,k in combinations(range(len(terms)),2):
            assert sum(m*terms[j](y)*terms[k](y) for y,m in loc) == 0
    assert direct == split


def label_countercheck(sign):
    vals = {tag: ([],[]) for tag in ("inner", "outer")}
    for a,b in product((-1,1), repeat=2):
        physical = (F(1,4), F(a+sign*b,4), F(2*sign*a*b,4))
        for tag, c in (("inner",a),("outer",-a)):
            labelled = prodjets(physical,(F(1,2),F(c,2),F(0)))
            vals[tag][0].append(labelled)
            vals[tag][1].append(tuple(a*b*v for v in labelled))
    di, do = (add(vals[t][1])[2] for t in ("inner","outer"))
    assert (di,do)==(2*sign,0)
    assert add(vals["inner"][0])==(F(1,2),0,1)
    assert add(vals["outer"][0])==(F(1,2),0,-1)
    return di+do


if __name__ == "__main__":
    rng = Random(43861)
    for _ in range(48):
        test(rng)
    assert [label_countercheck(s) for s in (-1,1)] == [-2,2]
    print(json.dumps({"check":"PASS","rational_hessian_comparisons":48,
                      "labelled_diagnostic_hessians":[-2,2],
                      "actual_Kirk_hessian":None,"actual_comparison_sign":None}))
