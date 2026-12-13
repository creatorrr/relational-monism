from functools import cache
from itertools import combinations
import numpy as np
import gs
from step2 import disk_source

patterns = [p for j in range(5) for p in combinations(range(12), j)]

def simulate(m, dt):
    h = 1 / m
    z = np.load('rest_h1.npz')
    u, v = z['u'], z['v']
    if m > 1:
        u, v, *_ = gs.newton(gs.finterp(u, 96*m), gs.finterp(v, 96*m), .067, h)
    def symmetric(a):
        a = (a + a.T) / 2
        for axis in (0, 1):
            a = (a + np.roll(np.flip(a, axis), 1, axis)) / 2
        return a
    u, v = symmetric(u), symmetric(v)
    angles = np.arange(12) * np.pi / 6
    xy = np.rint(8 * np.c_[np.cos(angles), np.sin(angles)]).astype(int)
    disks = np.array([disk_source(m, 48+x, 48+y) for x, y in xy])

    @cache
    def centers(p):
        shade = .1 * disks[list(p)].sum(axis=0)
        a, b = gs.run(u, v, .067, h, dt, 100, s=1-shade)
        a, b = gs.run(a, b, .067, h, dt, 200)
        early = gs.centroid(b, h)
        a, b = gs.run(a, b, .067, h, dt, 1700)
        return np.array([early, gs.centroid(b, h)])

    def read(p):
        q, r, s = min((tuple(sorted((r+s*i) % 12 for i in p)), r, s)
                      for s in (-1, 1) for r in (0, 3, 6, 9))
        x, y = xy[r] // 8
        return centers(q) @ np.array([[x, -s*y], [y, s*x]])
    return np.array([read(p) for p in patterns])

def features(a):
    x, y = a.T
    return np.array([x**j * y**(i-j) for i in range(6) for j in range(i+1)]).T

def check(c):
    c = c - c[0]
    for n, weights in [(79, (3, -2, 1)), (299, (-1, 1, -1, 1))]:
        train = dict(zip(patterns, c[:n]))
        def predict(p):
            return sum(w * train[q] for i, w in enumerate(weights)
                       for q in combinations(p, i))
        early, direct = np.array([predict(p) for p in patterns[299:]]).transpose(1,0,2)
        f = np.linalg.lstsq(features(c[:n,0]), c[:n,1], rcond=None)[0]
        target = c[299:,1]
        sel = np.random.default_rng(5).choice(len(target), 60, replace=False)
        for guess in (direct, features(early) @ f, features(c[299:,0]) @ f):
            errors = np.linalg.norm(target - guess, axis=1)
            print(n, errors.mean(), errors[sel].mean(), errors[sel].max())

def diagnostics(c):
    c = c - c[0]
    train = dict(zip(patterns, c[:299]))
    triples = [
        sum((-1)**(3-i) * train[q] for i in range(4) for q in combinations(p, i))
        for p in patterns[79:299]
    ]
    print("triple RMS at both times", np.sqrt(np.mean(
        np.sum(np.square(triples), axis=2), axis=0)))
    print("mean drift", np.linalg.norm(c[299:,1]-c[299:,0], axis=1).mean())

def original_grid_checks(c):
    from scipy.special import ndtr
    def flow(a, duration):
        cell = np.floor(a + .5)
        scale = np.exp(-.00009788222 * duration)
        return cell + np.arctan(scale * np.tan(np.pi*(a-cell))) / np.pi
    late = c[:,1] - c[0,1]
    back = dict(zip(patterns, flow(late[:299], -1700)))
    pred = np.array([
        sum((-1)**(3-i) * back[q] for i in range(4) for q in combinations(p, i))
        for p in patterns[299:]
    ])
    print("inverse flow", np.linalg.norm(flow(pred,1700)-late[299:], axis=1).mean())

    z = np.load('rest_h1.npz')
    u, v = z['u'], z['v']
    angles = np.arange(12) * np.pi / 6
    xy = np.rint(8 * np.c_[np.cos(angles), np.sin(angles)]).astype(int)
    disks = np.array([disk_source(1, 48+x, 48+y) for x, y in xy])
    def image(p):
        shade = .1 * disks[list(p)].sum(axis=0)
        a, b = gs.run(u, v, .067, 1., 1., 100, s=1-shade)
        return gs.run(a, b, .067, 1., 1., 200)[1]
    total = 0.
    for i in range(299, 793, 2):
        d = np.linalg.norm(image(patterns[i])-image(patterns[i+1]))
        g = np.linalg.norm(late[i]-late[i+1])
        total += g * ndtr(-d/(2*.05))
    print("picture lower bound", 2*total/495)

if __name__ == '__main__':
    for m, dt in [(1, 1.), (1, .1), (2, .1), (4, .1)]:
        c = simulate(m, dt)
        check(c)
        diagnostics(c)
        if m == 1 and dt == 1.:
            original_grid_checks(c)
