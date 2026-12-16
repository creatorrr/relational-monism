---
title: "Can readings pick out the parts of a whole?"
date: "2026-12-15"
status: open
tags: [parts, reading, quantum]
---

# Can readings pick out the parts of a whole?

**A pressure plate can distinguish two blows and miss whether the same hammer struck twice.** A record can sort histories without telling us how to divide the apparatus into continuing parts. Could a family of possible readings, taken together, do better?

The author's working position is that every warrant, including warrant for identification, is relative to a reader. The idea that the constituents of an organization might themselves be readers whose mutual responses pick out its parts is exploratory. The distinction matters even if nobody outside the organization ever sees it.

**What survives the tests.** The [four lamps](#one-button-and-four-lamps) show how one operation can single out a grouping while leaving its physical interpretation open. The [spring test](2026-12-15-two-hidden-spring-extensions.md) goes further under a specified force law. The [Bell pair](#the-same-pair-divided-another-way) exposes how much a claim about one participant depends on which division the apparatus supports. None of the three supplies a general rule identifying material parts through time.

## What the plate distinguishes

The inspector $R$ over $[0,6]$ must answer at 6 whether one hammer struck twice. She knows the schedule, can distinguish the permanent markings of two hammers and can follow their movements without a break. She keeps the two sightings, the clock times and the trial label. The candidate reader inside the machine is the plate $P$ over $[0,4]$. We examine its force record. It has no view of the markings.

Both hammers and their independent drives are present over $[0,4]$. The frame and guide over the same interval bring either tip to the same contact site. At 0 the plate's two memory slots are blank. At 1 hammer A gives a light blow. By 2 the sensing surface has recovered and the first slot retains the pulse. At 3 either A or B gives a heavy blow. The plate stores the second pulse by 4. The inspector follows both hammers through reflected light over $[0,4]$. At 4 she also sees the plate record. During $[4,6]$ she can compare the force records with her sightings. Only the sightings are needed for the identity question.

Hold the force profiles, times, contact geometry and response law fixed between the two runs. The late drive selection can change. Assume no identifying side signal reaches the plate's stores. The drives can also vary force independently of hammer identity, so sensitivity to force is a separate test.

| History | Plate at 4 | Inspector's retained sightings at 6 |
| --- | --- | --- |
| A twice | Light, heavy | A, A |
| A then B | Light, heavy | A, B |

For the source question $q=$ “same hammer?”, $q(h_1)\ne q(h_2)$ while $M_P(h_1)=M_P(h_2)$. No function of those plate records alone answers $q$ on both histories. The inspector can answer by comparing the marks under the continuity assumptions. If a transferable marking could be exchanged out of sight, she would need further grounds.

This rules out one inference from registration to identification. It leaves open whether the physical coupling singles out a role such as “the tip at this contact” on each occasion. Identifying that role, counting material hammers and tracking one of them through time are three different tasks.

**Put a memory on the tip.** Inherit this schedule, replacing the force-only plate by one with a coating and contact sensor present during $[0,4]$. Both tips start clean. At 1 the first strike transfers a fresh mark to its tip. The plate recovers by 2. At 3 the sensor samples the incoming tip before applying any new coating. Its extra bit, retained until 4, distinguishes a returning marked tip from a clean one if the mark persists and cannot transfer. The inspector receives this bit with the two forces. The memory across the gap was on the hammer. If tips can be swapped, the bit follows the tip. Calling that a reading of which hammer returned would require additional continuity grounds.

## A relationship invisible to either participant alone

Here the **relationship itself** differs. The asking inspector $R$ over $[0,4]$ knows the two possible preparations, the trial ID, clock and common measurement axes from 0. She receives no preparation label. At 4 she must say which sign was prepared. Her tests use an ideal pair, isolation and calibrated detectors with no errors.

A source over $[0,1]$ prepares qubits $A,B$ followed over $[0,3]$ in one of

$$
|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2.
$$

During $[1,2]$ the pair is isolated with trivial evolution. The candidate participants are the individual qubits during this interval. No comparison is performed then. During $[2,3]$ the inspector's two detector heads, each coupled only to its own qubit, measure in the common $X$ basis. Their initially blank stores retain the two signs with the run ID. Over $[3,4]$ the two records reach the inspector's comparator. It checks the ID and multiplies the signs. Neither head needs the other's outcome when selecting its measurement.

The [reduced states][ibm] are

$$
\rho_A^+=\rho_A^-=\rho_B^+=\rho_B^-=I/2.
$$

Any test confined to one qubit, with auxiliaries prepared independently of the pair and no side information, has the same outcome law for both signs. For each local measurement effect $E$ the probability is $\operatorname{tr}(E)/2$. Yet

$$
(X\otimes X)|\Phi^\pm\rangle=\pm|\Phi^\pm\rangle.
$$

Equal signs establish $+$ and opposite signs establish $-$ by 4. A single entangling detector is unnecessary. The comparison requires access to both records. The joint distinction was already present during isolation. No measurement of the pair during that interval is assumed. The later comparison cannot establish that either qubit earlier read the sign.

This defeats a universal claim about the capacity of **one participant alone**, for the given division into qubits. It leaves open whether some group already inside a specified whole has an implementable protocol. Installing detectors and a comparator changes which whole we are considering. Allowing visits before preparation or a correlated reference changes the evidence, as in the [two-visit experiment][visits].

### The same pair divided another way

The site division above is an input. Choose the standard Bell basis vectors, including their phases. Map them to product basis vectors $|i,j\rangle$ labeled by the signs of the commuting observables $X\otimes X$ and $Z\otimes Z$ in that order. Use zero for a positive sign and one for a negative sign. Under this particular identification,

$$
|\Phi^+\rangle\longleftrightarrow |0,0\rangle,\qquad
|\Phi^-\rangle\longleftrightarrow |1,0\rangle.
$$

In these coordinates the distinction lies entirely in the first factor. Its sign observable is still $X\otimes X$ at the two sites. Translating the detector operations along with the states leaves the evidence at each head unchanged. We have made a mathematical identification without installing a new coupling.

The two sign observables fix the four joint eigenspaces. They leave a freedom in the choice of vectors. Multiply each chosen vector by $(-1)^{ij}$. All sign projectors are unchanged. But what counts as a flip of $i$ alone in the new identification is a flip with phase $(-1)^j$ in the old one, since $ij+(1-i)j=j$. That operation is $X\otimes Z$ in the old encoded coordinates. The full set of operations on the first factor has changed, although the two preparations used here have $j=0$ and all the stated records agree. No gate was added.

For the underlying example see [Zanardi, Lidar and Lloyd, Examples 0–1 and Proposition 1][zll]. Their positive result starts with a specified family of controllable observable algebras. Under their independence and completeness assumptions the family induces a tensor product structure. The two $X$ measurements on this bench alone do not provide such a complete family. Commutation alone would not supply it either. The remaining physical question is what picks out the family of operations.

For a different experiment inherit the schedule above, replacing isolation during $[1,2]$ by a calibrated controlled flip from A to B, with a gate active for that interval. It maps the alternatives to $|\pm\rangle_A|0\rangle_B$, where $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Use the same local heads and transmission times. The inspector, given the modified calibration at 0, uses A's sign alone at 4. One final record now suffices because the intervening operation involved both sites.

## What would have to be recovered?

Four questions recur. Which constraint or relationship holds? Which alternatives could a given part discriminate? What response occurred during the stated interval? What can the asking reader establish from the records that survive until its deadline? A yes to one does not settle the others. The [uniform field][field] also tests a standing constraint without a specified comparison occurring inside the target.

For a fixed family of histories $H$, let each allowed procedure $\pi$ have record law $p_\pi(\cdot\mid h)$ by its deadline. For mutually exclusive interventions take $h$ to specify the common preparation and mechanism, with a separate outcome law for each procedure. No joint outcomes of incompatible procedures are assumed. Define

$$
h\sim h' \quad\Longleftrightarrow\quad
p_\pi(\cdot\mid h)=p_\pi(\cdot\mid h')\quad\text{for every allowed }\pi.
$$

Even if every equivalence class is a singleton, the calculation returns a distinction among candidate histories. Where did the list of parts come from? If the procedures were specified as “touch part 1” and “read part 2,” the list was in the input.

“Each part reads something” and “each relationship can be read by one of its participants” quantify over different things. Even the first claim would leave room for relationships invisible to every individual part. Neither claim follows from the hammer or Bell pair.

A possible starting point is the set of physically available operations, their sites, orders, compatibility and records. Ask which units that structure singles out up to transformations preserving all those data. This gives a concrete way to investigate the apparent regress. A part need not first be certified by another reader that must itself be certified. The cost is to justify the physical operations and sites independently of the parts one hopes to recover.

## One button and four lamps

Here is a limited result in both directions. An allowed operation picks out one grouping. Complete discrimination of the four preparations still leaves other physically grounded groupings available.

An inspector $R$ at the console over $[0,4]$ knows the clock, trial ID, button rule and four-symbol lamp code from 0. She must recover the initial setting at 4. A technician over $[0,1]$ sets any of four detents under a cover. The selector, button, supply, wiring, mounting strips, lamps and optical receiver span $[0,4]$. At 1 the inspector records her choice of hold or press. Hold leaves the detent unchanged. Press exchanges $0\leftrightarrow2$ and $1\leftrightarrow3$ by 2. At 2 the supply pulses the selected lamp through its feed and return. Light reaches the receiver during $[2,3]$. Its initially blank store keeps the symbol and ID. At 4 the inspector checks the ID and inverts the recorded choice. Either operation is its own inverse.

The following construction is a premise about the build. No wiring diagram or current record reaches the inspector.

| Lamp | Mounting strip $r$ | Feed $c$ | Return $d$ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 0 | 1 |
| 3 | 1 | 1 | 0 |

Here $d=r\oplus c$. Either $(r,c)$ or $(r,d)$ uniquely locates the selected lamp. All allowed operations and reports translate exactly. Yet press changes only $r$ in the first pair and both values in the second. Relabeling values or exchanging factors preserves the number changed. No symmetry preserving the named button carries the first pair of partitions to the second.

The button's orbits $\{0,2\}$ and $\{1,3\}$ recover the feed grouping as a partition of the codes. The physical claim that these are common feeds needs the wiring premise. With the same console table, a different wiring could group the lamps differently. If such alternatives enter the question, the inspector no longer distinguishes all candidate histories.

Thus the response structure can single out a grouping without supplying its material interpretation. These are divisions by role. No independent control of each coordinate or unique decomposition into material components has been shown. Compare the stronger assumptions behind [recovery from elementary moves][moves].

## A positive result and its limit

With a suitable force law, [sixteen settings of two external handles](2026-12-15-two-hidden-spring-extensions.md) determine two unknown directions of internal extension, up to scale and order. The model assumes a separate cubic restoring contribution in each direction. With three such contributions there are examples in which even the whole static force law cannot fix the directions. This is a limited result about identifying roles under a stated law. It neither assumes independent handles on those roles nor reconstructs their material histories.

## Next test

Return to the [two pendulums][parts]. Begin in the linear regime. Give the same preparations, free evolution, handles and timed readouts in bob and normal-mode coordinates. Distinct frequencies can single out modes. To recover the bobs from the motion alone, try retaining nonlinear terms and state what coupling law is being assumed. Translate the operations as well as the state. Which units are picked out by the handles, which by the evolution, and which by both? Adding a second handle is a change of apparatus. Merely renaming coordinates cannot supply one.

The four lamps admit inequivalent pairs of roles at a fixed console. Would an independently justified family of internal procedures single out a unique division for a specified physical purpose? A positive reconstruction must say how much physical structure it took as given. Neither the hammer nor the Bell pair settles that stronger question.

See [Q01][q1], [Q07][q7] and the [distinction between warrant and character][character].

[ibm]: https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/density-matrices/multiple-systems
[visits]: 2026-12-14-intermediate-disturbance.md
[field]: 2026-12-15-what-can-adjoin-a-field.md
[parts]: 2026-12-13-must-a-part-be-accessible.md
[q1]: open-questions.md#q01-parts-and-extents
[q7]: open-questions.md#q07-readings-inside-a-whole
[character]: 2026-12-15-what-complete-character-commits-us-to.md
[moves]: 2026-12-13-must-a-part-be-accessible.md#which-parts-can-the-elementary-moves-reveal
[zll]: https://arxiv.org/pdf/quant-ph/0308043#page=1
