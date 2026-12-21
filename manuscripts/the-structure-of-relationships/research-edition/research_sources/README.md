# Numerical source record

This index records how to trace the computations in Technical Notes G–M. The [earlier manuscript](https://github.com/creatorrr/relational-monism/tree/manuscript-the-structure-of-relationships-v1.1.0/manuscripts/the-structure-of-relationships/research-edition/chapters) contains the earlier file references and the accounts of reruns. A recorded rerun belongs to the investigation that performed it. Preparing a new edition does not repeat that experiment.

## Available here

- [Gray–Scott refinement](Gray-Scott_spot_refinement.zip) contains the equilibrium, mesh and pulse study used in Note L. The checked subset comprises the original-grid equilibrium and spectrum, both resolutions of the matched-center test and the late centers from saved fields. The finer spectra and intermediate readings retain their reported status.
- [Experiments](../../../../experiments/) and [research notes](../../../../notes/) contain further independent calculations, including the [forecast comparison](../../../../notes/2026-12-11-spot-predictions.md). The equations, saved inputs and test protocols identify each comparison.
- [What the philosophy implies](What_the_Philosophy_Implies.md) is a prose source.

## Repeating the finite checks

Run these commands from this directory with Python 3.10 or later. All three scripts use the standard library.

```sh
python check_examples.py
python check_switches.py ../media/three-lamps.svg
python check_reading.py
```

The first script checks the two deals in Note A by enumerating all 64 settings of the six relevant signs. It compares the three-card tables and scores every choice of three of the six. It also enumerates the seven allowed settings of the interlock and all 256 input rows of the two-round repair example. It checks the mixture identities in Note J on finite sets of two-, three- and four-channel inputs with exact fractions. The general arguments are in the note.

The second tests all 4,140 partitions of the eight switch settings under 48 operations, then adds a reset. It checks the exchange of the outer settings, the counts before and after fitting the stop and the minimum number of classes for each prediction in Note L. With the figure path supplied it checks the printed settings and all 24 lamp readings against the equations.

The third script checks the finite examples added in v1.3.0. It enumerates all 203 partitions for the six cards in Chapter 27, compares all four settings of a pair of switches with the smaller diagonal sample, and verifies the two plate patterns and a known hole count. The two-ended record, reversible count and one-bit question are in Note F, the eighty slips and rival rule in Note G, the profiles in Note H, the coordinate change and noisy records in Note J, and the two geometries in Note K. Inputs and weights are specified in the file. These are mathematical checks on illustrative examples. They supply no human or neural observations.

## Which bit should she save?

Run [the comparison checks](check_abstractions.py) with Python 3.10 or later and NumPy.

```sh
python check_abstractions.py
```

The script follows both boards through four bells and tries all eight ways of saving one bit from the two lamps. It scores each choice with and without the later envelope. It also counts the questions a record of four cards can settle, tries all 720 rankings of the six chip pairs, checks the four heats and recovers the cycle from 144 responses in Note J. In the Illustrated Introduction’s turntable example, it scores the same information against the apple’s position at two different times.

For the partial SWAP in Note L it checks the projector identity, then compares the pair marginals and tests the mixture spectrum at 101 angles. This check uses the explicit matrices. The argument for maximum entropy is in the note. All the inputs above come from the constructed examples.

## Comparing the pair and triple forecasts

From this directory, with NumPy and SciPy installed, run the following command to regenerate the comparison in Chapter 26 and Note L.

```sh
python check_forecasts.py
```

The script runs [the archived simulation](../../../../experiments/_sources/Gray-Scott_spot_refinement/spot_forecasts.py) with grid spacing 1 and time step 1. It uses the square symmetries, fits the two coordinates directly from all 299 calibration patterns and checks both fits by QR factorization. The triple fit is also checked by inclusion and exclusion. The summary covers all 495 four-disk patterns at time 2,000. An optional `--csv PATH` writes the individual errors. Figure 75 uses time step 0.1 and compares different estimators.

## Historical sources and verification

The earlier spin-chain and hidden-triple account records a calculation from the embedded program in *What quantum correlations can tell us about persistent structure*. The protocol survives in *Explain Universal Entanglement* (pp. 34 and 44). Note G reports the scores. The exact random draws, the original executable and the chain’s rate convention are unavailable here.

The corrected third essay of *From Physical Structure to Observation* described the patch and fed register. Its earlier bundle lacked the complete continuous fields and dependencies in `patch-study` and `pulse-scan`. The 4,096-row check compares a reconstructed discrete map with the saved final readings. The eight-reader loss arrays and exact scoring procedure for the unsigned cut are unavailable. Table checks of simultaneous writes do not repeat the later trajectory interventions in Chapters 21 and 22.

The blind-spot study of 30 November 2026 recorded a rerun from the same field and seeds, with five matching files and equal calibration arrays. See Note J for the precision and timing conventions. This rerun did not cover the separate slow-sensitivity model. See Note L for the later adjoint, entropy and pinning calculations.

## File names in the earlier account

These are historical identifiers. Some files belonged to separate working archives. Their presence in this list does not imply that the repository distributes them.

### Note G

`analysis_data/cumulant_checks.py`, `analysis_data/organization_comparison.py`, `analysis_data/patch-register-from-field.csv`, `context_reader_candidates.csv`, `fed_words.csv`, `organization_comparison.json`, `organization_comparison.py`, `patch-register-cumulants.txt`, `patch_register_cumulants.py`, `reach.csv`, `reconstructed_words.npz`, `reproduce.py`, `reproduce_review.py`, `research_sources/Third-essay-sources-corrected.zip`, `results.json`, `review-checks.json`, `scar-readers.txt`, `summary.txt`, `who_wrote_it.txt`.

### Note H

`analysis_data/belonging_checks.py`, `analysis_data/notch_wager.py`, `belonging_checks.json`, `belonging_checks.txt`, `belonging_figures.py`, `notch_wager.json`, `notch_wager.txt`.

### Note I

`analysis_data/mobility_checks.py`, `fed_words.csv`, `mobility_checks.py`, `research_sources/mobility-follow-up.md`.

### Note J

`02_followups.py`, `03_read_forget_export.py`, `04_thermal_reader.py`, `Blind_spot_experiment.zip`, `analysis_data/blind_spot_reproduction/`, `analysis_data/perspective_checks.json`, `followups.txt`, `perspective_figures.py`, `research_sources/`, `spot.py`.

### Note K

`06_state_or_orders.py`, `analysis_data/blind_spot_reproduction/`, `spot.py`.

### Note L

`01_threshold_order.py`, `02_register_dual_hierarchy.py`, `03_binary_history_curve.py`, `04_reference_identity.py`, `05_swap_irreducible.py`, `07_spot_spectrum.py`, `08_pinning_law_and_probe.py`, `09_probe_scan.py`, `10_centre_state_test.py`, `11_small_checks.py`, `12_long_record.py`, `13_orders_vs_lattice_law.py`, `14_response_function.py`, `research_sources/SoR_left_on_the_table.zip`, `spectrum.json`, `tools/check_reader_form.py`.
