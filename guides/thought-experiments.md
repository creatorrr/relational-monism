# Answering a thought experiment

Before giving a verdict, answer these three questions. A short example may need only a sentence for each. If the setup leaves something decisive unspecified, show how two ways of filling it in change the answer.

## Rules of consideration

The following rules apply to any situation and its proposed consequences, not only thought experiments about physical reading:

1. Specify the organizations involved and their point(s) of interaction.
2. Specify the reader, its available degrees of freedom and available warrants.
3. Specify the full spatiotemporal extent of the reading under consideration.

These are methodological rules, independent of physical identity, physical exhaustiveness, relational identity and the readership principle. When testing whether there was a reading, specify the candidate rather than presupposing a reading. When testing readership, allow proposed non-reading warrants to be stated and assessed; do not rule them out by definition.

**Grammar check.** Distinguish physical structure, descriptive structure, grammatical structure and epistemic structure. Inspect nouns for assumed individuation, verbs for assumed actors, relata, agency or direction, and adverbs for assumed time, order or manner. Try a provisional formulation as quantities, constraints, extents and stated alternatives, without the contested verb or modifier. An oriented mathematical representation is not necessarily an oriented physical relationship. Restore any direction, separate entity, causal relation or temporal order for which the situation supplies grounds, or mark it as a premise of the proposed account. The absence of grounds for a distinction in the stated comparison is not a proof that no such distinction exists.

See the [manuscript's introduction of the rules](../manuscripts/the-structure-of-relationships/research-edition/chapters/_02-1-how-many-objects-are-in-the-room.qmd#rules-of-consideration) and [the parity example](../manuscripts/the-structure-of-relationships/research-edition/chapters/_05-4-relationships-have-orders.qmd#parity-and-grammar). The detailed protocol below is a way to apply the rules to a physical reading, not a definition that settles the readership principle.

For the proposed general mathematical framework, see the [calculus of situated consideration](../notes/2026-12-15-calculus-of-situated-consideration.md). Its exact results concern recoverability from specified descriptions, not necessarily physically available readings. The [quantum/AQFT stress test](../notes/2026-12-15-situated-consideration-quantum-stress-test.md) separates local algebra, actual probe coupling, feasible protocols, record laws and state disturbance; it also audits the four philosophical claims. Do not presume tensor factorization, simultaneous definite incompatible outcomes, or that a compatible joint constraint is an actual encounter. Apply the grammar check to mathematical notation (arrows, products, equality and quantifier order) as well.

## 1. Who asks, over what interval, and what can they warrant?

Name the reader asking the question and the organization whose response is in question. They may coincide. Say what claim the first can assess, from what grounds and records, with what operations, and by when. Keep the time of the alleged reading separate from the time of the answer.

Write $r$ for the asking reader, $I_r$ for the interval over which we follow it, $e\in I_r$ for the answer event and $G$ for its grounds. Say how earlier checks became available to it. Give the procedures $\mathcal D_{r,e}(\mathbf b)$ it can run by $e$ with resources $\mathbf b$. State the standard of warrant, such as exact establishment or support at a stated error rate.

**How does the reader recognize the occasion for its answer?** A time on the diagram may be unknown to the reader. Identify any clock, trigger or guarantee it can use. Give [one procedure][procedure] from first encounter to answer. At each choice name the evidence and controls then available. At two stages the reader cannot tell apart, use the same decision rule, including any randomization. A later calibration can guide a later operation. It cannot select an earlier one.

For a source $A$ and a possible reader $B$, specify

$$
q(h)=X_{A,J_A}(h),\qquad s(h)=S_{B,J_B}(h).
$$

Here $h$ is a history, $q$ the source quantity over $J_A$ and $s$ the response examined over $J_B$. Specify the window of the claimed reading, including any intervening steps. Name the claim $E$ by the histories in which it is true. “The pin projected at noon,” “the catch registered the projection” and “this mark came through the catch” can have different answers.

## 2. Who met whom, where and in what order?

Give each participating organization $O_i$ its extent and interval $I_i$. A variant may inherit an explicit schedule if it identifies every change, including any extension of a reader’s interval. Include the preparer, controls, shared supports, carriers, stores and the asking reader wherever they can affect the answer. List each interaction with its participants, location or interface, time and physical action. For a local encounter write

$$
k=(P_k,\ell_k,J_k,\Phi_k),\qquad
J_k\subseteq\bigcap_{i\in P_k} I_i.
$$

$P_k$ indexes the participants at $\ell_k$ during $J_k$. Give their response rule $\Phi_k$ to the resolution needed. Specify the order $k\preceq l$ where the setup supplies one. Separate emission, travel and arrival. Allow overlaps and leave unordered events unordered. If the direction of acquisition is in question, say what fixes the order used.

For a comparison, identify the source change, its site and time, the controls held fixed and what can respond. Explain how each condition stays fixed. Holding a later value fixed can require a second intervention. Fixing the drive command can leave completion of the stroke free to vary.

Specify the allowed pairs of histories $\mathcal C$ and which pairs an experimenter can actually prepare. For $(h,h')\in\mathcal C$ with $q(h)\ne q(h')$, check whether $s(h)\ne s(h')$ in a deterministic model. Say whether this holds for one pair, every pair or the pair relevant to this trial. Trace the route.

**Which physical change presents the alternative, and which interruption tests the route?** For a proposed route, distinguish the actual encounter from a test of the apparatus. In a deterministic model with $h_*$ the actual trial, $h'$ a paired change at the source and $h_c$ a specified interruption at the original setting, compare $s(h_*)$ with $s(h')$ and separately with $s(h_c)$. Say what was interrupted, where and when, and which other responses could change. These [two comparisons][cuts] can disagree. A [replay at a port][replay] can test dependence there while leaving the order of actual encounters open. If the apparatus cannot realize the test, say which assumptions would be required to give the comparison a meaning.

## 3. What wrote each memory and what survived?

Trace each relevant memory, including the asker’s. Give its starting state, what wrote it and when, what survived each delay, and what was copied, overwritten, erased or read out. Identify the trial to which each record belongs. Include rival histories that end in the same state. If no memory enters, say which response is examined during the encounter.

**What lets the reader assign the records to the same object and trial?** Trace the labels, clock alignment, continuity checks or physical constraints that justify a pairing. If several assignments survive, include them in the histories. For accounts held separately, say when and how they meet. [Two accurate accounts][meeting] can support a false diagnosis when paired incorrectly.

For a deterministic classical store, give the initial state $m_0$ and trace the updates

$$
m_{j+1}=f_j(m_j,u_j),\qquad y=R_{r,e}(h_*).
$$

Here $u_j$ is the input at step $j$, and $f_j$ can also describe storage between encounters. In the actual history $h_*$ the reader has record $y$ available at $e$. An earlier observation contributes through whatever trace or consequence survives. For a noisy store, specify the transition probabilities, including any dependence on earlier steps.

## Give the verdict

Report separately what registered where, what reached the asker, and what the asker can establish. Use the histories $\mathsf H_G$ left open by the asker’s grounds. These can differ from the histories used to test the apparatus. Following [Note M][histories], a record settles $E$ exactly within those grounds when

$$
\varnothing\ne\mathsf F_{r,e}(y\mid G)
=\{h\in\mathsf H_G:R_{r,e}(h)=y\}\subseteq E.
$$

If the claim includes a particular route $L$, test $E\cap L$. If $G$ already settles $E$, identify what the new record adds.

For an exact answer the reader must also be able to recover it. Exhibit a rule $\delta\in\mathcal D_{r,e}(\mathbf b)$ using only the available grounds and record. For an affirmative answer require

$$
\delta(y)=1,\qquad
\delta(R_{r,e}(h))\in\{\mathbf 1_E(h),\bot\}
\quad\text{for every }h\in\mathsf H_G.
$$

Here $\bot$ means withholding judgment. Use $0$ for a negative answer. Distinguish a rule the reader could run from one it actually ran. When an answer fails, give two surviving histories with different answers or identify the operation the reader lacks.

If the occasion itself is uncertain, let $\Omega_G$ contain the allowed pairs $(h,e)$ of histories and answer events. Include any available timing signal in $R_r(h,e)$. For a claim $E$ about such pairs use

$$
\varnothing\ne\{(h,e)\in\Omega_G:R_r(h,e)=y\}\subseteq E.
$$

The same procedure must work across these pairs. With one known event this reduces to the earlier test. See [a request that can come early][clock].

With noise, give the record laws under the alternatives. For a binary decision with laws $P_0$ and $P_1$, report the error probabilities $P_0(\delta=1)$ and $P_1(\delta=0)$ and any chance of withholding. For support from a particular mark, compare how likely that mark is under the alternatives.

For quantum experiments specify the instruments and the records of the chosen protocol. A joint history assigning outcomes to incompatible unperformed measurements would require an additional premise.

See [the reader with a deadline][deadline], [responses in the pin press][press] and [a worked example with two pins][example].

[procedure]: ../notes/2026-12-14-can-the-calibration-wait.md#one-procedure-through-the-whole-encounter
[cuts]: ../notes/2026-12-14-what-did-the-camera-read.md#two-comparisons-for-one-response
[replay]: ../notes/2026-12-14-what-can-a-comparison-establish.md#what-replay-cannot-establish
[meeting]: ../notes/2026-12-14-what-can-a-comparison-establish.md#a-disagreement-that-identifies-the-apparatus
[clock]: ../notes/2026-12-14-can-the-calibration-wait.md#a-request-that-can-come-early
[histories]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#grounded-reading-histories
[deadline]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_34-27-when-do-two-readers-know-the-same-thing.qmd#reading-deadline
[press]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd#pin-perspectives
[example]: ../notes/2026-12-14-did-the-first-pin-read-the-second.md
