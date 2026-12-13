# Gray-Scott spot: reproduction and mesh refinement

Independent rebuild of the fed-spot model in "The Structure of Relationships"
(Notes J and L), followed by the mesh-refinement test the book lists as open.
Written from the book's description; the authors' code was not available.

## Model
Gray-Scott on a 96 x 96 periodic sheet, F=0.04, k=0.067, Du=0.2, Dv=0.1,
nine-point Laplacian (axial 4, diagonal 1, centre -20, over 6h^2), explicit Euler.
Book grid: h=1, dt=1. Refined grids: h=0.5 and h=0.25 on the same physical sheet.

## Files
- gs.py            model, Newton steady-state solver, Jacobian spectrum, centroid, Fourier interpolation
- step1.py         settle a spot on the book's grid; shape and spectrum   -> step1_output.txt, rest_h1.npz
- step2.py         shape, spectrum and pulse response at h=1, 0.5, 0.25    -> step2.json, late_*.npz
- step3.py         matched-centre test at h=1 and h=0.5                    -> step3.json
- rest_h1.npz      resting fuel (u) and product (v) fields on the book's grid
- late_m{M}_dt{DT}.npz  fields at t=2000 after the strong pulse (M = refinement factor)

Run order: step1.py, step2.py, step3.py (Python 3, numpy, scipy).
step2.py takes about 6 minutes on 2 cores, mostly the h=0.25 run.

## Reproduction on the book's grid (h=1)
| Quantity                              | Book                     | This rebuild             |
|---------------------------------------|--------------------------|--------------------------|
| Translation rate                      | -9.788222e-5             | -9.788222e-5             |
| Elongation rates                      | -.00374, -.00389         | -.003738, -.003886       |
| Load mode                             | -.0114 +/- .0286i        | -.01145 +/- .02858i      |
| Centre, lowering .02, t=100/300/600   | -.0275 / -.0535 / -.0522 | -.0275 / -.0535 / -.0522 |
| Centre, lowering .1,  t=100/300/600   | -.1299 / -.2447 / -.2414 | -.1299 / -.2447 / -.2414 |
| Half-height radius                    | 3.9                      | 3.867                    |
| Fuel screening length                 | 2.26                     | 2.254                    |

## Mesh refinement
| Quantity                          | h=1               | h=0.5             | h=0.25            |
|-----------------------------------|-------------------|-------------------|-------------------|
| Translation rate                  | -9.79e-5          | -6.9e-12          | -2.7e-13          |
| Elongation rate                   | -.00374 / -.00389 | -.00596           | -.00650           |
| Load mode                         | -.0114 +/- .0286i | -.0108 +/- .0300i | -.0107 +/- .0303i |
| Peak product                      | .3773             | .3864             | .3887             |
| Half-height radius                | 3.867             | 3.807             | 3.789             |
| Product mass                      | 21.17             | 21.00             | 20.97             |
| Screening length (theory 2.236)   | 2.254             | 2.241             | 2.237             |
| Centre at t=600, lowering .1      | -.2414            | -.2413            | -.2393            |
| Centre at t=2000, lowering .1     | -.2207 (decaying) | -.2413 (constant) | -.2393 (constant) |

Reading: lattice pinning and the slow fading of the displacement record are
artefacts of the h=1 grid. Shape, load mode and pulse response converge with
changes of 1-6%. The elongation rate converges toward about -.0067 (Richardson
estimate), so roundness recovers roughly 1.7x faster than at h=1.
Time step: dt=1 and dt=0.1 at h=1 agree to three digits.

## Matched-centre test (step3)
History A: disk at -8 cells, lowering .1 for 100 units, read at t=2000.
History B: resting spot Fourier-shifted so its centre at t=2000 equals A's.
Control: unshifted resting spot. Then three probes (disk above, disk near 30 degrees,
ring 6<=r<9; lowering .1 for 100 units) read at delays 100, 300, 1000.
Certainty = erf(|a-b| / (2 sqrt2 sigma)) on the product field averaged to unit
cells, sigma = 0.05 per unit cell.

| Grid  | A vs matched B (max) | A vs control |
|-------|----------------------|--------------|
| h=1   | .0002                | .65 - .84    |
| h=0.5 | .000003              | .70 - .87    |

## Limits
- One history pair, not the book's three; probe positions and strengths are my choice.
- The 60-pattern comparison against the third-order source expansion was not rerun.
- Same stencil throughout; no spectral-scheme comparison.
- Source disk on fine grids is the area-weighted projection of the same 21 unit cells.
- Calculations on a toy model, not laboratory observations.
