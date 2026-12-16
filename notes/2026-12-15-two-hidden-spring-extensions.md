---
title: "Can the forces at two handles reveal two hidden extensions?"
date: "2026-12-15"
status: open
tags: [parts, reading, constraints]
---

# Can the forces at two handles reveal two hidden extensions?

**A limited positive result.** In one ideal model, a finite table of readings at the handles determines two hidden directions of extension. No handle need move just one spring. The argument assumes a form of the force law. It cannot tell us how many pieces of material implement that law.

## The inspector's contract with the bench

An inspector over $[0,17]$ can set two *external* displacements $u=(u_1,u_2)$ and obtain the two forces needed to hold them. Her question at 17 is which linear combinations of the handle positions give the hidden extensions, up to scale and order. She has the force and displacement calibrations, clock, run counter, allowed range and model assumptions at 0. She has no view of the linkage or its ratios.

Handles, stops, ideal linear linkage, elastic elements, two force meters and their readout span $[0,16]$. In each slot $[j,j+1]$ for $j=0,\ldots,15$, the inspector sets the handles, waits for equilibrium, then copies both meter readings with the setting and slot number before the next move. Assume the settling and transit fit in each slot, the linkage stays fixed, and equilibrium has no dependence on the preceding setting. She retains the table and applies the same rule over $[16,17]$. We idealize exact readings and arithmetic. A real test would need error bounds.

Let the two hidden extensions be $x=Mu$ for an unknown invertible real matrix $M$. Write its rows as $m_i^\mathsf T$. On the allowed range assume a linear elastic term and two separate cubic restoring terms. For a lossless linkage, work at the ports gives the holding force

$$
F(u)=K u+M^\mathsf T
\begin{pmatrix}
\beta_1 x_1^3\\
\beta_2 x_2^3
\end{pmatrix},\qquad \beta_1,\beta_2>0 .
$$

Here $K$ is an unknown positive definite symmetric matrix in handle coordinates. The model permits a common linear coupling. The cubic terms are the derivatives of $\sum_i\beta_i x_i^4/4$ with respect to the handles. Other nonlinear couplings are excluded by hypothesis. The devices at the two ports are given. The directions $m_i$ are not.

## A finite reconstruction

Use handle units small enough to fit every setting. Let $e_1,e_2$ denote the two unit settings. Record $F(\pm e_j)$ for both axes. For each $v=e_1,e_2,e_1+e_2$, also record $F(v\pm e_j)$ for each axis. That is sixteen slots including repeats. Construct the two columns of a matrix $D_v$ by

$$
D_v e_j=\tfrac12\big[F(v+e_j)-F(v-e_j)-F(e_j)+F(-e_j)\big].
$$

Expanding the cubes cancels the linear term and gives

$$
D_v=M^\mathsf T\operatorname{diag}\big(3\beta_i(m_i^\mathsf T v)^2\big)M.
$$

The sum $S=D_{e_1}+D_{e_2}$ is positive definite. Hence

$$
D_v S^{-1}
=M^\mathsf T\operatorname{diag}
\left(\frac{(m_i^\mathsf T v)^2}{\|m_i\|^2}\right)
(M^\mathsf T)^{-1}.
$$

When the two eigenvalues differ, the two right eigenlines are precisely the directions of the rows of $M$ written as columns. Use the first of the three settings with a split. There must be one. Equality for all three would make the two normalized quadratic forms agree on $e_1,e_2,e_1+e_2$. These values determine a symmetric two-by-two matrix. The normalized outer products would be identical, forcing the two rows to be parallel, contrary to invertibility.

For example, if the hidden extensions are the sum and difference of the handle positions, either axis alone gives equal eigenvalues. The setting $(1,1)$ gives eigenvalues 2 and 0. The third setting has a job that neither single-axis setting can do.

This finite argument uses the familiar [simultaneous diagonalization idea in tensor recovery, pp. 5–7][tensor]. It is a model calculation, with no claim of priority or experimental validation.

## A third direction can destroy uniqueness

Keep the ports, readout, procedure, time intervals and memory above. Change the inspector's model at 0 to allow three equal cubic terms in directions $n_k$ at angles $\theta+k\pi/3$ for $k=0,1,2$. The three extensions are constrained linear combinations of the same two handle positions. Keep the same external $K$. The fourth-power part of the energy is independent of $\theta$ because

$$
\sum_{k=0}^{2}(n_k^\mathsf T u)^4=\tfrac98\|u\|^4.
$$

Indeed $\cos^4 t=(3+4\cos 2t+\cos 4t)/8$ and both oscillating terms sum to zero. Taking the gradient gives the same force at **every** setting for every angle. For example, rotating the hidden directions by 15 degrees changes the three extension functions against the fixed handles. No permutation, sign or scaling of the three rows accounts for this rotation. The inspector cannot determine that angle even from the complete static force law. An instrument reporting an individual extension would change the comparison.

This is a failure of reconstruction in the enlarged class. It does not assume that two arrangements with the same forces must be physically equivalent. It also does not claim the three-direction example fits the original two-direction data.

## What was put in and what came out?

- With only the linear response $Ku$ and an unrestricted internal stiffness matrix, every invertible choice of $M$ can reproduce the data by using internal stiffness $M^{-\mathsf T}KM^{-1}$. A choice of modes or a diagram of the handles would require additional grounds for identifying the individual extensions.
- In the cubic model, each nonzero row scaling can be absorbed into the corresponding coefficient by dividing it by the fourth power of the scale. Order, sign and absolute extension scale remain undetermined. Replacing one element by parallel elements whose coefficients add gives another reason the material inventory is out of reach.
- The same rule can be checked at further settings against its predicted force law. A singular $S$, or the absence of a common pair of eigenlines when the test requires them, defeats the stated ideal assumptions. Agreement for a finite table does not exclude a different mechanism outside the model.

The inspector can thus recover physically motivated coordinates from responses of a whole under strong premises. The experiment supplies no reading by either spring of the other's identity. The open question for [parts and mutual readings][parts] is how far the premises can be weakened. In particular, can the internal couplings justify a choice of operations that is supplied here by two external handles?

[tensor]: https://theory.stanford.edu/~tim/s17/l/l10.pdf#page=5
[parts]: 2026-12-15-can-readings-pick-out-parts.md
