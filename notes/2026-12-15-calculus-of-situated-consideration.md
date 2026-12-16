---
title: "Calculus of situated consideration"
date: "2026-12-15"
status: open
tags: [reading, evidence, parts, causation, foundations]
---

# Calculus of situated consideration

**Proposal.** A calculus of inquiry: the claim, the organization(s) under consideration, the candidate reader, and the extent and grounds of the inquiry belong in the specification. The method does not require any of the four philosophical claims of *The Structure of Relationships*. In particular it must not assume readership while testing readership.

The author's three rules, introduced in [Chapter 1][rules], are:

1. Always specify the organizations involved along with their point(s) of interaction.
2. Who or what is the reader? What are its degrees of freedom and available warrants?
3. What is the full spatiotemporal extent of the reading?

The associated discipline is grammatical. Try removing the disputed verbs and adverbs. A noun may presuppose individuation, a subject and object may suggest two occurrences, a verb may suggest agency or temporal direction, and an adverb may add order, causal force or manner. Equations can conceal the same assumptions. A relation with two argument places does not *logically* entail two distinct entities, and an asymmetric sentence need not assert a physical asymmetry. The question is which extra distinctions the proposed interpretation requires and which grounds support them. Restore language when the physical account or an explicitly stated premise supplies its meaning.

This note develops a small exact mathematical core and a tentative architecture. The results about sets and maps are standard elementary mathematics, derived here for the proposed application. The framework, its physical instantiations and its relation to existing literature are open research, not a completed calculus or a claim of priority. The [companion stress test][stress] gives finite quantum and AQFT counterexamples to overstrong interpretations and audits each of the four claims. It supersedes any reading of this note that assumes independent tensor factors, simultaneous definite quantum outcomes, or universal physical warrant by definition.

## 1. A consideration, not a world

Fix a language or model vocabulary L and a stated class H of candidate situations. A candidate can be a preparation, a history, a state on an algebra, a protocol-indexed model, a rival ontology, or an entire theory. There is no requirement that its description consists only of physical relational data; such a requirement would prejudge exhaustiveness. Nor do we require candidates to assign definite simultaneous outcomes to incompatible quantum measurements.

For set-based examples only, write $E\subseteq H$ for a claim and $q_E=\mathbf 1_E$. If a claim is a sentence of L, this set is its extension under the chosen satisfaction relation. This is not a quantum effect, nor is every such subset expressible in L. In more general semantics retain the language and satisfaction relation rather than assuming all propositions are Boolean events.

Separate three families:

- $H_{\mathrm{phys}}$: histories admitted by a stated physical model, laws, preparation constraints and boundary conditions.
- $H_G$: possibilities compatible with the grounds G as understood by the specified reader, within a stated comparison universe. These may include physically impossible models if the reader's grounds or model are mistaken.
- $\mathcal C$: paired comparisons or interventions admitted for a particular question; specify separately the pairs actually preparable by the available controls.

An analyst's assumption that G is sound, that the actual candidate is among those considered, or that a particular pair is physically realizable must be explicit. No inference of truth in the world follows from an inconsistent or incomplete comparison universe. When the same model and sound grounds are stipulated, one can use $H_G\subseteq H_{\mathrm{phys}}$. This inclusion is conditional, not part of the definition of warrant.

A candidate model can have a physically distinguished time orientation or causal order; the notation H itself has none. We are not deriving time, spacetime, physical laws, parthood or agency here.

## 2. Rule 1: organizations, constraints and interaction extents

Let $\mathcal U$ be a specified family of model extents. In a classical spacetime model these can be regions, with inclusion and a stated causal structure; at a different resolution they may be selected variables or submodels with justified restriction maps. Not every collection of such labels has a physically meaningful spatial interpretation.

For the organizations indexed by i, one useful description is

$$
O_i=(U_i,X_i,B_i),\qquad B_i\subseteq X_i,\qquad
x_i:H\to X_i.
$$

Here $U_i$ is an extent, $X_i$ the description space, $B_i$ an admissible subset and $x_i(h)$ the corresponding description of candidate h. The tuple is bookkeeping, not a definition of everything physical. Extents can overlap; independent preparation, disjoint carriers and tensor factorization are additional premises. The joint map $h\mapsto(x_i(h))_i$ need not be injective, and its range need not be the full product. A joint description may contain distinctions absent from every component.

For a compatibility constraint and a possible encounter, distinguish

$$
C_\alpha\subseteq\prod_{i\in I_\alpha}X_i,\qquad
K_\beta=(I_\beta,U_\beta,\Phi_\beta).
$$

The former is a predicate on descriptions, possibly with other context variables. The latter describes the participants, interface or extended coupling region, and the physical encounter law or proposed mechanism. Supply a condition on candidates in which the encounter occurs, rather than making every compatible configuration an encounter. In a local spacetime model the actual coupling lies within the relevant participation extents, with carriers included where needed. A constraint across remote variables need not be a joint local coupling. Statistical dependence, common preparation, shared support, and an interaction on this occasion are different assertions.

A relation may be the graph of a map, or it may be many-to-many. An expression such as $b=f(a)$ describes a functional dependence under stated conditions; it does not by itself specify a preparation direction, time order or causal influence. For a theory with a physical notion of causality, add the admissible orders, interventions and couplings as separate structure. [The note on the motionless pin][pin] illustrates why the allowed histories, the encounter and the evidence of it can disagree.

For quantum models replace these classical description spaces where appropriate by algebras, states and instruments. The product above can be a product of *description spaces* without being a physical tensor product. A graph of pairwise encounters is insufficient when genuine joint constraints or interactions matter.

## 3. Rule 2: reader, grounds and resources

For a candidate reader r at an occasion e, specify

$$
\mathcal R_{r,e}=(O_r,\mathcal A_{r,e},\mathcal D_{r,e}(\mathbf b),G_{r,e}),
$$

where:

- $O_r$ is the proposed organization (not necessarily distinct from the target).
- $\mathcal A_{r,e}$ describes the available degrees of freedom, observables, records or interfaces. Distinguish degrees of freedom in a model from those independently controllable and those actually accessible to this reader.
- $\mathcal D_{r,e}(\mathbf b)$ is the set of whole feasible procedures, including adaptive decisions, at budget $\mathbf b$ and deadline e. Specify controls, number of copies, communication, energy, time, computation and available memory as relevant.
- $G_{r,e}$ is the reader's stated grounds, their provenance and any uncertainty in them. Grounds proposed by a rival epistemology can be listed without presupposing they are physical readings.

Write $G_{r,e}\vdash_{r,e}^{\mathcal W} E$ for the proposed warrant relation under a declared standard $\mathcal W$. The notation is not a definition of legitimate warrant, and does not assume a physical route, deductive closure, factivity or unlimited computation. State whether the standard is exact entailment, controlled-error inference, probabilistic support, a proposed form of first-person acquaintance, or something else. In particular the bare existence of a fact and the physical existence of a belief about it are not yet grounds for that belief.

**Exact semantic entailment.** Under a stated Boolean model and interpretation of G, the nonvacuous condition is

$$
\varnothing\ne H_G\subseteq E.
$$

It is conditional on the candidate class and grounds. It is not yet a claim that r can access G, compute the answer, or that G is sound. The theorem of [Note M][note-m] adds an actual record and procedure for a specified physical reading; that is a specialization, not an axiom for all possible warrants.

For physical experiments use a family of record laws $P_h^d$ on outcome spaces $Y_d$, one for each **whole** permitted protocol d. Do not conflate the family of probabilities with a record available to the reader in a single trial. The quantum and continuum refinements are in [the stress test][stress].

## 4. Rule 3: extent, restriction and provenance

Declare separately the extent of the claim $U_E$, that of the candidate response or reading $U_R$, the actual coupling regions $U_{K_\beta}$, the extent of the candidate reader over the inquiry $U_r$, and the extent of relevant grounds and their provenance $U_G$. Also specify any answer event, retention interval, external conditions, and omitted dependencies. A proposed full inquiry extent satisfies, in a common spacetime model,

$$
U_{\mathrm{inquiry}}\supseteq
U_E\cup U_R\cup U_r\cup U_G\cup\bigcup_\beta U_{K_\beta},
$$

for the dependencies admitted in that inquiry. The union is a bookkeeping lower bound, not a proof of sufficiency or a requirement that all regions belong to the same class of local algebras. Use an appropriate containing region or family of regions if needed. If the extent is not known, state the rival boundaries, controls and assumptions. A brief reading during an encounter may leave no durable record; a later claim about it has another extent. No rule requires tracing the entire causal past of the universe; prior calibration may enter as a warranted premise, with its scope and uncertainties stated.

Let $X_U$ be descriptions at extent U and $r_{UV}:X_U\to X_V$ physically justified description restrictions for the pairs $V\subseteq U$ for which they exist. Follow [Note M, eq. (99)][note-m]:

$$
r_{UU}=\mathrm{id},\qquad r_{UW}=r_{VW}\circ r_{UV}.
$$

This is a presheaf-like consistency condition, not a postulate of unique gluing or independent degrees of freedom. In AQFT, state restrictions along local algebra inclusions supply an example; operations on the physical system are not the same as restrictions of its mathematical description.

### The explicit specification

As shorthand for the above fields (not a unique canonical type), a consideration can be represented by

$$
\mathfrak C=(L,H,\{O_i\},\{C_\alpha\},\{K_\beta\},\mathcal C;
\mathcal R_{r,e},\mathcal W;
U_E,U_R,U_G,U_r,\mathcal U).
$$

The unit of investigation is $(\mathfrak C,E)$, not E in isolation. One can compare two such specifications by asking which candidates, constraints, reader capabilities, grounds, extents, or vocabulary differ. A claim with different referents in two considerations requires a translation before a comparison.

## 5. The exact restriction calculus

All results in this section concern sets and maps. They do not assume a physical channel or warrant.

Take $\pi:X\to Y$ to be a description map. Replace Y by $\pi(X)$ when using nonempty fibers. For $y\in Y$,

$$
F_y=\pi^{-1}(\{y\}).
$$

### Result 1: semantic recoverability

There exists a set-function $e:Y\to\{0,1\}$ with $q_E=e\circ\pi$ iff

$$
\pi(x)=\pi(x')\ \Longrightarrow\ q_E(x)=q_E(x').
$$

Proof: the forward implication follows by substitution. Conversely the common value of $q_E$ on each fiber defines e on the image. For arbitrary codomains, specify any extension outside the image if required.

Call this **semantic recoverability**, not a theorem of situated or algorithmic decidability. The original name overreached. An e can exist as a set-function without being measurable, definable, computable or available to r. If working with measurable spaces or a formal language, specify the extra condition; a set-theoretic factorization alone does not supply it.

For a particular record y, exact affirmative entailment is $F_y\subseteq E$, exact negative entailment is $F_y\subseteq X\setminus E$. The record may settle the claim on one occasion while no total exact decoder exists on all records.

### Result 2: possibility, necessity and the unresolved frontier

For nonempty fibers define

$$
\begin{aligned}
\exists_\pi E &=\{y:F_y\cap E\ne\varnothing\},\\
\forall_\pi E &=\{y:F_y\subseteq E\},\\
\partial_\pi E &=\exists_\pi E\setminus\forall_\pi E.
\end{aligned}
$$

These are relative to the candidate class and retained description. They need not denote objective physical possibility, modal necessity or an intrinsic boundary of an organization. In particular $\forall_\pi E\subseteq\exists_\pi E$ relies on nonempty fibers. If impossible records are kept in the codomain, label them separately, not as vacuous affirmative certificates.

The unresolved frontier consists exactly of fibers containing both answers. The three possible verdicts are true throughout the fiber, false throughout it, or unsettled. This is an assessment of a claim, not a new truth value of the actual candidate. It is not generally a truth-functional three-valued logic: if E and its negation are individually unsettled, their disjunction is still settled true.

With $\pi^*(D)=\pi^{-1}(D)$ the following adjunctions follow directly from membership:

$$
\exists_\pi E\subseteq D
\iff E\subseteq\pi^*D,\qquad
\pi^*D\subseteq E
\iff D\subseteq\forall_\pi E.
$$

Both projection operators are monotone. They are dual under complement (relative to the declared domains):

$$
\forall_\pi E=Y\setminus\exists_\pi(X\setminus E).
$$

The existential operator preserves unions and the universal operator preserves intersections. The other distributivities need not hold. E is recoverable precisely when $\partial_\pi E=\varnothing$. The uniquely specified maximal sound partial set-based decoder gives 1 on $\forall_\pi E$, 0 on $\forall_\pi(X\setminus E)$ and withholds elsewhere; availability remains a separate question.

These are standard quantifications along a map, not new logical primitives.

### Result 3: composition and refinement

For surjective description maps $X\xrightarrow{\pi}Y\xrightarrow{\sigma}Z$,

$$
\exists_{\sigma\circ\pi}E=\exists_\sigma(\exists_\pi E),\qquad
\forall_{\sigma\circ\pi}E=\forall_\sigma(\forall_\pi E).
$$

Proof: a composite fiber is the union of the inner fibers indexed by the outer fiber. A member of E in the union exists iff some inner fiber meets E; the union is contained in E iff every inner fiber is contained in E.

At fixed X and E, if $\pi=\sigma\circ\tilde\pi$, the $\tilde\pi$-fibers refine the $\pi$-fibers. A determinate coarse fiber has only determinate fine fibers of the same answer. Equivalently,

$$
\tilde\pi^{-1}(\partial_{\tilde\pi}E)
\subseteq \pi^{-1}(\partial_\pi E).
$$

This inclusion compares unresolved **candidates** in a common domain, not cardinalities of different record spaces. It is conditional on a genuine refinement, not a claim that waiting longer or enlarging an apparatus necessarily improves access. A later record can be an erasure.

### Result 4: the sufficient-extent family

Given compatible maps $\rho_U:H\to X_U$, define

$$
\mathcal U_E=\{U:\exists e_U,\ q_E=e_U\circ\rho_U\}.
$$

If $U\subseteq V$ and $\rho_U=r_{VU}\circ\rho_V$, sufficiency at U entails semantic sufficiency at V, by composition of the decoder with $r_{VU}$. This is upward closure in the specified extent order. It is not a theorem about what a reader can access at a fixed budget.

There need not be a unique least sufficient extent, nor even a minimal one in an arbitrary infinite extent poset. A finite example: prepare two separate signs A and B with $a=b$ and both signs possible. The preparer writes both; a visitor can inspect A or B; the known preparation rule is a retained ground. At a comparison of the stored signs (before any new write), either singleton description suffices for E: $a=+1$. Their intersection, the empty description, does not. The apparatus and the preparation/inspection/answer interval remain in the full inquiry extent. The two singleton *semantic* extents are not two proven distinct physical origins of the record.

This is a reason to distinguish minimal sufficient description, physical support, constitution, provenance and function. Their identification is not a consequence of the calculus. Compare the manuscript's four record extents and [Q01][agenda].

## 6. Grammar, model extensions and invariance

The principle: no distinction introduced in a representation is presumed to be a distinction of the represented situation.

### Result 5: extension tests

Fix a base vocabulary L and a base model M. Add a proposed designation, relation, ontology or other structure D, with explicitly declared extension conditions T. Define

$$
\operatorname{Ext}_T(M)=\{D:(M,D)\models T\}.
$$

An empty fiber means the extension conditions are inconsistent with this base model; a singleton means they fix D on that model; multiple elements mean they leave D unsettled. If extensions change domains, compare via a specified reduct and appropriate isomorphism, not arbitrary labels. Cardinality depends on the equality or equivalence chosen for D.

Two extensions with the same reduct but different values of a claimed distinction give a constructive witness to underdetermination relative to T. One can call the missing grounds **explanatory debt**, as informal shorthand for unresolved obligations, not as a scalar quantity or a proof that the extension is false.

Unique extension on one model is not explicit definability in a language. Under the hypotheses of classical first-order Beth definability (unique interpretation of the new predicate across all relevant expansions/models of a first-order theory), implicit definition entails explicit definition in the old vocabulary. Other logics may fail the property. Neither syntactic definability, nor the existence of a set-theoretic decoder, is an ontological identity proof. See [Beth/definitions][beth].

### Worked example: parity, designation and preparation

Let three coins have signs $a,b,c\in\{-1,+1\}$ with $abc=p$, $p\in\{-1,+1\}$. There are eight complete sign/parity assignments. The constraint with fixed p is invariant under permutation of the positions. For p positive,

$$
abc=1\iff c=ab\iff b=ac\iff a=bc.
$$

The four positive assignments are +++, +--, -+-, --+. All algebraic descriptions have the same models. Introduce an extra label $d\in\{A,B,C\}$ for the sign set by a preparer after the other two. Every value of d is compatible with the sign constraint considered alone. These are extensions of the description, not three already established histories. A preparation mechanism, available independent operations and temporal order could fix d.

Now specify an actual classical model: the preparer, three coins, cover and visitor. In the preparation interval the preparer tosses A and B and sets C after inspecting them; the interaction points are the coin faces and preparer's hands. During the inspection interval B is covered and light from A and C reaches the visitor's eyes. The visitor's permitted readout is $(a,c)$; the visitor can multiply two signs and remember a prior instruction if available. The answer occasion follows inspection. The relevant extent includes preparation, cover, any earlier instruction and its retention and the answer, not just the coin faces. The visitor cannot assume knowledge of the preparation order from the final signs alone.

For $a=+1,c=-1$, unknown p leaves two candidates: $(a,b,c,p)=(+,-,-,+)$ and $(+,+,-,-)$. Known positive parity leaves only the first. This is indirect inferential warrant conditional on the rule and the trial assignment. It is not a proof of the universal readership principle. Nor does writing $b=ac$ imply a physical action on B during inspection. If the preparer's rule is merely purported, add the rival preparations. See [Chapter 4][parity].

### Result 6: redescription and symmetry

For a genuine redescription $T:X\to X'$ (a bijection in the simple case), translate the claim, its referents, constraints, grounds, and all relevant interfaces and operations. Invariance of satisfaction takes the form

$$
q_{E'}(Tx)=q_E(x),\qquad E'=T(E).
$$

This equality is a consistency requirement for a translation purporting to preserve the claim; arbitrary rewriting does not establish that the physics is unchanged. A noninvertible coarse-graining instead requires a recoverability test. A physical intervention or change of reference arrangement is not automatically a redescription.

If a predicate on a structure M is definable without additional parameters, it is invariant under all automorphisms of M (proof by induction on formulas). A uniquely definable element is fixed by every such automorphism. For an unlabeled parity structure with no distinguishing parameters, $S_3$ acts transitively on the three participant positions; a unique equivariant choice of a participant from this structure alone is impossible. If the positions have fixed names, locations, different controls or a preparation history, those are additional structure. The conclusion concerns the symmetric constraint, not every individual trial with its particular signs.

For expansions on the same underlying domain, $\operatorname{Aut}(M,D)\subseteq\operatorname{Aut}(M)$. Adding a physically justified distinction can reduce symmetry. Being invariant is necessary for parameter-free definability, not in general sufficient. An algebraic or model automorphism is not necessarily a physical gauge redundancy; the correspondence must be warranted independently. Symmetry alone cannot decide what is physically identical.

### A grammar audit in practice

| Expression | Additional obligation |
| --- | --- |
| "A determines B" | A functional constraint, an intervention rule, a causal relation, or a preparation history? |
| "Organization produces quality" | Two distinct referents? What relation and extent? What justifies a temporal or causal direction? |
| "The observer knows" | Which reader, available distinctions, grounds, and standard of warrant? |
| "The property belongs to the object" | Constitution, correlation, support, or a descriptive assignment? At which extent? |
| $X\times Y$ or $\mathcal H_A\otimes\mathcal H_B$ | Bookkeeping product, joint states, or a physically justified independent subsystem structure? |
| $=$ or $\cong$ | Numerical equality, identity of occurrence, or matching descriptions under a stated correspondence? |
| $X\to Y$ | Restriction, relabeling, law, decoder, instrument or dynamics? |
| $\forall x\exists d$, $\sup_d$ | Who selects the test? Is the optimum attained? Which resources are available? |

The audit does not force an ontology without actors, causal relations, time or distinct entities. It asks for their specification and grounds, even when they are proposed as primitive features of a rival.

## 7. From semantic to operational consideration

A set-valued description is not necessarily a physical record. In a deterministic special case, a whole feasible protocol d has a record map $R_d:H_G\to Y_d$. In a probabilistic case it has a family of record laws $P_h^d$. A reader must choose a protocol using grounds and controls actually available, and a decision rule $\delta$ within its budget. In the simplest binary forced-answer task, a proposed standard is

$$
\inf_{(d,\delta)\ {\mathrm{feasible}}}
\sup_{h\in H_G}
P_h^d[\delta(Y)\ne q_E(h)].
$$

This is a worst-case risk value; existence of a strategy attaining it requires a separate argument. For a claimed bound use an actual feasible pair with risk at most the bound. Specify prior and loss when using average risk; a reject option needs a stated coverage or loss criterion (always withholding is not a solution to forced classification). At a particular positive-probability discrete outcome, compare the likelihoods under candidates; an exact logical possibility condition may differ from a probability-one assertion. For continuous outcomes use measurable events, appropriate likelihood densities or conditional distributions with their versions and supports declared; probabilities of individual points are often zero even when the outcome is possible. No universal semantics of warrant follows from these choices.

Pairwise distinguishability is weaker than the availability of one discriminating protocol:

$$
\begin{aligned}
&\forall h,h'\text{ of opposite answers}\ \exists d:
R_d(h)\ne R_d(h'),\\
&\exists d\ \forall h,h'\text{ of opposite answers}:
R_d(h)\ne R_d(h').
\end{aligned}
$$

The second implies the first when there are opposite-answer pairs; the converse fails. The reader may use a single adaptive protocol if its intermediate decisions depend only on available records, not on an analyst's knowledge of the unknown h.

**Counterexample.** Prepare independent fair coins A and B in an apparatus with two optical windows. The visitor has a one-look budget, can open either window but not both, knows the preparation law, and can retain its sign up to the answer event. The extent includes preparation, the selected encounter and the answer, but no second encounter. E is agreement of the signs. Every pair of opposite-answer assignments differs in at least one coordinate, hence some permitted test separates it. Each individual test has mixed fibers and conditional agreement probability 1/2; even randomizing which test to select cannot improve the optimal forced-answer success above 1/2 under the stipulated independent fair law. Granting a second look changes the consideration.

A family of protocols defines an operational equivalence of candidates,

$$
h\sim_r h'\quad\Longleftrightarrow\quad
P_h^d=P_{h'}^d\quad\text{for every }d\in\mathcal D_{r,e}(\mathbf b).
$$

This is equality of entire outcome laws, not indistinguishability of two single outcomes or a guarantee that r can determine the laws. Finer equivalence classes alone do not rank experiments: two binary symmetric channels with error rates 0.1 and 0.4 both distinguish the two hypotheses at the level of laws, yet their best equal-prior forced-answer errors differ. A garbling or statistical-experiment order (cf. Blackwell/deficiency comparisons already in Chapter 27 and Note H) is more informative; one must still specify whether the translator is physically available. For a *fixed* pair and an allowed complete protocol, total variation gives its unconstrained equal-prior decision optimum. An optimization over protocols is not necessarily attained and does not give a single protocol for a composite hypothesis. Quantum states and instruments need their own realizability conditions.

## 8. Composition of considerations

Two descriptions of a common candidate class with maps $\pi_A,\pi_B$ have a joint description $(\pi_A,\pi_B)$, provided the referents, correspondence and trial pairing are fixed. With sound compatible grounds the analyst's joint candidate set is $H_A\cap H_B$. More generally use the common-model extension problem; different local vocabularies, uncertain trial pairings and incompatible contexts cannot simply be intersected as though they refer to one case.

For compatible restrictions, gluing is the fiber of a map from global candidates to a family of local descriptions. It may have no extension, one or several. Agreement on overlaps is necessary under the restriction assumptions, not sufficient without further hypotheses. Quantum marginal problems and contextuality are different examples (see [stress test][stress]); do not infer a sheaf axiom from notation.

Even if the analyst's joint grounds entail E, no particular reader need have access to them or the operations required to combine them. For two readers each recording one sign, a joint analyst with correctly paired records can compute the product. Each isolated reader may be unable to. Physical transfer and retention, a comparison interface, common trial reference and deadline must be specified before claiming distributed grounds are available to a composite reader. The [two accurate accounts][meeting] show how a wrong pairing defeats inference.

If composing experiments, equality of marginal outcome laws is not compositional equivalence. A later operation may depend on disturbances, memory or unrecorded correlations. Use process/instrument descriptions and a justified composition rule. This matters both for quantum operations and classical readers with hidden memory.

These are three distinct obligations: compatibility of descriptions, physical composition of the organizations, and accessibility of joint grounds. None establishes unity of subjecthood.

## 9. Research program and limits

A possible architecture is a structural calculus (extents, compatibility, couplings, transformations), an epistemic calculus (grounds, feasible protocols, risk), an extent calculus (restrictions and supports), and a semantic calculus (vocabulary, extensions, symmetry and satisfaction). They share a specification and can be compared or composed where the types match. A future categorical formulation should be earned by proving its composition laws, not adopted as a metaphor.

Established mathematical relatives include institution theory ([Goguen and Burstall][institutions]), which supplies a precise satisfaction condition under translations between signatures; classical model theory and Beth definability; epistemic logic's indistinguishability relations and distributed knowledge; statistical experiment comparison (Chapter 27, Note H); and local-to-global contextuality methods ([Abramsky and Brandenburger][contextuality]). The synthesis, its physical interpretation and its utility for actual inquiries require further work. We have not established novelty, a general proof system, a universal logic, a measure of explanatory debt or a theory of warrant.

An argument checker is a possible application. For a proposed assertion, return a typed inventory of referents, added relations, comparison class, reader, grounds, operations and extents; countermodels with the same retained descriptions and differing answers; and explicit unmet obligations. Compare the assertion "the brain integrates information and thereby produces a unified experience": identify the proposed brain organization and scale, what "information" distinguishes, which reader and interface, the relation behind "thereby" and "produces", and the criterion of unity and qualitative extent. No presumption of truth or falsity follows from the inventory. The checker itself would be a reader/analyst with a specified model class and computational limits. Its output is not privileged.

The immediate program is to apply this to ordinary finite models first (the two pin boards, the dark camera port, the spring gauges, the parity preparations), then extend using quantum instruments and AQFT localization. Questions Q01–Q11 remain open where the proofs do not reach. In particular, determine the physically justified extents, admissible comparisons, implementation conditions and the meaning of warrant without building any of the four claims into their definitions.

The [companion note][stress] makes the corresponding audit of the conjectures explicit. No absence of a distinguishing record is evidence of ontological identity without further premises. No failure of a rival to specify its distinction establishes that the rival is false.

For the detailed application of the method to the four claims themselves, see [Where the four claims stand after situated consideration](2026-12-15-conjecture-audit-after-situated-consideration.md). It separates semantic, operational and ontological equivalence, gives conditional countermodels and derives the exact failure-line comparison. It records the remaining author-level question about the scope of complete character and identifies the two clauses of readership as separate obligations.

## References and links

- J. A. Goguen and R. M. Burstall, *Institutions: Abstract Model Theory for Specification and Programming* (1992), [author/institute report and summary][institutions].
- *Definitions*, Stanford Encyclopedia of Philosophy, [discussion of Beth's theorem and implicit definition][beth].
- S. Abramsky and A. Brandenburger, *The sheaf-theoretic structure of non-locality and contextuality*, New Journal of Physics 13, 113036 (2011), [DOI][contextuality].
- The manuscript's [Note M][note-m], [parity example][parity] and [thought-experiment guide][guide] supply the existing restrictions, records and examples. The current work generalizes their use without presupposing readership.

[rules]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_02-1-how-many-objects-are-in-the-room.qmd#rules-of-consideration
[parity]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_05-4-relationships-have-orders.qmd#parity-and-grammar
[note-m]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#spring-extensions
[guide]: ../guides/thought-experiments.md
[pin]: 2026-12-14-when-has-a-relationship-been-read.md
[meeting]: 2026-12-14-what-can-a-comparison-establish.md
[agenda]: open-questions.md
[stress]: 2026-12-15-situated-consideration-quantum-stress-test.md
[institutions]: https://www.lfcs.inf.ed.ac.uk/reports/90/ECS-LFCS-90-106/
[beth]: https://plato.stanford.edu/entries/definitions/
[contextuality]: https://doi.org/10.1088/1367-2630/13/11/113036
