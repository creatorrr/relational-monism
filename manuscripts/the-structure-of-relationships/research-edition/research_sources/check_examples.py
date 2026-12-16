"""Independent finite checks of the ideal examples in Chapters 20, 26, 31 and 34 and Notes A and J. Python 3 standard library."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

# Chapter 26 and Note A. The other 93 fair signs are independent of both deals.
def deal(triple):
    return [row + (prod(row[i] for i in triple),) for row in product((-1, 1), repeat=6)]


def marginal(rows, positions):
    return Counter(tuple(row[i] for i in positions) for row in rows)


first, second = (0, 1, 2), (3, 4, 5)
left, right = deal(first), deal(second)
for places in combinations(range(7), 3):
    assert marginal(left, places) == marginal(right, places)
for rows, key in [(left, first), (right, second)]:
    for places in combinations(range(6), 3):
        table = marginal(rows, places + (6,))
        wins = sum(max(table[x + (y,)] for y in (-1, 1)) for x in product((-1, 1), repeat=3))
        assert Q(wins, len(rows)) == (1 if places == key else Q(1, 2))
print("Equal marginals through order three. One winning triple per deal, all others score 1/2.")


# Chapter 34. The interlock rules out the all-down setting.
cases = list(product((-1, 1), repeat=3))


def classify(ss):
    groups = defaultdict(Counter)
    for a, b, c in ss:
        groups[a * b, b * c][a * b * c] += 1
    return groups


g = classify(cases[1:])
assert g[1, 1] == {1: 1}
assert all(counts == {-1: 1, 1: 1} for v, counts in g.items() if v != (1, 1))
assert sum(max(counts.values()) for counts in g.values()) == 4
assert sum(sum(counts.values()) for counts in g.values() if len(counts) == 1) == 1
assert all(
    (len(g[a * b, b * c]) == 1) == (a * b == b * c == 1) for a, b, c in cases[1:]
)
assert all(len(x) == 2 for x in classify(cases).values())
print(
    "Seven settings. Forced answer 4/7, certainty about value 1/7, whether settled 7/7. Remove stop and no pair certifies a value."
)
# Chapter 20. Loose sides and replay tapes are independent fair bits.
# Read both devices before updating either one.
for mutual, want in [
    (False, [128, 256, 128, 256, 128]),
    (True, [256, 128, 192, 128, 128]),
]:
    for replace in [False, True]:
        rows = []
        for bits in product([0, 1], repeat=8):
            ok = [True, True]
            results = []
            for k in (0, 1):
                loose = bits[2 * k : 2 * k + 2]
                tape = bits[4 + 2 * k : 6 + 2 * k]
                updated = ok.copy()
                for j in (0, 1):
                    target = j ^ mutual
                    live = ok[j] and not (replace and k == j == 0)
                    pulse = loose[target] if live else tape[j]
                    updated[target] &= pulse == loose[target]
                ok = updated
                results.extend(ok)
            rows.append((*results, all(results)))
        counts = list(map(sum, zip(*rows)))
        assert counts == (want if replace else [256] * 5), counts
        print(
            "Mutual" if mutual else "Self",
            "replay" if replace else "live",
            [str(Q(k, 256)) for k in counts],
        )


# Note J. Use rational arithmetic to test exact cancellation at the reference.
def plus(a, b):
    return tuple(i + j for i, j in zip(a, b))


def scale(x, a):
    return tuple(i * x for i in a)


def norm(a):
    return scale(Q(1, sum(a)), a)


def D(a):
    return plus(a, scale(-sum(a), p0))


def axis(a):
    return all(i == 0 for i in D(a))


def ray(a):
    d = D(a)
    if not any(d):
        return None
    return scale(Q(1, abs(next(x for x in d if x))), d)


for n in (2, 3, 4):
    e = tuple(range(1, n + 1))
    p0 = norm(e)
    domain = list(product(range(1, 5), repeat=n))
    pset = set(map(norm, domain))
    for x in domain:
        for a, c in product((Q(1, 3), Q(2)), (0, Q(1, 2), Q(3))):
            assert ray(x) == ray(plus(scale(a, x), scale(c, e)))
    eps = Q(1, 2 * sum(e))
    for p in pset:
        r = plus(scale(1 + eps, p0), scale(-eps, p))
        assert min(r) > 0 and sum(r) == 1
        assert all(axis(plus(scale(eps, u), r)) == (p == u) for u in pset)
    for x in domain:
        z = plus(scale(5, e), scale(-1, x))
        assert min(z) > 0
        assert all(axis(plus(y, z)) == (D(x) == D(y)) for y in domain)
    print(
        n,
        "channels.",
        len(domain),
        "positive vectors and",
        len(pset),
        "normalized points. Every predicted separation checked.",
    )
p0 = (Q(1, 3),) * 3
assert D((3, 2, 1)) == D((4, 3, 2))
assert norm((3, 2, 1)) != norm((4, 3, 2))
for q in [(3, 2, 1), (4, 3, 2)]:
    assert axis(plus(q, (1, 2, 3)))
print("Different total catches, equal projected displacement, same cancellation.")
