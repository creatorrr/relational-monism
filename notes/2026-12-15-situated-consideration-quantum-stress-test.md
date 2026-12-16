---
title: "Stress-testing situated consideration in quantum theory and AQFT"
date: "2026-12-15"
status: open
tags: [quantum, reading, evidence, parts, foundations]
---

# Stress-testing situated consideration in quantum theory and AQFT

**Takeaway.** The [rules of consideration and exact restriction calculus][core] are usable independently of the four philosophical claims. The elementary mathematics survives in its proper domain. Stronger interpretations fail: semantic recoverability is not an available reading; independent tensor factors and unrestricted local measurement cannot be presumed; contextual records need not glue into a classical value assignment; and no reader's warrant exhausts reality merely by definition. AQFT sharpens the need for independently specified organization, extent, comparison and warrant. It does not by itself settle any of the four philosophical claims.

This is a research audit, not an AQFT construction of consciousness or a proof of a conjecture. It builds on [Chapter 30][quality], [Note M][note-m], the [thought-experiment guide][guide] and Q01–Q11 in the [research agenda][agenda]. The manuscript already warns against joint assignments of outcomes of incompatible unperformed quantum measurements. Several problems below arose in the proposed extension to a general calculus, rather than in the author's three rules. References are linked to the relevant original works or reviews; short deductions are supplied explicitly. No general interacting QFT model, detector simulation or formal proof-assistant verification is claimed.

## 1. Type-check the candidate space and the claim

A set H of quantum states, preparations or rival quantum theories is unproblematic. A Boolean claim about a preparation can be a subset $E\subseteq H$. This does not make E an effect in the quantum theory, or give a single sample from every measurement distribution.

Separate the types:

| Object | Meaning |
| --- | --- |
| $h\in H$ | Candidate preparation, state, history specification or theory |
| $E\subseteq H$ | Claim about the candidates in a declared Boolean fragment |
| $\mathcal A(U)$ | Algebra associated with a region U in a specified AQFT model |
| $\omega$ | A state, i.e. a positive normalized linear functional in the unital C*-algebra setting |
| $F\in\mathcal A$, $0\le F\le1$ | Effect for a binary quantum outcome |
| $d$ | Whole permitted measurement or adaptive protocol |
| $P_h^d$ | Classical record law for that protocol |
| $y\in Y_d$ | One available record |

A quantum state need not assign simultaneous sharp values to all observables. A state on an algebra is not a hidden classical configuration of its incompatible measurements. A self-adjoint operator represents an observable in the usual bounded formulation; the full algebra, not its self-adjoint part, is closed under arbitrary multiplication. For self-adjoint A and B, $(AB)^*=BA$, so AB is not necessarily self-adjoint. Unbounded quantum fields require their domain/smearing or a suitable bounded observable formulation. A pointwise variable at a mathematical point is not automatically a bounded local observable.

The sheaf-theoretic contextuality result of [Abramsky–Brandenburger][contextuality] concerns empirical models on specified measurement covers. The existence of compatible marginal outcome distributions across contexts need not entail a single global noncontextual assignment/distribution reproducing them. Do not confuse this with the existence of a quantum state on an algebra, or with the quantum marginal problem. Nor does it rule out all hidden-variable theories. The calculus can start from context-indexed protocols without a common valuation of all incompatible measurements.

For scenarios with controllable observers, [Bong et al. (2020)][friend] also constrain the joint assumptions of locality, freedom/no-superdeterminism and absoluteness of observed events. A record attributed within one observer's description is not automatically an event in every jointly considered observer's account. As Chapter 30 already states, interpretations disagree about which premise to relinquish. The four claims and our three rules do not force that choice.

## 2. Single-copy quantum discrimination: a finite counterexample

**Situation.** A preparation apparatus delivers one qubit at a designated interface to a receiver's apparatus. Between preparation and receipt, use ideal identity evolution. At receipt the apparatus may implement any qubit POVM and retain one outcome; the reader knows the two preparations and their equal prior probabilities, but not the actual label and has no second copy or later source access. The relevant extent is the preparation, transmission, measurement interaction, record and decision; the model does not identify the reader with the preparation apparatus. The set of POVMs is an idealized resource, an upper bound if actual apparatus implements fewer.

The two possible states are

$$
\rho_0=|0\rangle\langle0|,\qquad
\rho_1=|+\rangle\langle+|,\qquad
|+\rangle=(|0\rangle+|1\rangle)/\sqrt 2.
$$

They have different probability profiles on the qubit effects. For the full-profile description $\pi(\rho)=(\operatorname{tr}(\rho F))_F$, the two distinct state functionals are distinguishable as mathematical descriptions. But this profile is not a single record of the receiver.

**Calculation.** In the Z basis,

$$
\Delta=\rho_0-\rho_1
=\frac12\begin{pmatrix}1&-1\\-1&-1\end{pmatrix}.
$$

Its eigenvalues are $\pm1/\sqrt 2$, so $\|\Delta\|_1=\sqrt2$. For equal priors and a binary decision effect $0\le F\le 1$ designating guess 0, success is

$$
p_{\mathrm{succ}}(F)=\tfrac12[1+\operatorname{tr}(F\Delta)].
$$

The largest trace is the sum of positive eigenvalues of $\Delta$; the positive spectral projector attains it. The optimal forced-answer error is

$$
p_{\mathrm{err}}^*=\frac12(1-1/\sqrt2)\simeq0.1464466.
$$

This is the elementary binary Holevo–Helstrom calculation (see [Watrous][watrous], §3.1). A receiver with a smaller operation set cannot do better. Unambiguous discrimination with a possible inconclusive outcome is a different task, and additional copies enlarge the protocol. Neither is granted by the full mathematical state description.

**Correction.** The restriction factorization theorem gives semantic recoverability only. Distinct probability profiles, single-trial conclusive records, and a guaranteed available decoding protocol are distinct. In the stochastic calculus define risk, priors/loss or error/coverage, and feasible complete protocols. For example, an exact binary decision needs an available effect with probability 1 in all affirmative candidates and 0 in all negative ones. More generally use a declared controlled-error decision requirement. An infimum of error equal to zero is not automatically an attained zero-error protocol.

## 3. Quantum process composition: records omit disturbance

**Situation.** A qubit, first measurement apparatus, outcome register and second Z-measurement apparatus. The first interface acts during interval $J_1$, the label y is retained, and the second apparatus contacts the qubit during later $J_2$. The reader has both labels at a later answer event and knows the two candidate instruments. The second measurement is an admitted operation and the preparation, instrument choice, record continuity and trial pairing are stipulated.

For $P_y=|y\rangle\langle y|$ compare the completely positive, trace-nonincreasing Schrödinger-picture outcome maps

$$
\mathcal I_y(\rho)=P_y\rho P_y,\qquad
\mathcal J_y(\rho)=\operatorname{tr}(P_y\rho)|+\rangle\langle+|.
$$

Each family sums to a trace-preserving channel and gives the same initial outcome law $p_y=\operatorname{tr}(P_y\rho)$. However, for the later Z result z,

$$
P_{\mathcal I}(y,z)=p_y\mathbf 1_{z=y},
\qquad P_{\mathcal J}(y,z)=p_y/2.
$$

The probability of equal records is one versus one half. The first record's law alone cannot distinguish the instruments or be used as a complete input to a composition rule. The two instruments have different state updates and need different physical implementations. This example is finite-dimensional, not a demonstration that these operations are implementable as sharply localized QFT instruments.

**Correction.** A probability kernel suffices at the boundary of a complete declared experiment, not for arbitrary composition. Use quantum instruments, channels or process descriptions with memory as appropriate. Even a classically recorded outcome does not make the entire physical process classical. If a reader can also probe an auxiliary system entangled with the source, the permitted extension of the protocol must be specified, not inferred from a reduced channel.

## 4. AQFT: restrictions without presumed tensor factors

In a Haag–Kastler-type setting on a specified spacetime M, consider a net of local unital C*-algebras (or represented local von Neumann algebras under specified hypotheses). Isotony provides inclusions

$$
V\subseteq U,\qquad
\iota_{VU}:\mathcal A(V)\hookrightarrow\mathcal A(U).
$$

A state on $\mathcal A(U)$ restricts by

$$
r_{UV}(\omega)=\omega\circ\iota_{VU}.
$$

The restrictions compose and give the exact set-based calculus on state functionals, for that net and state class. In categorical terms the algebra net is covariant for region inclusions, while state restriction is contravariant. Neither arrow specifies signal direction or a measurement operation. Locally covariant QFT makes the allowed spacetime embeddings and background causal/orientation data explicit; see [Brunetti–Fredenhagen–Verch][bfv].

### The type-III obstruction and the split property

In broad classes of continuum models, local von Neumann algebras for suitable regions and states/representations are type III, often hyperfinite type III_1. See [Witten][witten] and [Fewster][split]. Do not assume every model or every region satisfies those properties.

The usual exact tensor-factor picture for a sharp region,

$$
\mathcal H=\mathcal H_U\otimes\mathcal H_{U^c},\qquad
\mathcal A(U)=B(\mathcal H_U)\otimes 1,
$$

would make its local algebra type I, contradicting type III in the above cases. This does not preclude a density operator representing a normal state in an ambient Hilbert space representation; it precludes the general interpretation of the sharply localized algebra as the full algebra of an independent Hilbert factor with its usual intrinsic trace/partial-trace construction. The state restriction remains well-defined. Finite-dimensional tensor-factor cumulants and trace-norm formulas in the book are valid in their stipulated models; extending them requires identifying the corresponding algebraic structures and independence conditions. A cutoff, lattice model or split inclusion changes the assumptions.

Under the split property a suitable nested pair with a buffer admits

$$
\mathcal A(U_1)\subset\mathcal N\subset\mathcal A(U_2)
$$

with $\mathcal N$ a type I factor (represented von Neumann algebras). This supports tensor-product-like independence of the inner algebra and a suitably separated external algebra, including product-state constructions under the corresponding hypotheses. It neither proves that an arbitrary such factor is unique nor grants a real reader independent control or the energy to prepare all such states. Spacelike commutativity alone is weaker than split independence. See [Fewster's expository treatment][split] and [curved-spacetime split result][split-curved].

**Implication for rule 1.** The question "which organizations and interaction points?" is prior to, and does not assume, a product of independently preparable objects. A net and embeddings are natural additional structure for a QFT instance. Joint states and interactions must be specified at their proper extent. A point of interaction can be a compactly supported coupling region rather than a spatial point or an instantaneous local operation.

### No universal preferred subsystem, state or background

Isotony and a net on a fixed background do not establish a general theory of individuation. In locally covariant models, embeddings are required to respect the relevant causal and geometric structure, including orientation/time orientation in the usual category; that orientation is input, not derived by our calculus. Results about dynamics across varying backgrounds and the absence of general covariant preferred-state choices under certain hypotheses belong to the particular class of theories, not to a universal definition of organization. See [Fewster–Verch on dynamical locality][dynamic]. AQFT on fixed or prescribed curved backgrounds is not a solution to quantum gravity. A theory with dynamical spacetime needs its own localization and equivalence conditions; do not extrapolate region labels uncritically.

## 5. Physical measurement in AQFT: localization is not access

**Proposed consideration.** Specify a system field net $\mathcal A$, a probe field net $\mathcal B$, their initial states $\omega,\sigma$, the coupled theory with compact coupling support K, and a reader that has the probe outcome in a specified out-region. Include the preparation and calibration extents, allowed controls, transport/retention and the answer occasion. The scattering construction below assumes the initially uncoupled combination and a prepared product state for this example. It does not assume arbitrary sharp-region tensor factors of the single field.

In the Fewster–Verch local measurement framework, a scattering morphism $\Theta$ and probe preparation induce a completely positive unital map

$$
\varepsilon_\sigma(B)
=(\mathrm{id}\otimes\sigma)\bigl(\Theta(1\otimes B)\bigr).
$$

For a probe effect B, its outcome probability is

$$
(\omega\otimes\sigma)\bigl(\Theta(1\otimes B)\bigr)
=\omega(\varepsilon_\sigma(B)).
$$

The morphism here relates out-observables to in-observables. It is not a signal propagating toward the past. The coupled theory and comparison of in/out descriptions supply the physical interpretation. Induced system observables may be localized in suitable open connected causally convex neighbourhoods containing the causal hull of K, subject to the paper's assumptions; the system observable's localization is not the same extent as the reader's subsequent probe readout. A compatible pair of probe measurements can induce unsharp system observables; do not infer arbitrary simultaneous sharp measurements of the system.

These are constructions of [Fewster–Verch (2020)][fv], especially §§3.1–3.4 (Theorem 3.3 on localization, Theorem 3.5 on composition). Under the specified causal-factorization condition and independent initial probe preparations, the pre-instruments for suitably causally ordered couplings compose consistently; for causally disjoint couplings both orders agree. This supplies a concrete physical composition rule rather than assuming that all operations commute or all separately described experiments can be combined. [Bostelmann–Fewster–Ruep][impossible] show why naive relativistic extensions of idealized state-update/measurement rules can admit signalling and why the physical apparatus restrictions matter.

**Correction.** $A\in\mathcal A(U)$ gives an algebraic localization in the model. It does not grant a specified reader an implementation of a measurement of A within U. Conversely, a reader may infer a nonlocal feature from physically available evidence without directly measuring a sharp nonlocal observable. Use the separate degrees-of-freedom and feasible-protocol fields of rule 2. Conditional state assignments are not by themselves physical collapse signals or autonomous processes.

## 6. A Reeh–Schlieder limitation on exact local certificates

**Situation.** Fix a QFT satisfying the relevant vacuum Reeh–Schlieder/separating conditions for a bounded local region U (e.g. a suitable Minkowski double cone with a nontrivial spacelike complement in the standard vacuum representation). The source alternatives include the vacuum state and some other admitted state on the same algebra. A prepared detector has a specified local coupling and later record readout; the induced click effect F belongs to $\mathcal A(U)$ in this representation. The same apparatus/induced effect and preparation conditions are used across source alternatives. The reader has the click record and knows the calibration/model but not the source label; no additional ground excludes the vacuum. The full extent includes preparation, coupling, probe readout and memory. U is the induced observable's localization, not a claim that the reader's entire history lies in U.

**Conditional deduction.** Suppose the vacuum vector $\Omega$ is separating for $\mathcal A(U)$. Then for an effect $0\le F\le 1$,

$$
\omega_0(F)=\langle\Omega,F\Omega\rangle=\|F^{1/2}\Omega\|^2.
$$

If $\omega_0(F)=0$, separation and closure under positive square root give $F^{1/2}=0$ and thus $F=0$. Every state gives a zero effect probability zero. Therefore no nonzero local effect in this class provides a click with zero vacuum probability and nonzero probability in another state. The same reasoning for $1-F$ rules out a nontrivial effect guaranteed to click in the vacuum. More generally a faithful restricted state cannot assign zero probability to a nonzero positive effect. The hypotheses can be motivated by Reeh–Schlieder cyclicity for a spacelike complementary algebra and locality (if $A\Omega=0$, then $AB\Omega=0$ for commuting complementary B; a dense complementary orbit implies A=0). See [Witten][witten] for the background.

This is a specific obstruction to a perfect one-record certificate of "not the vacuum" for an experiment whose induced effect is local as stated. It does not say every detector clicks in the vacuum in every idealization, all states have identical statistics, every effect is experimentally implementable, or no useful particle evidence exists. A nonlocal asymptotic detector, an apparatus with different ancillary preparation or an extended protocol not represented by such an effect falls outside the argument. Distinguish nonzero false-affirmation probability from large false-affirmation probability. Reeh–Schlieder approximation statements are also not a permission for deterministic remote control: postselection, probabilities, resources and communication must be included. A density theorem alone says nothing about whether a reader can perform the approximating operations within a budget.

**Implication.** Exact semantic exclusion and controlled-error evidential support need different standards. If "establishing" in readership means conclusive certainty, its range may be very narrow even in ordinary QFT. This is not a counterexample to readership's necessity assertion: a missing exact warrant is not a warrant without a reading.

## 7. Extent and gluing: finite and field-theoretic checks

### Compatible restrictions may have no extension

Consider three abstract qubit factors and the analyst's proposed marginals, not two simultaneously performed preparations: $\rho_{AB}=|\Phi^+\rangle\langle\Phi^+|$ and $\rho_{BC}=|\Phi^+\rangle\langle\Phi^+|$. Both agree on B, where the state is $I/2$. The claim at issue is existence of a joint state on the stated three-factor extent with both marginals; the analyst has the two state specifications and ordinary finite-dimensional quantum theory as grounds, not a joint experimental record. No actual common preparation/coupling of these marginals has been supplied.

A positive joint state with pure AB marginal has support in the one-dimensional AB support tensored with C: the positive operator has zero weight on the complementary AB subspace, hence no support there. It must have the form $|\Phi^+\rangle\langle\Phi^+|_{AB}\otimes\tau_C$. Its BC marginal is $I_B/2\otimes\tau_C$, not a Bell state. Thus agreement on overlaps fails to ensure a global extension.

For multiple extensions, compare the Bell states $\Phi^+$ and $\Phi^-$ on AB: each singleton is $I/2$, but the joint $X\otimes X$ expectation is +1 versus -1. A reader with only singleton tomography cannot infer the joint value from those marginals. A joint comparison with appropriately paired outcomes can distinguish it; its implementation and extent are extra. This is a marginal consistency/information problem, not by itself the contextuality no-go theorem of §1.

### All compatible local information is not the same as a few marginals

There is a useful converse qualification. Suppose a common quasi-local C*-algebra is the norm closure of a directed union of local algebras. If two states agree on every algebra in that generating union, they agree on its dense subset. Continuity of the bounded state functionals extends equality to the whole quasi-local algebra. This is equality of states on that specified algebra, not equality of all ontological facts. The argument does not follow from agreement on a few single-region marginals, or merely isomorphic individual algebras. Comparisons of sectors, different theories and different nets require their own correspondences.

### The time-slice axiom is not a reader's time slice

When a theory obeys the time-slice axiom, an appropriate Cauchy embedding induces an algebra isomorphism (see [BFV][bfv]). A suitable neighbourhood of a Cauchy surface can thus carry the corresponding algebraic state/dynamical specification. This is not a finite observer's tomography, an available instantaneous measurement of all observables, or an account of all evidential provenance. Restricting a mathematical description, reconstructing it via a time-slice isomorphism and physically acquiring records are distinct operations.

A reading can have a brief coupling, an extended region of induced-observable localization, preparation and boundary conditions in a larger region, a separate later answer event, and an indefinite prior calibration history admitted as grounds. Specify them separately. A mathematical extent may have no canonical minimum. Additional spacetime extent need not improve access at fixed resources, and an apparatus can erase information during an extended wait. The monotonicity proof in [the core note][core] concerns genuine semantic refinements only.

## 8. Global structure, gauge and a candidate definition of organizational comparison

AQFT helps stress-test **thin** descriptions of organization, not the exhaustiveness conjecture without a definition of organization.

- A fixed algebra can have different states. Even if its multiplication and commutators match, expectations and joint correlations can differ. A specification of organization using only the abstract operator algebra is therefore too thin to distinguish these states within the model.
- Isomorphism types of individual local algebras are likewise too coarse. Where many local von Neumann algebras are hyperfinite type III_1 factors, abstract isomorphism of one such factor does not preserve the net inclusions, geometry, symmetry action, state, localization or dynamics. One must compare the *structured net*, not just a list of isomorphism classes. A unitary relation may be a change of physical state relative to the same apparatus or a passive redescription of the whole arrangement; stipulate which.
- Local pointwise data may omit topological relations. On an appropriate nonsimply connected domain, a flat gauge potential can have nontrivial loop holonomy even where its curvature vanishes. In an Aharonov–Bohm comparison include the charged probe, paths, field/background, reference and recombination apparatus, source alternatives and the retained interference records from preparation through recombination. In units with constants shown explicitly, the Abelian phase is $\exp(iq\oint A/\hbar)$ when A is the appropriate vector-potential one-form and q the charge. Locally equal curvature need not fix this loop phase. This does not imply a local signal or a hidden intrinsic property. [Dappiaggi–Ruzzi–Vasselli][ab] give an AQFT account of topological charged sectors. Do not identify this with a pair of states agreeing on every observable of a common generating quasi-local algebra; that would contradict the continuity argument above. The comparison here omits loop/transport or sector information.

As a provisional **description scheme**, a QFT instance of Chapter 30's $(\mathfrak A,\omega,\mathfrak D,\iota)$ might retain a net with its embeddings, states or representations at the relevant extent, dynamics and background structure, and admitted coupling/operation specifications. Topological and superselection data may enter where relevant. Specify what comparison of those data counts as the same physical form. For an allowed region correspondence f, a candidate isomorphism family $\alpha_U:\mathcal A(U)\to\mathcal A'(f(U))$ should at least respect the inclusions, e.g.

$$
\alpha_U\circ\iota_{VU}=
\iota'_{f(V)f(U)}\circ\alpha_V,\qquad
\omega'\circ\alpha_U=\omega\ \text{on }\mathcal A(U)
$$

when comparing states with that correspondence; preserve the other explicitly selected structure as well. This is a testable criterion of a particular modeled equivalence, not yet a necessary and sufficient criterion of physical identity. It may be too strong if certain structure is redundant, or too weak if the model omits relevant distinctions. Gauge transformations, coordinate changes, dualities and physical interventions require different grounds for treating them as equivalences. A spacetime isometry or abstract algebra automorphism is not automatically an identification of occurrences. Do not assume every physical theory is an AQFT of this form.

## 9. Audit of the four claims, one at a time

The [follow-up conjecture audit](2026-12-15-conjecture-audit-after-situated-consideration.md) expands this section: physical versus descriptive relationships, the distinction between concrete and phenomenal character, the criterion of constitutive extent, the two clauses of readership and the failure-line calculation, conditional logical dependencies, and the inferential hazard of treating epistemic indistinguishability as ontological identity. It does not change the four claims or the hypotheses of the quantum results.

Use a fixed family of candidate situations, declared laws, target extent and comparison conditions. Let $O(h),P(h),Q(h)$ denote descriptions or proposed equivalence classes of the complete organization, physical constitution and qualitative character, respectively. They are labels of descriptions, not assumed three distinct things or physical quantities. Equal signs in what follows stand for matching under declared correspondences, not numerical identity of separately located occurrences. The comparison criteria must not be set by the conjecture under test. Write $\ker O$ for the equivalence relation $O(h)=O(h')$.

Chapter 1 states physical identity (PI) as a commitment, physical exhaustiveness (PE) and relational identity (RI) as conjectures, and readership (RP) as a proposed principle. Preserve their original statements. The following tests are interpretations and obligations, not adopted revisions.

### PI: quality is identical to some physical aspect of reality

Its denial is that at least some quality is not identical to a physical aspect. The earlier stress test overstated this as necessarily a new occurrence produced after a physical event. Nonidentity does not itself imply production, a separate causal force, independence, temporal sequence or the possibility of qualitative inversion between complete physical duplicates.

For a visual encounter, include apple/illumination, visual system and any reporting organization at their interactions; distinguish the experiencing organization, candidate internal reader and external reader with measurements and report records. Specify preparation, encounter, retention and report extents separately. A proposed countermodel with

$$
P(h)=P(h'),\qquad Q(h)\ne Q(h')
$$

would contradict PI understood as physical determination/identity, but the grammar "the same physical person has a different experience" supplies neither the independent criterion of Q nor grounds for physical possibility of that difference. The state-description apparatus, its actual degrees of freedom and what any reader can warrant must be stated. A physical change in a report or disposition would defeat the premise of *complete* physical agreement if that change lies in the fixed comparison extent. No change in report is not proof of matching or differing qualities. AQFT supplies distinctions of states, not a criterion of phenomenal identity.

A subtler denial posits $Q=f(P)$ in the stated comparison class while denying identity; the equation contains no production direction. Perfect correspondence does not establish identity, and nonidentity is not established by using different symbols. The reader could propose first-person or other grounds; do not exclude them by definition. The objection requires an account of the distinction and its grounds, as does the identification. Absence of a specified counterexample is not evidence that the commitment is proved.

PE and RP can be retained under a denial of PI; RI as stated cannot. Since relational organization is physical, RI entails PI. Treating these as four independent switches was an error. A dependence thesis can replace RI while retaining a nonidentical quality, but that is a change of claims. Mental causation becomes a further issue only if a rival posits causal relations requiring such an account. The operational mathematics survives rejection of PI.

### PE: wherever there is a physical difference, some physical relationship or constraint also differs

At a fixed extent and comparison class, PE requires

$$
O(h)=O(h')\ \Longrightarrow\ P(h)=P(h')
\qquad\text{or}\qquad
\ker O\subseteq\ker P.
$$

A genuine negation has matching complete organization and different physical constitution. It needs a criterion of physical difference independent enough from the proposed relational description to make this claim meaningful.

Consider the manuscript's marked four-tip jigs, calipers, fixture and inspector. At the six-distance readout extent the mirror jigs match, but orientation relative to a fixed fixture and the physical fitting operation distinguish them. Extend the model to include marked tip arrangement, admissible rigid motions, support, fixture and inspector's available records from preparation to fitting. The full comparison does not preserve the relevant organization. This is a counterexample to equating organization with six lengths, not a counterexample to PE. AQFT's local-algebra isomorphism and holonomy examples have the same methodological shape.

A different intrinsic physical nature with every relationship and constraint matched would be a genuine *proposed* counterexample (cf. [Q11][agenda] on quidditism). Different labels in an isomorphic diagram do not supply that difference. Neither the word "intrinsic" nor the word "possesses" explains the required physical distinction. If the rival predicts a different interaction or disposition at the declared extent, the relevant relational description must include it; if it predicts no difference in any permitted protocol, the records cannot select the rival. This last point is observational underdetermination, not a proof that the intrinsic difference cannot exist.

The sharper obligation: specify a non-question-begging class of physical differences, admitted relations/constraints, comparison correspondences and extent, so PE could fail in principle. Defining organization as whatever exhausts all physical facts makes PE tautological; defining "physical" as "readable by some reader" improperly adds a premise. In AQFT, equality of functionals on a fixed algebra is a theorem about the chosen state representation, not a theorem of ontological exhaustiveness. Distinct sectors, net structures, dynamics, embeddings and gauges are tests of proposed model equivalences, not reasons to silently enlarge "complete organization" after every counterexample.

PI and RI may coexist with PE false **only if** their meaning of Q does not entail that Q distinguishes every physical difference. In that reading, a countermodel may have $O(h)=O(h')$, $Q(h)=Q(h')$ and $P(h)\ne P(h')$. If complete character exhausts every physical difference by definition or commitment, RI implies PE; see next subsection. RP can remain true either way because it concerns establishment of organizational existence, not the existence of every hypothetical nonorganizational fact.

### RI: the physical aspect identical to quality is relational organization

With PI and PE in force, and the corresponding supervenience understood at the *same* comparison extent, matching complete organization already entails matching character:

$$
\ker O\subseteq\ker P\subseteq\ker Q.
$$

This is a relation among distinctions; PI is stronger than the second inclusion as an identity commitment. RI adds constitution and, for complete concrete form at the stated extent, the claim that organizational differences are qualitative differences. Two different proposed negations deserve separation.

1. A selected physical aspect constitutes complete character while differences outside that aspect do not. A countermodel would have $O(h)\ne O(h')$ but $Q(h)=Q(h')$ at the same extent. The single spring of stiffness $k/2$ and two springs of stiffness k in series, under ideal quasistatic endpoint forces, give the same endpoint law. The organizations are the springs, joint, clamps, gauges and reader, and the reader's permitted controls/readouts are calibrated extension and endpoint force over the load/record interval. The effective stiffness is the same; the finer organization differs. This warrants sameness of stiffness, not sameness of *complete character*. A selected hue, mode or collective variable shared by differing fine forms is already compatible with the scale-specific conjecture. A substantive rival must specify its criterion of complete qualitative equivalence independently and fix its extent.
2. A distinct physical aspect necessarily corresponds to organization. Even $\ker O=\ker Q$ (equivalently, a bijection $f:O(H)\to Q(H)$ satisfying $Q(h)=f(O(h))$ for every $h\in H$) does not imply ontological identity. "A nature accompanies the form" or "the form realizes the quality" can suggest two things, a time order or a mechanism without specifying any. The rival and RI each owe grounds for constitution, not merely a relabeling or absence of a discriminating report. Beth definability or a decoder theorem does not close this gap.

**Quantum extent stress test.** Let U and V be spacelike-separated regions in a fixed net and let $W\in\mathcal A(V)$ be a unitary. For $A\in\mathcal A(U)$, locality gives $W^*AW=A$. Define $\nu(B)=\omega(W^*BW)$ on a containing algebra. Then $\nu|_{\mathcal A(U)}=\omega|_{\mathcal A(U)}$, though the global state may differ if the chosen unitary changes it. The modeled alternatives are an operation in V or its absence with a fixed preparation; realizability of W by the available apparatus is a separate condition. The local reader has only permitted probes with induced effects in U and its available record by the answer event; neither remote outcome labels nor a later joint comparison are supplied. Local outcome laws for those effects agree. Include the external operation, causal structure and larger extent in the analyst's comparison, not as extra access for the reader. This is an algebraic no-signalling calculation for these effects, not a claim that all possible protocols with larger localization agree.

Does the quality of the occurrence at U identify with its local state and structure, with selected embedding relationships, or with the wider organization? The manuscript distinguishes local character, participation and a larger subject. A difference in the larger organization need not be a difference in the same specified local occurrence. The conjecture needs a criterion of which relational structure constitutes *this* form and at which extent. A local reader's indistinguishability cannot select the constitutive extent. Conversely one cannot automatically infer a remote change of local experience from entanglement or declare every larger correlation a subject. Fix the target and scale before the comparison; do not move them to accommodate the result.

**Possible dependency requiring the author's decision.** The glossary defines quality as concrete character, and the argument uses "complete character" in a strong sense. If this means every complete physical difference is a difference of character ($\ker Q\subseteq\ker P$), RI's matching-organization implication entails PE. If character is a physical aspect possibly coarser than total constitution, that implication does not follow. The book also distinguishes particular perceptual qualities from the complete character of a form. Those senses must not be interchanged. The four claims' formal wording is unchanged pending a decision on the intended quantifiers, extent and strength. RI always entails PI as stated; PE plus PI entails relational determination, not identity. None of these implications comes from QFT.

### RP: establishing that a physical organization exists is a reading, with a physical evidential route to a reader

Separate the assertion about the establishment act from the necessary condition on warrant. For a claim E of physical organizational existence and a candidate reader r, write schematically

$$
W_r(E)\ \Longrightarrow\
\exists\Gamma\,\operatorname{EvidentialRoute}(\Gamma,E,r)
$$

with independently specified W and route conditions. This is the proposed requirement, not the definition of W in the general calculus. Evidence can be indirect (preparation/calibration records, common antecedents, inference), and no unique particle path is required. The act of establishing a claim may differ from the instrument's earlier trial; a record's existence or causal ancestry alone does not establish evidential relevance. Clarify exact versus statistical or defeasible warrant. The first sentence additionally proposes that establishment itself is a reading; a countermodel could question that identification even while granting physical evidence.

Its denial is a case of legitimate warrant for such a claim with no qualifying route (or an establishment not itself a reading, depending on which clause is challenged). A lucky true answer, a mere inability to locate the route, or a missed direct source encounter are not enough.

One candidate for investigation is direct acquaintance with one's qualitative occurrence. Specify the visual encounter (apple, light, retinal/neural organization and their couplings), the candidate epistemic subject/reader and its degrees of freedom, the distinction between an encounter's own character, an internal register and a later report, and all of their extents. Under RI the qualitative occurrence is the physical organization, not something produced by a further relation. Could the very occurrence constitute warrant for "there is this occurrence," without any qualifying registration? A claim of direct acquaintance must not be ruled out by defining warrant as physical reading, nor assumed true by calling the occurrence "self-warranting." If an internal physical distinction suffices as a reading under the eventual criterion, the absence of a separate witness or report is not a counterexample. Identity of referent also does not imply warrant for every physical description of that referent. This leaves a genuine question about the criterion of warrant and whether its association with physical reading is substantive.

The parity example in [the core note][core] similarly distinguishes a relation that obtains, a physical registration and warrant for a claim about it. The static constraint $abc=1$ with $c=1$ entails $ab=1$ for an analyst who knows the constraint. It does not automatically specify a reader within C with those grounds. It does not rule such a reader out either. The actual preparation and encounters are additional facts.

A crucial logical gap to avoid:

$$
W_r(E)\Rightarrow\exists\Gamma\,\operatorname{EvidentialRoute}(\Gamma,E,r)
$$

would imply, by contraposition, no such route implies no such warrant. It **does not** imply that the absence of warrant makes E false, that all physical distinctions have a reader, or that all physical distinctions are relational. The predicate of organizational existence is not the predicate of being registered. Even a universal version of RP does not entail exhaustive internal readability (Q07), PE or RI. A lack of an empirically discriminating experiment for two metaphysical positions leaves them underdetermined by that evidence; it is not proof that one of the positions is incoherent. QFT's local-access limitations reinforce this distinction but do not refute RP's necessary-condition form.

## 10. Summary of corrections and what remains open

| Earlier wording or implicit assumption | Reconsidered result |
| --- | --- |
| A theorem of situated decidability | Set-theoretic recoverability; measurability, computation, actual records and warrant are separate. |
| A shared space of definite histories | Candidate models are allowed; joint noncontextual values for incompatible quantum measurements require extra premises and may fail. |
| Organizations as independent factors; interaction as a joint constraint | Overlapping and nonfactorizing organizations; distinguish constraints, laws and actual local encounters. |
| Same laws of first records imply substitutable readings | Process/instrument composition can distinguish them. |
| All local observables are available readings | Localization, permitted controls, probe coupling and resources are distinct; Reeh–Schlieder gives a conditional exact-certification obstruction. |
| Overlap agreement or sufficient extent determines a unique whole/support | Extension may be impossible or nonunique; restrictions alone do not imply gluing. |
| Enlarging a reading extent improves knowledge | Only a genuine description refinement guarantees semantic monotonicity. |
| A grammar/symmetry audit establishes identity or removes entities | An audit exposes assumptions; logical definability and physical equivalence need independent grounds. |
| Four independent ontological switches | RI entails PI; PE plus PI entails determination; RI may entail PE under an additional complete-character commitment. |
| No distinction accessible to a reader implies no difference | False without another premise, even if RP holds. |

The manuscript's quantum terminology can be made more precise without changing its ontology: Chapter 30's state entry should describe expectations/correlations, not imply a simultaneous definite configuration; its algebra footnote should distinguish the full operator algebra from self-adjoint observables. Use identity rather than the grammar of two separate occurrences when asserting identity. These are editorial repairs, not a reformulation of the conjectures.

Concrete next questions:

1. **Q01/Q03/Q04:** state independently what an organization and a physically admissible comparison mean for a fixed AQFT net, including its state, inclusions, dynamics and embedding; test which proposed equivalences are too coarse or too fine. Start with a known free-field example and a probe model before generalizing.
2. **Q02/Q05/Q09:** separate the physically possible variations, a reader's available protocols, an encounter on a given occasion, and its provenance. Use an actual localized detector/instrument model to compare a live route, a replay and a missed distinction. Determine when exact versus controlled-error evidence is possible, without identifying warrant with the chosen model.
3. **Q07/Q10:** distinguish separation of state functionals by all local tests from implementability of individual protocols and the ability to pool records. Test allowed joint experiments, contextuality and causal-factorization conditions. No global observer or classical hidden assignment is to be assumed.
4. **Q11/Q12:** fix the sense of complete character and the constitutive extent before testing identity, dependence, subjecthood or a remote/global variation. Work out what evidence could discriminate proposed physical correlates versus what remains empirically equivalent.

The three rules and grammar discipline make these problems explicit. They do not already solve them. The possible contribution is a calculus of situated inquiry with explicit conditional results and countermodels; its novel mathematical content, if any, should be established against the existing literature before calling it a new formal theory.

## Sources

- J. Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018), §3.1, [book and chapter listing][watrous].
- S. Abramsky and A. Brandenburger, *The sheaf-theoretic structure of non-locality and contextuality*, New J. Phys. 13, 113036 (2011), [DOI][contextuality].
- K.-W. Bong et al., *A strong no-go theorem on the Wigner’s friend paradox*, Nature Physics 16, 1199–1205 (2020), [DOI][friend].
- R. Brunetti, K. Fredenhagen and R. Verch, *The generally covariant locality principle — a new paradigm for local quantum physics*, Commun. Math. Phys. 237, 31–68 (2003), [arXiv][bfv].
- C. J. Fewster, *The split property for quantum field theories in flat and curved spacetimes* (2016), [arXiv][split]; *The split property for locally covariant quantum field theories in curved spacetime*, Lett. Math. Phys. 105, 1633–1661 (2015), [arXiv][split-curved].
- E. Witten, *Notes on some entanglement properties of quantum field theory* (2018), [arXiv][witten].
- C. J. Fewster and R. Verch, *Quantum fields and local measurements*, Commun. Math. Phys. 378, 851–889 (2020), [DOI, §§3–5][fv]; *Measurement in quantum field theory* (2023), [arXiv][measurement-review].
- H. Bostelmann, C. J. Fewster and M. H. Ruep, *Impossible measurements require impossible apparatus* (2020 preprint), [arXiv][impossible].
- C. J. Fewster and R. Verch, *Dynamical locality and covariance: What makes a physical theory the same in all spacetimes?*, Ann. Henri Poincaré 13, 1613–1674 (2012), [DOI][dynamic].
- C. Dappiaggi, G. Ruzzi and E. Vasselli, *Aharonov–Bohm superselection sectors*, Lett. Math. Phys. 110, 3243–3278 (2020), [DOI][ab].

[core]: 2026-12-15-calculus-of-situated-consideration.md
[quality]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_38-30-quality-is-organization.qmd#three-claims-together
[note-m]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd
[guide]: ../guides/thought-experiments.md
[agenda]: open-questions.md
[watrous]: https://cs.uwaterloo.ca/~watrous/TQI/
[contextuality]: https://doi.org/10.1088/1367-2630/13/11/113036
[friend]: https://doi.org/10.1038/s41567-020-0990-x
[bfv]: https://arxiv.org/abs/math-ph/0112041
[split]: https://arxiv.org/abs/1601.06936
[split-curved]: https://arxiv.org/abs/1501.02682
[witten]: https://arxiv.org/abs/1803.04993
[fv]: https://doi.org/10.1007/s00220-020-03800-6
[measurement-review]: https://arxiv.org/abs/2304.13356
[impossible]: https://arxiv.org/abs/2003.04660
[dynamic]: https://doi.org/10.1007/s00023-012-0165-0
[ab]: https://doi.org/10.1007/s11005-020-01335-4
