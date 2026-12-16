"""Repeat Note L's comparison of nested forecasts at unit spacing and step.

Requires Python 3.10+, NumPy and SciPy. Use --csv FILE for individual
errors, in original cell widths. Disk numbers run from 0 to 11.
"""

import argparse
import csv
import os
import sys
from itertools import combinations
from pathlib import Path

import numpy as np


def simulate():
    # The original model loads its equilibrium relative to the working directory.
    root = Path(__file__).resolve().parents[4]
    archive = root / "experiments/_sources/Gray-Scott_spot_refinement"
    here = Path.cwd()
    sys.path.insert(0, str(archive))
    try:
        os.chdir(archive)
        import spot_forecasts

        centers = spot_forecasts.simulate(1, 1.0)
        assert centers.shape == (794, 2, 2)
        return spot_forecasts.patterns, centers[:, 1] - centers[0, 1]
    finally:
        os.chdir(here)
        sys.path.pop(0)


def compare(patterns, late):
    train = [p for p in patterns if len(p) <= 3]
    test = [p for p in patterns if len(p) == 4]
    assert len(train) == 299 and len(test) == 495 and patterns == train + test
    assert len(set(patterns)) == len(patterns)
    n = len(train)
    errors = []
    for order, size in [(2, 79), (3, 299)]:
        terms = [q for q in train if len(q) <= order]  # includes the empty product
        assert len(terms) == size
        design = np.array([[set(q) <= set(p) for q in terms] for p in patterns], float)
        beta, _, rank, _ = np.linalg.lstsq(design[:n], late[:n], rcond=None)
        assert rank == size
        pred = design[n:] @ beta
        miss = np.linalg.norm(late[n:] - pred, axis=1)
        errors.append(miss)
        print(f"Through order {order}: mean {miss.mean():.6f}, largest {miss.max():.6f}")
        # Check the fit using a separate QR solve.
        q, r = np.linalg.qr(design[:n])
        other = design[n:] @ np.linalg.solve(r, q.T @ late[:n])
        np.testing.assert_allclose(other, pred, atol=1e-11, rtol=0)

    # The full fit also has the direct inclusion-exclusion expression in Note L.
    data = dict(zip(train, late[:n]))
    direct = np.array([
        sum((-1) ** (3 - k) * data[q] for k in range(4) for q in combinations(p, k))
        for p in test
    ])
    np.testing.assert_allclose(pred, direct, atol=1e-11, rtol=0)
    pairs, triples = errors
    delta = pairs - triples
    counts = [sum(delta > 1e-10), sum(abs(delta) <= 1e-10), sum(delta < -1e-10)]
    print("Better, tied, worse:", *counts)
    assert counts == [396, 15, 84]
    np.testing.assert_allclose(
        [pairs.mean(), pairs.max(), triples.mean(), triples.max()],
        [0.019923, 0.040838, 0.010620, 0.046682], rtol=0, atol=5e-7,
    )
    return [(*p, a, b) for p, a, b in zip(test, pairs, triples)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    rows = compare(*simulate())
    if args.csv:
        with args.csv.open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["disk0", "disk1", "disk2", "disk3", "through_pairs", "through_triples"])
            writer.writerows(rows)
