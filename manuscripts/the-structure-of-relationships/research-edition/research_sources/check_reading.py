#!/usr/bin/env python3
"""Finite checks for The Structure of Relationships.

Run with Python 3.9 or later, using only its standard library:

    python3 check_reading.py

The notes use the examples of the two plates (J), four sockets and six
stations (K), comparison profiles (H), the temporal register (F) and the
eighty slips (G). All finite inputs and the diagram conventions are here.

These are synthetic models. The checks concern what follows for the stated
cases. They do not test a human observer, establish a physical route from
correlation, or decide whether quality is physical relational organization.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import dist, isclose, sqrt


BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))


def total_variation(rows):
    """Distance between the record distributions conditional on sign 0 or 1.

    Each row is (sign, record). Repeated rows count as repeated observations.
    For a fair sign, optimal success probability is (1 + distance) / 2.
    """
    counts = [Counter(), Counter()]
    for sign, record in rows:
        counts[sign][record] += 1
    left, right = counts
    n, m = sum(left.values()), sum(right.values())
    assert n and m
    return sum(abs(Fraction(left[k], n) - Fraction(right[k], m))
               for k in left.keys() | right.keys()) / 2


def factors_through(record, answer):
    """Can one deterministic lookup give the answer from each attained record?"""
    assert len(record) == len(answer)
    lookup = {}
    for r, q in zip(record, answer):
        if r in lookup and lookup[r] != q:
            return False
        lookup[r] = q
    return True


def check_pin_reader():
    # Aligned sites only. Pins move through both plates wherever both have holes.
    plate_a, plate_b = {1, 3, 4}, {1, 3, 5}
    assert plate_a & plate_b == {1, 3}
    assert Fraction(len(plate_a & plate_b), len(plate_a | plate_b)) == Fraction(1, 2)
    equal = ({1, 3}, {1, 3})
    unequal = (plate_a, plate_b)
    hits = [frozenset(a & b) for a, b in (equal, unequal)]
    assert not factors_through(hits, [True, False])

    # Supply the independent constraint of exactly two holes on each plate.
    plates = [set(pair) for pair in combinations(range(1, 6), 2)]
    pairs = list(product(plates, repeat=2))
    assert all((len(a & b) == 2) == (a == b) for a, b in pairs)
    print(f"Pins: same two hits with equal or unequal plates. "
          f"With two holes each, checked all {len(pairs)} pairs.")


def check_geometry():
    # Use the complete incidence profiles of the three stipulated organizations.
    a, b, c = set("pq"), set("pqrs"), set("prs")
    assert a ^ b == set("rs") and a ^ c == set("qrs")
    assert (a ^ b) < (a ^ c)
    individual = lambda x, y: len(x ^ y)
    totals = lambda x, y: abs(len(x) - len(y))
    assert (individual(a, b), individual(a, c)) == (2, 3)
    assert (totals(a, b), totals(a, c)) == (2, 1)
    # Totals give a metric here because the three sizes are distinct.
    for distance in (individual, totals):
        for x, y, z in product((a, b, c), repeat=3):
            assert (distance(x, y) == 0) == (x == y)
            assert 0 <= distance(x, y) == distance(y, x)
            assert distance(x, z) <= distance(x, y) + distance(y, z)

    # Every positive additive weighting respects inclusion. Conversely, if
    # D is not a subset of E, giving weight 5 to any one member of D minus E
    # and 1 to the other sites makes D heavier than E. Check all 256 pairs.
    sites = "pqrs"
    subsets = [set(s) for k in range(5) for s in combinations(sites, k)]
    for d, e in product(subsets, repeat=2):
        favors_e = all(len(d) + 4 * (s in d) <= len(e) + 4 * (s in e)
                       for s in sites)
        assert favors_e == (d <= e)

    # The ring has six unit edges. Compare paths along edges and straight
    # chords of the regular hexagon. Every rotation and reflection preserves both.
    h = sqrt(3) / 2
    points = [(1, 0), (.5, h), (-.5, h), (-1, 0), (-.5, -h), (.5, -h)]
    path = lambda i, j: min((i - j) % 6, (j - i) % 6)
    chord = lambda i, j: dist(points[i], points[j])
    assert [path(0, j) for j in (1, 2, 3)] == [1, 2, 3]
    assert all(isclose(chord(0, j), value)
               for j, value in enumerate((0, 1, sqrt(3), 2)))
    for i, j, shift, direction in product(range(6), range(6), range(6), (-1, 1)):
        u, v = (shift + direction * i) % 6, (shift + direction * j) % 6
        assert path(i, j) == path(u, v)
        assert isclose(chord(i, j), chord(u, v))
    print("Geometry: differences (2, 3) and (2, 1). "
          "Ring paths (1, 2, 3) and chords (1, sqrt(3), 2).")


def partitions(n, prefix=()):
    """Record labels ordered by first appearance, one tuple per partition."""
    if len(prefix) == n:
        yield prefix
    else:
        for label in range(max(prefix, default=-1) + 2):
            yield from partitions(n, prefix + (label,))


def check_comparisons():
    # Six stipulated cases. Every case is paired with every reference of the
    # appropriate kind. A common reference, decoder and independent input
    # record are assumed. The labels are invented, with no perceptual data.
    hues = ("red", "blue", "green")
    shapes = ("triangle", "circle")
    cases = list(product(hues, shapes))
    hue = [tuple(int(color == ref) for ref in hues) for color, _ in cases]
    shape = [tuple(int(form == ref) for ref in shapes) for _, form in cases]
    joint = list(zip(hue, shape))
    assert hue == [(1, 0, 0)] * 2 + [(0, 1, 0)] * 2 + [(0, 0, 1)] * 2
    assert shape == [(1, 0), (0, 1)] * 3
    records = list(partitions(len(cases)))
    assert len(records) == 203
    for profile, minimum, count in ((hue, 3, 8), (shape, 2, 25), (joint, 6, 1)):
        valid = [r for r in records if factors_through(r, profile)]
        assert len(valid) == count
        assert min(len(set(r)) for r in valid) == len(set(profile)) == minimum
        # Decoding all components separately and decoding the whole tuple
        # agree for these unrestricted lookups on a complete comparison table.
        columns = list(zip(*profile))
        for r in records:
            assert factors_through(r, profile) == all(
                factors_through(r, col) for col in columns)

    # Equality on all four binary pairs requires both incoming records to
    # distinguish the alternatives. On just the diagonal, constants suffice.
    def exact_equality(f, g, pairs):
        return factors_through([(f[x], g[y]) for x, y in pairs],
                               [x == y for x, y in pairs])

    for f, g in product(PAIRS, repeat=2):
        assert exact_equality(f, g, PAIRS) == (f[0] != f[1] and g[0] != g[1])
        assert exact_equality(f, g, [(0, 0), (1, 1)])
    # A reader of the one-bit result obtains agreement without either value.
    answer = [x ^ y for x, y in PAIRS]
    assert factors_through(answer, [x == y for x, y in PAIRS])
    assert all(not factors_through(answer, col) for col in zip(*PAIRS))
    print("Profiles: minimum record sizes 3, 2, 6 across 203 partitions. "
          "Diagonal-only equality needs one state per route.")


def check_noisy_reading():
    rows = [(0, 0)] * 499 + [(0, 1)] + [(1, 1)] * 500
    distance = total_variation(rows)
    accuracy = Fraction(sum(x == y for x, y in rows), len(rows))
    assert distance == Fraction(998, 1000)
    assert accuracy == (1 + distance) / 2 == Fraction(999, 1000)
    support = set(rows)
    recodings = [(f, g) for f, g in product(PAIRS, repeat=2)
                 if all(f[x] == g[y] for x, y in support)]
    assert recodings == [((0, 0), (0, 0)), ((1, 1), (1, 1))]
    print("Noisy records: accuracy 99.9%, conditional distance 0.998, "
          "only constant exactly shared bits.")


def check_time_and_coordinates():
    # Two applications of the same controlled flip restore the input.
    for a, b in PAIRS:
        middle = b ^ a
        assert (middle ^ a) == b
        if b == 0:
            assert middle == a
    for a, b, clock in product(BITS, repeat=3):
        # Physical b is fixed. The joint coordinate v appears to record a.
        v = b ^ (clock * a)
        assert b ^ ((1 - clock) * a) == v ^ a
        assert b ^ (clock * (1 - a)) == v ^ clock

    triples = [(a, left, left ^ a) for a, left in PAIRS]
    families = [[t for t in triples if t[1] == 0],
                [t for t in triples if t[2] == 0], triples]
    ends = [(1,), (2,), (1, 2)]
    scores = [[total_variation((t[0], tuple(t[i] for i in positions))
                               for t in rows) for positions in ends]
              for rows in families]
    assert scores == [[0, 1, 1], [1, 0, 1], [0, 0, 1]]

    sections = []
    for u, v in PAIRS:
        left = v
        middle = left ^ u
        right = middle ^ v
        assert right == u
        sections.append(((u, v, u ^ v), (left, middle, right)))
    scores = [[total_variation((q[i], r[j]) for q, r in sections)
               for j in range(3)] for i in range(3)]
    assert scores == [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    assert all(sum(r[j] for _, r in sections) == 2 for j in range(3))
    print("Temporal sections: both score tables and the coordinate change verified.")


def check_reversible_counts():
    maps = histories = 0
    for n, m in ((2, 2), (2, 3), (3, 2)):
        states = list(product(range(n), range(m)))
        for output in permutations(states):
            forward = dict(zip(states, output))
            backward = dict(zip(output, states))
            counts = Counter((i, j) for (_, i), (_, j) in forward.items())
            for (_, i), (_, j) in forward.items():
                changed_forward = sum(forward[k, i][1] != j for k in range(n))
                changed_backward = sum(backward[k, j][1] != i for k in range(n))
                assert changed_forward == n - counts[i, j] == changed_backward
                histories += 1
            maps += 1
    assert (maps, histories) == (1464, 8736)
    print(f"Reversible devices: {maps:,} bijections, {histories:,} boundary states.")


def check_delayed_question():
    # Independent fair bits. After encoding, one uniform independent request
    # asks for the first bit, the second bit or whether the two differ.
    answers = [(x, y, x ^ y) for x, y in PAIRS]
    assert answers == [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    guesses = list(product(BITS, repeat=3))
    scores = Counter()
    for encode in product(BITS, repeat=4):
        for decode in product(guesses, repeat=2):
            score = sum(u == v for i, row in enumerate(answers)
                        for u, v in zip(row, decode[encode[i]]))
            scores[score] += 1
    assert sum(scores.values()) == 1024 and max(scores) == 9 and scores[9] == 8
    assert Fraction(max(scores), 12) == Fraction(3, 4)
    print("One retained bit: 8 of 1,024 deterministic codes attain 9/12 (75%).")


def check_controls():
    # Three fair signs suffice as a finite example of an unknown common sign.
    signs = (-1, 1)
    groups = {}
    for s, a, b, c in product(signs, repeat=4):
        x = (a, b, c)
        z = tuple(s * v for v in x)
        groups.setdefault(z, []).append(x)
        assert all((x[i] == x[j]) == (z[i] == z[j])
                   for i, j in combinations(range(3), 2))
        assert tuple(x[0] * z[0] * w for w in z) == x
    assert all(len(xs) == 2 and all(u == -v for u, v in zip(*xs))
               for xs in groups.values())
    assert not any(d == 1 - d for d in BITS)
    # These are hypothetical additive valuations of ordered levels.
    differences = [severe + none - 2 * moderate for none, moderate, severe
                   in ((0, 1, 3), (0, 1, Fraction(3, 2)))]
    assert differences == [1, Fraction(-1, 2)]
    print("Controls: common sign, opposite display and reversed additive rankings.")


# Twelve-site rule from Chapter 15 and Note G. The learner receives aligned
# outputs. The wiring is used only for simulation, validation and the final
# six-window control. Site indices below start at zero.
SITES = tuple(range(12))
WORDS = tuple(product(BITS, repeat=12))


def register(x):
    y = list(x)
    for j in range(1, 12, 2):
        y[j] = x[j] | (x[j - 1] & x[(j + 1) % 12])
    return tuple(y)


def rival(x):
    y = list(register(x))
    y[7] |= y[1] & y[3] & y[5]
    return tuple(y)


def restrictions(rows, scopes):
    return [(scope, {tuple(row[i] for i in scope) for row in rows})
            for scope in scopes]


def recombine(tables):
    """Every local pattern must have appeared in the corresponding columns."""
    checks = [(s, seen) for s, seen in tables if len(seen) < 2 ** len(s)]
    return {word for word in WORDS
            if all(tuple(word[i] for i in s) in seen for s, seen in checks)}


def infer_implications(triples):
    """Choose a direction for the exclusion of each missing two-ones pattern."""
    rules = []
    for scope, seen in triples:
        missing = set(product(BITS, repeat=3)) - seen
        if not missing:
            continue
        assert len(missing) == 1
        pattern = missing.pop()
        assert sum(pattern) == 2
        a, b = [j for j, v in zip(scope, pattern) if v]
        rules.append((a, b, scope[pattern.index(0)]))
    return rules


def least_extension(x, rules):
    """Extra choice: keep all written ones and add only forced ones."""
    y = list(x)
    while True:
        old = y.copy()
        for a, b, target in rules:
            y[target] |= y[a] & y[b]
        if y == old:
            return tuple(y)


def check_layouts():
    training = [x for x in WORDS if sum(x) in (0, 1, 2, 12)]
    held_out = [x for x in WORDS if sum(x) not in (0, 1, 2, 12)]
    pages = [register(x) for x in training]
    assert len(training) == len(set(pages)) == 80 and len(held_out) == 4016
    tables = {k: restrictions(pages, combinations(SITES, k)) for k in (2, 3, 4)}
    admitted = {k: recombine(scope_data) for k, scope_data in tables.items()}
    assert [len(tables[k]) for k in (2, 3, 4)] == [66, 220, 495]
    rules = infer_implications(tables[3])
    assert len(rules) == 6
    predictions = {x: least_extension(x, rules) for x in held_out}

    # Validate only after computing the predictions.
    truth = {x: register(x) for x in WORDS}
    image = set(truth.values())
    assert len(image) == 2041
    assert admitted == {2: set(WORDS), 3: image, 4: set(pages)}
    assert all(predictions[x] == truth[x] for x in held_out)
    multiplicities = Counter(truth.values())
    assert max(multiplicities.values()) == multiplicities[(1,) * 12] == 64
    assert all(rival(x) == truth[x] for x in training)
    assert sum(rival(x) != truth[x] for x in held_out) == 376

    seven = [(a, b, c, b) * 3 for a, b, c in product(BITS, repeat=3)
             if (a, b, c) != (1, 0, 1)]
    windows = [(j - 1, j, (j + 1) % 12) for j in range(1, 12, 2)]
    assert len(seven) == 7 and set(seven) <= image
    assert recombine(restrictions(seven, windows)) == image
    assert recombine(restrictions(seven, combinations(SITES, 3))) == set(seven)
    print("Layouts: pairs, triples and quadruples admit 4,096, 2,041 and 80 words.")
    print("Six rules: 4,016/4,016 held-out predictions. Rival differs on 376.")
    print("All occupied: 64 preimages. Seven layouts admit 2,041 or 7 words "
          "depending on the windows.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O or -OO so that assertions are checked.")
    check_pin_reader()
    check_geometry()
    check_comparisons()
    check_noisy_reading()
    check_time_and_coordinates()
    check_reversible_counts()
    check_delayed_question()
    check_controls()
    check_layouts()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
