"""Exhaust the finite S3 involution and projection witness; no third-party inputs."""
from itertools import combinations, permutations, product
import json

G = tuple(permutations(range(3)))


def compose(a, b):
    return tuple(a[j] for j in b)


def inverse(a):
    return tuple(a.index(i) for i in range(3))


def character(a):
    return sum(i == j for i, j in enumerate(a)) - 1


def commutator(a, b):
    return compose(compose(a, b), inverse(compose(b, a)))


def features(u):
    return tuple(character(a) for a in u) + tuple(
        character(commutator(u[i], u[j])) for i, j in combinations(range(4), 2)
    )


def witness(u):
    a, b, _, _ = u
    return character(compose(a, b)) - character(compose(inverse(a), b))


if __name__ == "__main__":
    nonzero = 0
    for u in product(G, repeat=4):
        inverted = (inverse(u[0]), *u[1:])
        assert features(u) == features(inverted)  # sign features also depend only on class
        assert witness(u) == -witness(inverted)
        for g in G:
            conjugated = tuple(compose(compose(g, a), inverse(g)) for a in u)
            assert witness(u) == witness(conjugated)
        nonzero += witness(u) != 0
    assert nonzero == 144
    print(json.dumps({"check": "PASS", "configurations": 6**4,
                      "nonzero_witness_configurations": nonzero,
                      "scope": "one-site S3 only"}))
