"""Exhaust Note L's deterministic records and check Figure 96 with Python 3."""

import sys
from collections import Counter
import xml.etree.ElementTree as ET
from itertools import permutations, product
from pathlib import Path

settings = list(product((1, -1), repeat=3))
F = [(a * b, b * c) for a, b, c in settings]
G = [a * b * c for a, b, c in settings]
for (u, v), g, s in zip(F, G, settings):
    assert (v * g, u * v * g, u * g) == s
    assert F[settings.index((s[1], s[0], s[2]))] == (u, u * v)
assert len(set(F)) == 4 and len(set(zip(F, G))) == 8
assert set(zip(F, G)) == set(product(set(F), set(G)))
by_setting = dict(zip(settings, F))
assert [by_setting[s] for s in ((-1, -1, -1), (-1, 1, 1), (1, -1, 1), (1, 1, -1))] == [
    (1, 1),
    (-1, 1),
    (-1, -1),
    (1, -1),
]


def relabel(record):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in record)


def records(prefix=(0,)):
    if len(prefix) == 8:
        yield prefix
        return
    for label in range(max(prefix) + 2):
        yield from records(prefix + (label,))


def stable(reading, op):
    images = {}
    for key, position in zip(reading, op):
        value = reading[position]
        if images.setdefault(key, value) != value:
            return False
    return True


operations = {
    tuple(
        settings.index(tuple(s[p] * sign for p, sign in zip(perm, signs)))
        for s in settings
    )
    for perm in permutations(range(3))
    for signs in settings
}
assert len(operations) == 48
# Exchanging the outside settings carries each old agreement to the other lamp.
assert Counter(F) == {pair: 2 for pair in product((1, -1), repeat=2)}
assert all(by_setting[s[::-1]] == (v, u) for s, (u, v) in by_setting.items())
assert Counter(F[:-1]) == {(1, 1): 1, (1, -1): 2, (-1, 1): 2, (-1, -1): 2}

all_records = set(records())
assert len(all_records) == 4140
closed = {r for r in all_records if all(stable(r, o) for o in operations)}
extremes = {tuple(range(8)), (0,) * 8}
assert closed == extremes | {relabel(F), relabel(G)}
reset = [settings.index((1, b, c)) for a, b, c in settings]
assert {r for r in closed if stable(r, reset)} == extremes
# A predictor must distinguish any two states with different target answers
# now, and its own classes must close under each allowed operation.
C = [u for u, _ in F]
for target, required in [(C, 4), (G, 2), (list(zip(C, G)), 8)]:
    # A record determines the answer if appending it creates no new classes.
    predictors = [r for r in closed if len(set(zip(r, target))) == len(set(r))]
    assert min(len(set(r)) for r in predictors) == required
    assert min(len(set(r)) for r in predictors if stable(r, reset)) == 8
print("Minimum classes for C, G and (C, G): 4, 2, 8. With reset: 8, 8, 8.")
print("4,140 partitions under 48 operations. Only constant, F, G and full state close.")
print("After left reset is added only constant and full state close.")
# Setting a to +1 makes the next first lamp reveal b. Keep both earlier readings.
for i, (u, v) in enumerate(F):
    first_now, second_now = F[reset[i]]
    assert second_now == v
    assert (u * first_now, first_now, v * first_now) == settings[i]
    assert u * v * first_now == G[i]
    possibilities = [F[reset[j]][0] for j, pair in enumerate(F) if pair == (u, v)]
    assert set(possibilities) == {-1, 1}
print("Earlier pair plus first lamp after reset recover all eight original settings.")
if len(sys.argv) > 1:
    tree = ET.parse(Path(sys.argv[1]))
    groups = tree.findall(".//{*}g[@transform]")
    assert len(groups) == 4
    for group, pair in zip(groups, product((1, -1), repeat=2)):
        tags = [
            elem.get("{http://www.w3.org/1999/xlink}href")
            for elem in group.findall("{*}use")
        ]
        assert tags[:2] == ["#lit" if bit > 0 else "#dark" for bit in pair]
        for start, parity in ((2, 1), (5, -1)):
            state = tuple(
                {"#up": 1, "#down": -1}[switch] for switch in tags[start : start + 3]
            )
            assert state == settings[list(zip(F, G)).index((pair, parity))]
    print("Figure 96 matches all eight settings and all 24 lamp readings.")
