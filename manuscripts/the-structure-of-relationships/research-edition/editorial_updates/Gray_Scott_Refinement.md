# The fed spot on a finer grid

Editable passages for the 34-chapter reading edition of *The Structure of Relationships*. Chapter 25 introduces the result. Note L gives the numerical comparisons and points back to the chapter.

## Chapter 25 · why the map works {#gs-refinement-main}

Now imagine drawing the same sheet on finer graph paper. The sheet is still 96 units across. The patch of shade covers the same area, in the same place, for the same length of time. All we have changed in this comparison is how finely we divide the sheet for the calculation. If the spot needs the original squares in order to find its way back, making the squares smaller should weaken that pull.

An independent reconstruction tried this at a single setting. The shade came from the right. By time 600, the center had moved left by about 0.24 of an original grid cell on all three meshes. Watch what happened next. On the original grid, the displacement had fallen to about 0.22 by time 2,000. With squares half as wide, it stayed near 0.241. With squares a quarter as wide, it stayed near 0.239. On either fine grid the change over that interval was less than a millionth of an original cell.

The shove survived the change of graph paper. The slow return depended strongly on its spacing. That matters if we intend to use the spot as a memory. The coarse calculation gave us a good reason for expecting its position record to fade on *that grid*. It gave us a poor clock for how long the same record would last on a uniform sheet. The finer calculations followed it to time 2,000. What happens over much longer intervals, or near the setting where a round spot loses stability, still calls for a test. [The mesh sizes, decay rates and position measurements are in Note L.](#gs-refinement-note)

## Chapter 25 · what the spot keeps {#gs-refinement-pair}

With the same reader watching a more finely resolved sheet, can we now tell which route the spot took to its final position? The reconstruction tried one pair of histories on the half-width grid. One spot had been shaded from the left. The other began as a shifted copy of the resting spot. Their centers were matched at time 2,000. Three fresh probes gave the product-field reader scarcely any evidence for choosing between them. Yet the same reader readily distinguished the shaded spot from one that had stayed home. This extends one of the chapter’s comparisons to a finer mesh. The third preparation and the sixty-pattern prediction contest have yet to make that trip. [The matched pair, control and read times are in Note L.](#gs-refinement-note)

## Chapter 25 · notebook

At the tested setting, the shade displaced the spot by nearly the same amount on three grids. From time 600 to 2,000 the center crept back appreciably only on the coarsest grid. One matched pair remained hard for the product-field reader to distinguish on a finer grid.

## Chapter 26 · a state for the next encounter

How much evidence do we have for giving the position of the spot this job? On the original grid, three preparations could reach the same center and pass the three probe comparisons. A separate reconstruction repeated one matched pair on a finer grid. The reader could still distinguish the unmoved control, and still found very little to distinguish the matched histories. Meanwhile the slow pull toward a cell center weakened sharply as the grid was refined. Position carried a readable displacement across the three tested meshes. The law for how fast that displacement faded belonged to the grid on which it was measured. More histories and other kinds of probe could still expose a difference. [Chapter 25 follows the spot across the three grids.](#gs-refinement-main)

## Chapter 34 · notebook

A state carries what we need to predict the next encounter. On the original grid, two coordinates of the fed spot beat a third-order source expansion on held-out patterns. Matching positions also passed a probe test. A separate reconstruction found that one matched pair remained hard to distinguish on a finer grid, while the original grid’s slow restoring drift became much weaker.

## Note L · refining the sheet beneath the spot {#gs-refinement-note}

The supplied *Gray-Scott spot refinement* archive reconstructs the fed-spot experiment from the book’s model description. It uses a periodic square of side 96, feed 0.04, removal parameter 0.067, and diffusion coefficients 0.2 and 0.1 for fuel and product. Each grid uses the same nine-point finite-difference Laplacian and explicit Euler time stepping. The 96, 192 and 384 nodes along each side give spacings of 1, 0.5 and 0.25 in the original length units. On the original grid the resting spot, the split elongation rates, the oscillatory load mode and the weak and strong pulse displacements reproduce the book’s reported values to the precision shown in the archive.

The disk was centered eight units to the right. The local supply was lowered by 0.1 for the first 100 time units and then restored. The finer meshes used area-weighted projections of the same 21 unit cells. The table uses a common time step of 0.1 for the center coordinate. Negative positions lie to the left. The separately computed rates describe infinitesimal perturbations of the resting solution.

| Quantity | Spacing 1 | Spacing 0.5 | Spacing 0.25 |
|---|---:|---:|---:|
| Center at time 600 | −0.24143568 | −0.24136053 | −0.23928184 |
| Center at time 2,000 | −0.22068851 | −0.24136059 | −0.23928190 |
| Translation eigenvalue, per unit time | −9.79 × 10⁻⁵ | −6.88 × 10⁻¹² | −2.66 × 10⁻¹³ |
| Two elongation rates, per unit time | −0.003738, −0.003886 | −0.005960, −0.005961 | −0.006496, −0.006496 |
| Half-height radius | 3.867 | 3.807 | 3.789 |
| Product mass | 21.174 | 20.998 | 20.973 |
| Fuel screening length | 2.254 | 2.241 | 2.237 |

Two effects have different dependence on resolution. The restoring translation rate approaches numerical zero rapidly. The elongation rates retain a finite magnitude and change substantially from the original mesh. At the finest spacing their characteristic time is about 154 units, compared with 257 to 267 on the original grid. A spot can recover its round shape while keeping the displacement. The two finer rates for translation are too small to support a precise lifetime estimate. The strong-pulse center at time 2,000 also agrees within 0.00002 length units when the time step is reduced from 1 to 0.1 on the original grid, or from 0.4 to 0.1 on the half-width grid. This gives a separate check on the effect of spatial refinement. Only one removal parameter and one spatial stencil were tested. A refined stability-threshold sweep and a comparison with a spectral scheme remain open.

For the matched-center comparison, the writing disk was on the **left**, so the signed displacement was positive. History A received the 0.1 pulse for 100 units. For history B the resting fields were shifted by Fourier interpolation and left to evolve for 2,000 units, with the initial shift tuned to match A’s center at that time. History C began from the resting spot without a shift. The matched centers were about +0.221 on the original mesh and +0.241 on the half-width mesh. These are the reconstruction’s own preparations. The original three-history comparison earlier in this note used a different common center.

Each history was then given the same fresh probe, either a disk above the spot, a disk at about thirty degrees, or a ring with inner radius 6 and outer radius 9. The local supply lowering was 0.1 for 100 time units. The product field was averaged back onto unit cells so that extra sampling points on the finer mesh would confer no extra observations. The comparison uses independent Gaussian noise with standard deviation 0.05 per unit cell. At even odds, a certainty of zero corresponds to a correct-guess probability of one half. The table includes the reading before the probe and nine later readings, at 100, 300 and 1,000 units from the onset of each probe.

| Readout | Spacing 1 | Spacing 0.5 |
|---|---:|---:|
| Greatest certainty for A versus matched B, including the initial reading | 0.000191 | 0.00000310 |
| Greatest certainty for A versus matched B after a probe began | 0.0001215 | 0.00000159 |
| Range for A versus unshifted C across all readings | 0.646–0.837 | 0.701–0.873 |

This is evidence about a particular noisy reader, one pair of histories and three probes in a numerical model. The control shows that the reader could see a displacement when one was present. No matched-center test was run on the quarter-width mesh. The reconstruction did not repeat the third matched history or the sixty held-out source patterns. The comparison with a fly compass remains a proposed experiment.

The supplied archive contains the model and analysis code, the numerical summaries, the resting fields and five late strong-pulse field pairs. For this edition we reran the original-grid equilibrium and spectrum and the matched-center script at both of its resolutions. We independently recomputed the final center from each saved late product field. The fine-grid eigenspectra and the intermediate pulse readings in the first table come from the supplied numerical output. [Return to the grid experiment](#gs-refinement-main) or [the matched-center comparison](#gs-refinement-pair).
