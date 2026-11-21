"""Replay jet cancellation and the signed remainder algebra, not Kirk's integral."""
from fractions import Fraction as Q
from itertools import product
import json


def mul(p, q):
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        for j, qj in enumerate(q):
            out[i+j] += pi * qj
    return out


def check_jets():
    for k in range(1, 16):
        # The two push curves agree at the origin; their difference is t*R(t).
        h_times_delta = mul([Q(0)] * (2*k) + [Q(17, 5)], [0, 2, -3, 7])
        assert all(t == 0 for t in h_times_delta[:2*k+1])
        assert h_times_delta[2*k+1] == Q(34, 5)


def check_contact():
    # Independent rational signed-moment check on an abstract conditional
    # row. This is arithmetic only; the note proves the SU(2) variance.
    states, probs = [Q(-4, 5), Q(1, 3), Q(3, 4)], [Q(1, 6), Q(1, 2), Q(1, 3)]
    expect = lambda tests: sum(p * f for p, f in zip(probs, tests))
    a = expect(states)
    K = [f-a for f in states]
    var = expect([k*k for k in K])
    for exterior, gain in product((Q(-2), Q(0), Q(8, 7)), (Q(1, 6), Q(1, 4))):
        test = [f-exterior for f in states]
        d0 = expect(test)
        d1 = Q(-13, 23)
        # Arbitrary placeholder time for the algebra, not a rational log(2).
        t = Q(3, 5)
        remainders = []
        for sign in (-1, 0, 1):
            weight = [1+sign*gain*k for k in K]
            assert min(weight) > 0 and expect(weight) == 1
            D = expect([w*f for w,f in zip(weight,test)]) - d0
            assert D == sign*gain*var
            remainders.append(D-d0-t*d1)
        assert remainders[0] < -d0-t*d1 == remainders[1] < remainders[2]


if __name__ == "__main__":
    check_jets()
    check_contact()
    print(json.dumps({"check":"PASS", "jet_orders_replayed":list(range(2,31,2)),
                      "signs_of_comparator_witnesses":["negative","zero","positive"],
                      "actual_kirk_remainder":None, "actual_wilson_mean":None}))
