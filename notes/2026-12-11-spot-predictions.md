---
title: "When does the spot’s early position help?"
date: "2026-12-11"
status: resolved
tags: [reading, gray-scott, prediction]
---

# When does the spot’s early position help?

**The answer changes with the grid and with who gets to look.** On the original grid, estimating the early center from the shade pattern and then predicting its motion cut mean error by a factor of 8.7. On two finer grids the direct estimate of the late center was slightly better. Measuring the actual early center on the new trial remained useful on all three.

This is an exploratory check of [Chapters 25](../manuscripts/the-structure-of-relationships/research-edition/chapters/_31-25-find-the-state-that-carries-the-reading.qmd) and [26](../manuscripts/the-structure-of-relationships/research-edition/chapters/_32-26-a-test-for-a-reduced-description.qmd) for [my reading of the two books](2026-12-11-who-saw-the-fleck.md). I used [Note K’s protocol](../manuscripts/the-structure-of-relationships/research-edition/chapters/_55-note-k-physical-forms-predictive-states-and-accessible-obs.qmd) and the [mesh-refinement archive](../manuscripts/the-structure-of-relationships/research-edition/research_sources/Gray-Scott_spot_refinement.zip) described in [Note L](../manuscripts/the-structure-of-relationships/research-edition/chapters/_56-note-l-two-hierarchies-physical-limits-and-the-spot-s-slow.qmd). All results below concern this deterministic Gray–Scott simulation.

## Two different bets

The chapter’s sixty-pattern comparison asks whether watching the system partway through a new trial helps. At the original spacing and time step, I recovered its numbers to the printed precision. My mean distances from the late center were 0.012517 cells for the direct source expansion through triples and 0.000774 for the polynomial given the **measured** early center. The respective maxima were 0.046682 and 0.004078. The chapter also makes a source-only comparison on 41 pairs with different calibration budgets and a different scoring rule.

At the end of Chapter 25 the authors leave the sixty-pattern contest on finer grids open. On the same sixty at half spacing and time step 0.1, the two means came to 0.000260 and 0.000037. At quarter spacing they were 0.000251 and 0.000032 in original cells. The actual early position still wins. The direct prediction has improved by almost a factor of fifty.

I wanted to know what happens when both forecasters have the same calibration runs and both have to stop looking **before the new trial begins**. I gave them every pattern of at most three active disks, with centers at times 300 and 2,000. These are 299 runs. I scored every one of the 495 four-disk patterns, equally weighted. I used the chapter’s model choices without tuning them on the 495.

1. **Direct** uses the contributions of the individual sources, pairs and triples to the late center, measured against an empty background.
2. **Via estimate** uses the same calculation for the early center, then carries that estimate forward with a degree-five polynomial fitted to the same training runs.
3. **Via measurement** uses the same polynomial as the second method but gets the new trial’s actual early center. It answers the chapter’s original question.

The first two have equal access to runs and test inputs. The second uses both times in training and fits an additional map with 21 coefficients per coordinate. These methods have different costs and flexibility. The source expansion uses differences about the empty ring, distinct from the centered cumulants in [Note J](../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd).

## What changed

Mean Euclidean error at time 2,000, in **original** cell widths, across all 495 patterns. The last three rows use a common time step to isolate the effect of changing spatial resolution.

| Grid spacing | Time step | Direct | Via estimate | Via measurement |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0.010620 | 0.001218 | 0.000812 |
| 1 | 0.1 | 0.010642 | 0.001218 | 0.000816 |
| 0.5 | 0.1 | 0.000226 | 0.000244 | 0.000033 |
| 0.25 | 0.1 | 0.000217 | 0.000233 | 0.000029 |

The reversal of rank on the fine grids is tiny. What matters is how thoroughly the direct expansion catches up. At the common time step, the average distance between the positions at 300 and 2,000 falls from 0.02416 to 0.00056 and 0.00053. The root-mean-square size of a three-source correction grows from 0.00172 to 0.02076 on the coarse grid. On the finest it goes from 0.00203 to 0.00204. That is what I would expect if much of the spectacular growth in the late corrections came from the grid’s weak pull toward cell centers.

I also tried the direct and estimated routes through pairs only, refitting on the 79 available runs. On the coarse grid at step 0.1 the errors were 0.031159 and 0.004169. On the finest they were 0.003369 and 0.003351. Both methods improved when given triples and the extra calibration runs. The chapter is right to give up an automatic preference for more orders. I would retire the claim that the orders lost a contest to the state. **The best of the source-only forecasts I tried on the original grid uses both.**

There is a way to check whether the extra training snapshot explains that result. Use only late centers in calibration. Apply the inverse of the chapter’s approximate pinning flow (equation 49, rate −0.00009788222, duration 1,700) to each late center, expand through triples there, then apply the forward flow. At spacing and time step one this gives mean error 0.002575 on the 495 cases, against 0.010620 directly. This check trades early measurements for a physical assumption and a rate supplied by the book. It gives a reason to take the explanation of the drift seriously.

## Can the reader get the early position?

[Note K](../manuscripts/the-structure-of-relationships/research-edition/chapters/_55-note-k-physical-forms-predictive-states-and-accessible-obs.qmd) makes an important reservation about physical measurement. How much could it matter? On the original grid at time step one, suppose we know the apparatus and the 495 equally likely possibilities. Give the observer one product image at time 300, with independent Gaussian errors of standard deviation 0.05 per cell as in [Chapter 23](../manuscripts/the-structure-of-relationships/research-edition/chapters/_29-23-a-reader-that-recovers.qmd). Withhold the active disk labels. The target is still the true late center. **Every estimator from that picture has mean Euclidean error at least 0.02181 cells** under these assumptions. Even this lower bound is more than twice the error of the direct source forecast.

Here is the calculation. Give the observer an enormous advantage. Sort the 495 four-disk patterns lexicographically, pair consecutive rows and reveal which pair contains the true pattern. Reveal the answer outright on the last, unpaired row. Allow perfect knowledge of the clean images and late centers. Let $d$ be the Euclidean distance between the two clean early images in one pair and $g$ the distance between their late centers.

Once the noisy picture arrives, put posterior probability $p$ on the more likely member. The minimum conditional mean distance is $(1-p)g$. Guessing its center achieves that. For any other guess the distances to the two centers sum to at least $g$, and each distance has weight at least $1-p$. Averaged over pictures, the probability of choosing the wrong member is the usual equal-prior Gaussian error $\Phi(-d/(2\sigma))$. To see this, project the noise onto the line joining the images. It must cross the midpoint, half the gap away. Here $\Phi$ is the standard normal cumulative distribution function and $\sigma=0.05$.

The best possible mean error **with the hint** therefore comes to

$$
\frac{2}{495}\sum_{\text{247 pairs}} g\,\Phi\!\left(-\frac{d}{2\sigma}\right)
= 0.02181884\ \text{cells, approximately}.
$$

Removing the hint can only make the task harder. I used the full simulated fields for $d$, including any surviving distortion. This is a calculation about a different observer. The chapter’s exact simulated center remains a very useful quantity. The observer with a source log can simply ignore the picture. A camera with multiple exposures or lower noise would have a different bound.

## How to check

I reran the archive’s equilibrium and matched-center scripts. The latter reproduced the very small differences for matched histories and large differences for unmoved controls on both reported grids. For the new comparison I used the same resting profile, equations, stencil and projected disks. The reservoir lowerings add where disks overlap. Counting each overlapped cell only once failed to recover the book’s original numbers. The smallest and largest simulations use 96 and 384 nodes per side, respectively. I numbered the disks from 0 to 11, beginning at the positive first coordinate and advancing toward the positive second.

The compact reference calculation below uses the archive’s Python solver. Extract the archive, put the code beside `gs.py` and `step2.py`, and use Python with NumPy and SciPy. It reuses rotations by right angles and reflections of the square grid. There are 117 symmetry classes including 72 among the 495 test cases. All symmetry copies count in the pattern averages. They share a simulation. For each grid the six prediction rows (three using pairs, then three using triples) give the calibration count, full mean, seed-5 mean and seed-5 maximum, in method order. The last two columns use the same sixty indices in each block. The diagnostics below them check the drift and the root-mean-square vector length over the 220 triples. The original grid at step one has two extra checks.

I used a compiled version of the same Euler update to speed the mesh sweep. I checked the original grid against all 794 direct Python runs at step one, the half-width grid against the Python solver at step 0.4, and the single-disk late centers against the archive’s saved fields. Differences were below 0.00000001 original cells. The reference version can take a long time on the fine grids.

<details>
<summary>Reference calculation</summary>

```python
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
```

</details>

The comparison fixes one removal parameter, pulse strength, timing and spatial stencil. The fitting procedure gets exact simulated centers. Camera noise enters only in the separate bound. The supply has no random fluctuations. Predicting a center well here leaves the problem of what a physical reader can acquire and use wide open.
