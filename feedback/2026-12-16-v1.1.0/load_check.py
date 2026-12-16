"""Explore two readings of the open load question in Chapters 23 and 34.

Run with Python, NumPy and SciPy from a v1.1.0 checkout. If the script is
elsewhere, pass the checkout root as its first argument. Use --refine for
the two extra runs at a common time step. The equal increments are new
comparisons, not a recovered experimental protocol.
"""

import argparse
from math import erf, sqrt
from pathlib import Path
import sys

import numpy as np


def check(source, refinement, dt):
    import gs
    from step2 import disk_source

    m = refinement
    h = 1 / m
    with np.load(source / 'rest_h1.npz') as state:
        u0, v0 = state['u'], state['v']
    if m > 1:
        n = 96 * m
        u0, v0, residual, _ = gs.newton(
            gs.finterp(u0, n), gs.finterp(v0, n), .067, h
        )
        assert residual < 1e-10

    # As in spot_forecasts.py, round positions before refining the mesh.
    angles = np.arange(12) * np.pi / 6
    xy = np.rint(8 * np.c_[np.cos(angles), np.sin(angles)]).astype(int)
    disks = np.array([disk_source(m, 48+x, 48+y) for x, y in xy])
    assert np.allclose(disks.sum(axis=(1, 2)) * h**2, 21)
    single = .1 * disks[0]
    flanks = .1 * (disks[2] + disks[-2])
    ring = disks.sum(axis=0)
    increment = (.1 / 12) * ring
    assert np.isclose(single.sum(), increment.sum())
    assert np.isclose((single + increment).sum(), flanks.sum())
    assert np.allclose(increment, np.roll(increment[::-1, ::-1], (1, 1), (0, 1)))

    def record(shade):
        # Use a fresh copy of the same preparation for every pulse.
        u, v = gs.run(u0.copy(), v0.copy(), .067, h, dt, 100, s=1-shade)
        fields = []
        for delay in (50, 450, 1400):
            u, v = gs.run(u, v, .067, h, dt, delay)
            # Keep the 96 by 96 detector fixed, as in step3.py.
            fields.append(v.reshape(96, m, 96, m).mean(axis=(1, 3)))
        return fields

    def compare(x, y):
        # Exact TV for two equal-covariance Gaussian readout laws, Eq. 45.
        values = [erf(np.linalg.norm(a-b) / (2*sqrt(2)*.05))
                  for a, b in zip(fields[x], fields[y])]
        print(f'{x:>12} / {y:<12}', *(f'{v:.9g}' for v in values))
        return values

    print(f'h={h}, dt={dt}. Total variation at t=150, 600, 2000')
    fields = {name: record(mask) for name, mask in [
        ('rest', 0.), ('single', single), ('flanks', flanks),
        ('increment', increment), ('sum', single + increment)
    ]}
    original = compare('single', 'flanks')
    compare('rest', 'increment')
    compare('single', 'sum')
    compare('sum', 'flanks')
    if m == 1 and dt == 1:
        assert np.allclose(original, [.572, .076, .008], atol=.0005)
        for dose in (.1, .2):
            key = f'all {dose}'
            fields[key] = record(dose * ring)
            compare('rest', key)
            print(f'{key}, peak product at t=2000 = {fields[key][-1].max():.9g}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path, nargs='?', default=Path.cwd())
    parser.add_argument('--refine', action='store_true')
    args = parser.parse_args()
    source = args.repo.resolve() / 'experiments/_sources/Gray-Scott_spot_refinement'
    sys.path.insert(0, str(source))
    check(source, 1, 1.)
    if args.refine:
        check(source, 1, .4)
        check(source, 2, .4)
