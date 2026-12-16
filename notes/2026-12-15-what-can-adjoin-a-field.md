---
title: "What can adjoin a field in an empty region?"
date: "2026-12-15"
status: open
tags: [parts, constraints, evidence]
---

# What can adjoin a field in an empty region?

**A lower magnetic flux fixes which upper and side fluxes can coexist with it.** The exclusion follows from a physical law even when no apparatus measures any of the three. The author's provisional judgment is that a difference in physically admissible continuations, compared on common terms, can suffice for a difference in the relational organization of the lower part. The inference from the whole's constraint to the part's constitution is the step under review.

## What the inspector knows

Use ideal classical electromagnetism in flat spacetime. A technician $T$ over $[-3,-2]$ selects one of two calibrated currents. The exterior spherical current sheet and supply $K$ over $[-3,4]$ latch the setting and trial ID. The [azimuthal surface current](https://www.physics.ox.ac.uk/system/files/file_attachments/examples.pdf#page=19) is proportional to the sine of polar angle. Allow propagation and settling by 0. The two preparations give uniform magnetic fields of strengths $B$ and $2B$ along the same axis, $B>0$, with zero electric field in the interior. Use the same geometry, laboratory time slices and units in both cases.

The target $U=V\times[1,2]$ is the field in an open ball of radius $r$ strictly inside the sheet. No material probes, marked circles, comparison devices or new memory stores are installed in $V$. An inspector $R$ outside $U$ over $[0,4]$ retains the calibration, clock, trial ID and grounds for stability and absence of interference from 0. At 2 she cannot distinguish the two settings. An exterior display and optical link over $[2,3]$ deliver the latched setting and ID at 3. At 4 she can check the ID and infer the strength conditional on those grounds. This is evidence from the source of the field. No interior surface sent her a report.

The following comparisons use the same interval and add no encounters. A surface is a choice of region for evaluating a field quantity. Whether that choice picks out a physical part is at issue.

## The cylinder

On each laboratory slice choose a cylinder inside $V$ parallel to the field, with end area $S$ and height $d$. Let $L,T_+$ be the bottom and top fluxes, both oriented upward, and $W$ the outward flux through the curved side. The [magnetic flux law][flux] gives

$$
T_+ + W = L.
$$

With zero net side flux the uniform histories supply the diagonal entries.

| Lower flux | Upper $BS$ | Upper $2BS$ |
| --- | --- | --- |
| $BS$ | Compatible | Excluded |
| $2BS$ | Excluded | Compatible |

The two preparations alone could only supply two examples. The law excludes the crossed pairs even if we allow other smooth fields in between. There is no time order from bottom to top in the equation.

Allow the side flux to vary. For a fixed $L$ the possible pairs are

$$
C(L)=\{(t,w):t+w=L\}.
$$

Necessity follows from the flux law. For sufficiency within the mathematical family of smooth static vacuum solutions, put the lower end at $z=0$, set $b=L/S$ and $g=(t-L)/(Sd)$, and take

$$
\mathbf B=(-gx/2,-gy/2,b+gz),\qquad \mathbf E=0.
$$

The divergence and curl vanish. The upper flux is $t$ and the side flux is $-gSd=L-t$. These extensions need not be selectable by the original technician. No one performed a splice.

Two distinct lower fluxes thus have disjoint sets of joint continuations. Their projections onto the upper flux alone are both the entire real line. In the original two uniform preparations the upper flux alone *does* distinguish them. Switching the family of alternatives midway would reverse the verdict.

An integrated flux also differs from specifying the entire field in an open lower volume. In a connected region of smooth static vacuum fields, vanishing curl and divergence imply that each component is harmonic. Exact agreement throughout a nonempty open volume fixes the field throughout that connected region by [analytic uniqueness, Theorems 1.27–1.28][analytic]. This result provides neither an error bound for finite measurements nor a claim about arbitrary time-dependent solutions.

## What the calculation proves

Let $C(x)$ be the complementary restrictions compatible with a local state $x$ under a fixed interface, laws and correspondence, as in [Note M][extensions]. Suppose a description identifies $x$ and $x'$ although some common $y$ belongs to exactly one of $C(x),C(x')$. A procedure given only that description and $y$ must return the same answer twice. It cannot decide compatibility correctly both times. Any extra interface datum needed to repair the procedure belongs in its input.

That is a sufficiency requirement for a description used in composition. To count the distinction as part of *local organization* takes the additional premise stated at the start. Rescaling the entire field preserves the matching law. Replacing only one restriction while keeping a common complement fixed poses a different question. The physical grounds for matching the complements matter. Equal continuation sets on a limited family do not prove physical identity.

## What the circles add

Keep the same ball and choose a charge convention $q>0$. For a planar circle of signed projected area $A_\perp$, the [electromagnetic phase factor, Eq. 15.34][phase] in a uniform field of strength $b$ is

$$
H_b=\exp(iqbA_\perp/\hbar).
$$

No wave travels on the circles in this experiment. The phase convention brings in a coupling law and scale. The source-free classical equations alone do not select them.

On a constant laboratory time slice, are there two concentric, coplanar circles of unequal positive radii, common orientation and winding number one that have the same phase other than 1? Such a pair exists exactly when $b\pi r^2>h/q$, where $h=2\pi\hbar$. The projected annulus must contain at least one flux period and has area strictly less than $\pi r^2$. Conversely, when there is room, choose perpendicular disks whose areas differ by one period divided by $b$, with a small positive inner area below that step.

For $qBA/\hbar=\pi/2$ and $3A<\pi r^2<4A$, areas $A$ and $3A$ give $(i,-i)$ in $B$ and $(-1,-1)$ in $2B$. Quantifying over all such circles removes the choice of particular marks. The size of the ball, geometry, slicing and charge convention still matter. A change of radius can erase this witness while the cylinder argument survives.

An analyst can encode an idle label in an exponential and reproduce those two rows. Even a formal connection with a composition law can do that. The electromagnetic phase has independent grounds in charged-matter dynamics. That gives reason to use the law in a calculation. It leaves open what physical status to give the unmarked circles themselves.

One check on a proposed replacement quantity is to try it beyond uniform fields. For fixed $B_0>0$, the vector $|\mathbf B|\mathbf B/B_0$ has divergence $bg/B_0$ at the origin of the displayed field for $b>0$. It fails the same flux law when $g\ne0$. This rejects using that expression unchanged as magnetic flux density. An invertible change of variables with all laws translated is a different proposal.

## What remains open

The inspector's inference, the constraint on the whole and the proposed criterion for a part have different grounds. A static solution alone does not specify an encounter in which one face registered another. Calling a field region a reader would require identifying the alternatives, response, interval and physical coupling. See [the path between emitter and receiver][path], [the test with two qubits][parts] and [Q03][q3].

[flux]: https://www.feynmanlectures.caltech.edu/II_01.html
[analytic]: https://axler.net/HFT.pdf#page=29
[phase]: https://www.feynmanlectures.caltech.edu/II_15.html
[extensions]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#spring-extensions
[path]: 2026-12-15-what-keeps-the-gate-open.md#resolving-an-interaction-into-a-path
[parts]: 2026-12-15-can-readings-pick-out-parts.md
[q3]: open-questions.md#q03-physical-relationships
