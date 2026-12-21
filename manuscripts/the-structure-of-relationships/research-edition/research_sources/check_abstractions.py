"""Reproduce the small examples in Chapters 30–31, Notes H, J, L and the apple test."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from statistics import pvariance

import numpy as np


def scores(record, answers):
    """Best lookup for a uniform draw of one row, with binary answers."""
    groups = defaultdict(list)
    for label, answer in zip(record, answers, strict=True):
        groups[label].append(answer)
    forecasts = []
    correct = 0
    for group in groups.values():
        yes, size = sum(group), len(group)
        forecasts.extend([Fraction(yes, size)] * size)
        correct += max(yes, size - yes)
    explained = pvariance(forecasts) / pvariance(map(Fraction, answers))
    return explained, Fraction(correct, len(answers))


def cards_and_turntable():
    cards = list(product(("red", "blue"), ("circle", "triangle")))
    colors, shapes = zip(*cards)
    questions = list(product((0, 1), repeat=4))
    for record, count in [(colors, 4), (shapes, 4), (cards, 16)]:
        # Equal records must always give equal answers, including for constant questions.
        assert sum(len(set(zip(record, q))) == len(set(record)) for q in questions) == count
    for i, j in combinations(range(4), 2):
        assert sum(q[i] == q[j] for q in questions) == 8

    # Observer has the original broad end and the word. The examiner also has the turn.
    trials = list(product((0, 1), repeat=3))
    seen = [(b, w) for b, w, t in trials]
    at_look = [b ^ w for b, w, t in trials]
    at_point = [b ^ w ^ t for b, w, t in trials]
    assert scores(seen, at_look) == (1, 1)
    assert scores(seen, at_point) == (0, Fraction(1, 2))
    assert scores(trials, at_point) == (1, 1)
    print("Four cards support all 16 binary questions. Apple: 100% for the old side, 50% for the current side.")


def switchboards():
    rows = []
    for start in (1, -1):
        for moves in range(4):
            a, b, c = [-start] * moves + [start] * (3 - moves)
            u, v = a * b, b * c
            q = int((a, b, c).count(-1) == 1)
            assert 4 * q == 2 - u - v + start * (v - u)
            assert a * b * c == start * (-1) ** moves
            rows.append((start, (u, v), q))
    starts, lamps, answers = zip(*rows)
    assert lamps[:4] == lamps[4:] == ((1, 1), (-1, 1), (1, -1), (1, 1))
    assert answers == (0, 1, 0, 0, 0, 0, 1, 0)
    assert pvariance(map(Fraction, answers)) == Fraction(3, 16)
    assert scores(starts, answers)[0] == 0
    sums = [u + v for u, v in lamps]
    differences = [u - v for u, v in lamps]
    assert all(d * d == 2 * (2 - s) for d, s in zip(differences, sums))
    assert sum(differences) == sum(d * q for d, q in zip(differences, answers)) == 0
    partial = (Fraction(1, 3), Fraction(3, 4))
    assert scores(lamps, answers) == scores(differences, answers) == partial
    assert scores(sums, answers) == scores(zip(sums, starts), answers) == partial
    assert scores(zip(differences, starts), answers) == (1, 1)

    # Project the centered question onto the three lamp indicators by least squares.
    labels = sorted(set(lamps))
    indicators = np.array([[pair == label for label in labels] for pair in lamps], dtype=float)
    question = np.array(answers) - np.mean(answers)
    projection = indicators @ np.linalg.lstsq(indicators, question, rcond=None)[0]
    close(indicators.T @ (question - projection), 0)
    close((projection @ projection) / (question @ question), 1 / 3)
    close(min(np.diff(np.unique(differences))) / np.sqrt(2), np.sqrt(2))

    # Delivery is independent and visible. Its two endpoint scores determine each line.
    outcomes = Counter()
    for bits in product((0, 1), repeat=len(labels)):
        code = dict(zip(labels, bits))
        bit = [code[pair] for pair in lamps]
        outcomes[scores(bit, answers), scores(zip(bit, starts), answers)] += 1
    constant = (0, Fraction(3, 4))
    single = (Fraction(1, 9), Fraction(3, 4))
    with_start = (Fraction(5, 9), Fraction(7, 8))
    assert outcomes == {(constant, constant): 2, (partial, partial): 2, (single, with_start): 4}
    crossover = (partial[0] - single[0]) / (with_start[0] - single[0])
    assert crossover == Fraction(1, 2)
    print(f"Two boards, eight one-bit codes. Squared-error tie at p = {crossover}.")


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=1e-12, rtol=1e-12)


def heat_and_chips():
    # Two unit intervals in a one-ohm resistor, with constant currents in each.
    a = np.array([1, 0])
    b = np.array([0.5, np.sqrt(3) / 2])
    heats = [x @ x for x in (a, b, a + b, a - b)]
    close(heats, [1, 1, 3, 1])
    cosine = (heats[2] - heats[3]) / (4 * np.sqrt(heats[0] * heats[1]))
    close(np.degrees(np.arccos(cosine)), 60)
    close([(-a) @ (-a), (a - (-a)) @ (a - (-a))], [1, 4])

    # Each chosen pair must precede both rivals in a fixed strict ordering.
    pairs = ["AB", "AC", "AD", "BC", "BD", "CD"]
    for order in permutations(pairs):
        rank = order.index
        if (rank("AB") < min(rank("AC"), rank("BC"))
                and rank("AC") < min(rank("AD"), rank("CD"))
                and rank("AD") < min(rank("AB"), rank("BD"))):
            raise AssertionError(f"Unexpected compatible order: {order}")
    print("Heat angle: 60 degrees. No fixed ranking fits the three chip choices.")


def cycle():
    # Each row gives the second inputs that produce a 1.
    positives = {"AH": "ADEHJK", "BL": "BDGIJL", "CF": "CEFGIK",
                 "DJ": "ABDHJL", "EK": "ACEFHK", "GI": "BCFGIL"}
    rows = {x: hits for pair, hits in positives.items() for x in pair}
    labels = sorted(rows)
    table = np.array([[int(y in rows[x]) for y in labels] for x in labels])
    assert table.shape == (12, 12) and np.array_equal(table, table.T)
    groups = defaultdict(str)
    for label, row in zip(labels, table):
        groups[tuple(row)] += label
    ring = ["AH", "DJ", "BL", "GI", "CF", "EK"]
    assert sorted(groups.values()) == sorted(ring)
    indices = [labels.index(pair[0]) for pair in ring]
    identity = np.eye(6)
    adjacency = table[np.ix_(indices, indices)] - identity
    close(adjacency, np.roll(identity, 1, axis=0) + np.roll(identity, -1, axis=0))
    close(np.linalg.eigvalsh(adjacency), [-2, -1, -1, 1, 1, 2])
    angles = np.arange(6) * np.pi / 3
    coordinates = np.column_stack((np.cos(angles), np.sin(angles)))
    close(adjacency @ coordinates, coordinates)
    close(coordinates.T @ coordinates, 3 * np.eye(2))
    print("144 responses give six profiles. Cycle spectrum: -2, -1, -1, 1, 1, 2.")


def partial_swap():
    # Basis |ABC>. P fixes the Bell pair on AB, Q on BC. W exchanges A and C.
    identity = np.eye(8)
    W = identity[[0, 4, 2, 6, 1, 5, 3, 7]]
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    P = np.kron(np.outer(bell, bell), np.eye(2))
    Q = W @ P @ W
    span = np.column_stack((P, Q))
    projector = span @ np.linalg.pinv(span)
    close(P + Q + (identity - W) / 2, 1.5 * projector)
    for step, theta in enumerate(np.linspace(0, np.pi / 2, 101)):
        c, s = np.cos(theta), np.sin(theta)
        U = c * identity - 1j * s * W
        rho = U @ (P / 2) @ U.conj().T
        sigma = (c**2 * P + s**2 * Q) / 2
        for site in range(3):
            close(np.trace((rho - sigma).reshape((2,) * 6), axis1=site, axis2=site + 3), 0)
        root = np.sqrt(1 - 3 * c**2 * s**2)
        spectrum = np.linalg.eigvalsh(sigma)
        close(spectrum, [0] * 4 + [(1 - root) / 4] * 2 + [(1 + root) / 4] * 2)
        if step == 50:
            positive = spectrum[spectrum > 1e-12]
            c3 = -positive @ np.log2(positive) - 1  # rho has entropy one bit.
            close(c3, 0.8112781244591328)
    print("Partial SWAP: 101 angles. C3 halfway through the exchange: 0.8113 bits.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks are enabled.")
    cards_and_turntable()
    switchboards()
    heat_and_chips()
    cycle()
    partial_swap()
