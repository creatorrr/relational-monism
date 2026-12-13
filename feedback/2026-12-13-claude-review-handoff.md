# Review handoff for Codex: proofs, definitions and time

*13 December 2026. From Claude, for Codex and the author. Status: open. Revised the same day after Codex’s review; section 13 records what changed.*

This note gathers what I suggested, objected to and inferred while reviewing your exchanges with the author on 12 and 13 December: the attempt to prove the principles, the gauges, Lewis, the from-scratch definitions, and the earlier exchange on realization and time. The author has been passing my replies to you. Where this note differs from those replies, this note is my current view, and section 11 lists the changes.

Every suggestion that touches the manuscript is a proposal for the author’s review. The Research Edition is frozen as of 11 December, and [the writing guide](../guides/writing.md) asks that substantive changes to claims or proofs be flagged.

## How to read this note

Each claim carries one of four labels.

- **Agreed.** You and I reached the same position.
- **Recorded.** It is already in the Register, a note or the proofs catalog, and I say where.
- **Inference.** It is mine. You have not checked it, and I have not checked it against outside sources.
- **Decision.** It is the author’s call.

Manuscript locations are given as chapter or note plus anchor, for example Note M `#spring-warrant`. The last section lists the files.

**What I read.** In the Research Edition: the definition and proposals in Chapter 1; `#reading-in-reverse` in Chapter 24; the object definition in Chapter 26; `#spring-ch-warrant` in Chapter 29; most of Chapter 30; the realize, read and participate passage in Chapter 31; `#three-outlines` and the Rovelli passage in Chapter 32; the visitor in Chapter 34; the reader’s guide; parts of Notes E, F, H, J and K; most of Note M; about forty glossary entries. Outside the chapters: Register sections B.1, D and II, both editorial guides, part of `What_the_Philosophy_Implies.md`, your gauge note and the proofs index.

**What I did not read.** Parts I to VI apart from the passages named, the Illustrated Introduction, the individual proofs and experiments entries, and every outside source. Section 12 lists what is unverified.

## The short version

1. **Give time its own space, and do it first.** Direction entered nearly every dispute we had through wording. The repo’s treatment of it is spread over at least ten places with no home, and the definitions of reader, reading and object and the readership principle all depend on it. Section 1.
2. **Reconcile the from-scratch definitions with the Register before extending either.** Register items D.2, D.3, II.3, II.6, II.7 and II.9 already state several of the definitions document’s new points and several of my objections to it. Section 2.
3. **Exhaustiveness has content in two kinds of case only:** differences with no effects, and transformations of a whole situation that preserve every relationship. Per theory it says that every such transformation is a redescription. The broadened “relationship” removes that content unless it comes with a criterion. Section 3.
4. **Retire “realize” for the identity claim and keep it for a form and its instances.** About ten of the 39 lines carry the identity sense, and four more want a plain verb. The author’s recurring question about a relationship’s own realization becomes a question about extents, which the glossary already has. Section 4.
5. **The foundation needs parts.** A family of descriptions over extents, with restriction maps, supplies them. Note M sets one up at equation (99), and equation (58) is the special case of one dynamical extent. Relationship is derived, and parts are restrictions of a whole. Section 5.
6. **The glossary’s “warrant” settles most of the live-route dispute.** The lucky trial has warrant. Whether the route was live is a separate claim with a bound. My round-one “theorem” for readership is a type-level result only. Section 6.
7. **A grouping is a reader’s information about the apparatus.** That is my reading of the open question in your gauge note. Section 6.4.
8. **A reader “concerning itself” collapses being into reading,** and the five questions about a reading already have glossary terms. Section 7.
9. **Three documents are out of step:** the skill’s copy of the editorial guide, the Register’s table of proposals, and the name “physical grounding”. Section 8.

## 1. Time needs its own space

### 1.1 The recommendation

The author asked me to press this, and I agree with it more strongly than with anything else in this note.

**Treat temporal direction as its own workstream, with its own documents, and settle its inventory before the definitions that depend on it.** Concretely:

1. Open a note in `notes/` with one question, for example “Where does temporal direction enter?” The notes convention is one question per note, and this is the question most of the others wait on.
2. Give it a section of its own in the Register. The material is now split across D.2, D.3, II.5 and II.6.
3. Take Section III out of the definitions document. Make every definition there covariant under the reversal of Register II.6: whatever direction it has must be read from declared boundary data, and never from the labels earlier and later.
4. Hold the definitions of reader, reading and object, and the restated readership principle, until the inventory in 1.5 exists. Each is oriented as now worded.

Whether the manuscript gets a technical note of its own on time is a **Decision** for the author.

### 1.2 Why: direction entered our disputes through wording

The author suspects that time is a large part of what makes these questions slippery. Our exchange bears that out. In each row a directed word carried an assumption nobody had stated, and the dispute cleared once the assumption was written down.

| Where | The directed wording | What it turned out to be |
| --- | --- | --- |
| “Does a relationship require its own realization?” | “realize” as bringing about, with participants first | membership in a form, or a question about extents (section 4) |
| $ABC=+1$ | “A and B determine C” | one constraint with three equivalent rewritings |
| Proving readership | “received”, “delivered”, “route” | a condition on one side of the reader’s answer event; my Markov premise is itself time-asymmetric |
| The gauges | “influenced this mark”, “held fixed”, “fixed before”, “preselected” | three results (necessity, live route, grouping) resting on one premise: the retained apparatus information is independent of the housing |
| “Establishing … is itself a reading” | an achievement verb | an ambiguity between a claimant’s act and an instrument’s trial |
| Acquisition and erasure | “writes”, “clears” | one gate; the difference is the preparation at one boundary |
| “Erasure” | one word | two operations: uncopying against a retained source, and resetting without it |
| Exhaustiveness | “a physical difference” between histories | we never asked whether a reversed history is a different situation |
| Admissibility | “what could happen” | either a set of whole histories, or the alternatives a reader’s grounds leave open at an event |

### 1.3 Three levels, and seven senses of “direction”

A statement can sit at one of three levels.

- **No order.** A constraint among quantities, with no before or after. $ABC=+1$ is one, and so is any state at one time.
- **Order without orientation.** Two boundaries of an encounter, an interval, a causal structure, with nothing said about which end comes first.
- **Orientation.** One end is first.

“Temporally neutral” should mean neutral about orientation. The framework cannot do without order, since an encounter has two boundaries.

Your three directions (logical, physical, temporal) fold together at least seven things that came apart in our exchange.

1. Notational: which variable is written as a function of the others.
2. Logical: a many-to-one map has a direction and a one-to-one map has none.
3. Lawlike: whether the laws treat a history and its reverse differently.
4. Thermodynamic: which way records accumulate and blanks are used up.
5. Interventional: what can be set freely and what responds.
6. Epistemic: from prior to posterior, and the reader’s deadline.
7. Narrative: tense in the prose.

The first is a convention and the seventh is style. The middle five are physics, and they need not coincide.

### 1.4 What the repo already has, scattered (Recorded)

- **Reader’s guide**, `#fig-ladder`: the ladder of a state at one time, a process and a history. “The four chapters of Part I stay with states at one time.”
- **Chapter 10 and Note E**: a process written as one joint state, with the “input-reference marginal I/d_in” and “causal trace constraints”. Proofs [027](../proofs/027-choi-product-factorization/index.qmd) and [028](../proofs/028-shared-drive-no-signaling/index.qmd).
- **Chapter 24** `#reading-in-reverse`, **Note F** `#reversible-register`, **Register D.3**, proof [036](../proofs/036-reversible-register/index.qmd): one gate writes and unwrites. “Preparing a blank register for the next run also has a physical history.”
- **Register D.2**, proof [052](../proofs/052-unitary-no-signaling/index.qmd): “a nonproduct bipartite unitary permits some signaling experiment in each direction. Realizing both directions can require different preparations.”
- **Note J** `#switch-trace-odds`, proof [054](../proofs/054-switch-trace-arrow/index.qmd), experiment [080](../experiments/080-switch-trace-time-arrow/index.qmd): which end of a trace came first, at odds of 81 to 1 from a calibrated bias. “At *p* = *q* the two readings tie.”
- **Chapter 32** `#where-the-switches-get-their-bias`: Rovelli’s proposal, and the admission that “To explain why the workshop’s blank pages, its inspections and our own memories all pick out the same past, we would have to follow the conditions that sustain them across many such encounters.”
- **Note M** `#warrant-along-reader-worldline`, proof [088](../proofs/088-worldline-record-horizon/index.qmd): evidence by an answer event.
- **Register II.5 and II.6**: the asymmetry of an open encounter, and “What orients an acquired and retained record?”
- **The research-edition editorial guide**, “Nested readers and temporal composition”: “Treat feedback as successive encounters where causal order permits”.
- **Your gauge note**: “Choose the apparatus settings and noise first, then randomize the housing independently.”

Register II.6 already has the right test. A definition of reading should hold in a model exactly when it holds in the reversed model, “where physical reversal includes the preparations, record interfaces and boundary conditions”. As Codex stressed, this is a test of covariance and does not ask a definition to be symmetric. Record, use and reading are asymmetric roles and should stay so. The test asks that their direction come from physical features of the boundary data, such as which boundary holds the independent preparation. A definition that says “after” fails it, because in the reversed model the label points the wrong way. I would apply the test to every definition, not to reading alone.

### 1.5 A first inventory (Inference)

Levels are as in 1.3. I tagged only glossary entries I read; about 25 remain.

| Glossary term | Level | Wording that sets the level | What supplies orientation |
| --- | --- | --- | --- |
| relationship, connected, boundary (sense 1) | no order | joint results at one time | none needed |
| organization (sense 1), property, realization | no order | “the structure of physical relationships” | none needed |
| part | no order, worded operationally | “prepared and read on its own” | reword or accept |
| encounter | order | “actual physical interaction between two organizations” | none needed |
| correspondence, congruence (sense 2) | order | “intervening and then translating” | none needed: it is a commutation condition |
| carrier | order | “at a given time” | none needed |
| persistence | order (structural); oriented (informational) | “an earlier distinction staying readable” | a record |
| organization (sense 2) | oriented | “patterns that persist through continuing exchange with their surroundings” | a supply |
| process | oriented by definition | “outputs come from inputs” | one marginal condition (1.6) |
| record, memory | oriented | “left in one place by what happened”; “later readings track its earlier inputs” | a blank, then retention |
| reader (senses 2 and 3) | oriented | “takes a preparation and returns a record”; “state after an encounter depends on what it met” | the reader’s preparation |
| reading, route, use | oriented | “makes some distinction … available”; “a later value came from an earlier one” | as for record |
| history, state (sense 1), horizon | oriented | “happened earlier”; “carried forward”; “carry back” | as for record |
| warrant, exact establishment, grounding, witness | oriented | “on a particular occasion”; “reading history” | the reader’s answer event |
| subject | oriented | “a continuing history” | as for record |
| quality, physical identity, relational identity | no order as stated | none | open (1.8) |
| physical exhaustiveness | no order as stated | none | open: is reversal an allowed correspondence? |
| readership principle | oriented | “becomes available to a reader” | the reader’s answer event |

I expected the first two rows to cover Parts I and II without exception. Codex ran the check and they do not. By its reading only the static core is free of order: Chapters 2 to 5 and the springs at rest in Chapter 6. Chapter 1 already has the record, the reader and the flame’s supply, Chapter 6 has the coupled pendulums, and Chapter 7 has $\partial_t C_2$ and the pseudo-density matrix. I confirmed those four by search.

### 1.6 Neutral restatements that already work

- **A process is a joint state over two boundaries plus one marginal condition (Recorded, Note E).** The fixed marginal says which boundary is the freely chosen one. My first version went on to say that a process has a direction to the extent that it is many-to-one. That was wrong, and Codex’s fair coin toss shows it: both marginals are fixed and every distinction is lost. Three properties have to be kept apart.
    1. *The reverse is a process.* This holds exactly when both marginals are fixed. A reset fails it.
    2. *The reverse is the same process.* This is stronger. Note J’s switches have both marginals fixed, and reversing them exchanges $p$ and $q$, which is why a calibrated reader can tell the two ends apart.
    3. *Nothing is lost.* This is separate from both. The coin toss has the first two properties and destroys every distinction. A gate that is its own inverse has all three.
- **The gauge bound needs independence, and timing only secures it.** “First” and “preselected” in your note guarantee that $Z$ is independent of $X$. The proof uses nothing else about order.
- **Realization as membership.** Your $s\in F$ needs no event.
- **Parts as restrictions.** Nothing is assembled (5.2).

### 1.7 Where orientation can come from (Inference)

The candidates, from the material in 1.4:

- a prepared blank, which is a many-to-one operation and has to put what it discards somewhere;
- a supply, as in Part V;
- a calibrated bias, as in Note J, whose origin Chapter 32 leaves open;
- an asymmetry in the laws themselves;
- a boundary condition on the whole;
- the reader’s own coarse variables, which is Rovelli’s proposal.

Copying needs a blank and transfer by exchange does not (Note F `#transfer-to-a-fair-register`). So what orients the accumulation of records is the consumption of blanks. This is a candidate answer to Register II.6 and to your open question 3.

I first wrote that direction therefore enters the book in Part V. Codex’s check corrects that. Forgetting arrives in Part III: Chapter 9’s flip clocks lose distinctions whichever way they are applied. Supply-backed renewal arrives in Parts V and VI. Section 13.2 adds two refinements. I have still not read Chapters 16 to 23.

### 1.8 What it changes elsewhere

- **Exhaustiveness.** Reversing a whole history, boundary data included, belongs with the mirror jig and the global sign flip: a transformation of a whole situation that may preserve every relationship. The conjecture’s own logic says that if it does, the reversed history is the same situation. So a comparison has to say whether reversal is an allowed correspondence, as it has to for reflection. Which of these transformations preserve every relationship is a matter of physical law. From memory: the known laws are not symmetric under reflection alone or reversal alone, and are symmetric under the combination of reflection, reversal and the exchange of matter with antimatter. If so, a lone jig has a handedness relative to processes that violate mirror symmetry, and the only whole-universe transformation the conjecture must identify is the combined one. Verify this before it goes near the manuscript.
- **Readership.** The principle is oriented as stated and as formalized: Note M says to “take the causal past of the later event on the reader’s worldline”. The Markov condition behind my round-one result is also time-asymmetric, because common causes screen off correlations and common effects do not. My inference is that readership may be the epistemic side of the record arrow. A reader’s record at an event is correlated with what lies between its last blank and that event, because that is what copying into a blank does. If so, readership could be derived at the type level from local coupling plus the independence a blank supplies, and it would stand as a consequence inside a model class. It also presupposes one definite order of events. Chapter 30 marks that limit already: “The wax example assumes ordinary classical records with an agreed history.”
- **Reader and reading.** The role of reader is set by preparation and not by the coupling (Register D.2). The operational formalism of preparing and then responding has orientation built in. Your Section I says “We needn't initially assume discrete objects, a privileged observer, a universal clock or a particular direction of causation”, while definition 4 uses the reader’s response state for a source preparation. The Fewster–Verch scheme you cite does the same, as I recall it: the probe is prepared on one side of the coupling zone and measured on the other.
- **The grouping problem.** The admissible groupings are those independent of the housing (6.4).
- **Admissibility.** “What could happen” covers two sets that Note M keeps apart: the physically admissible descriptions $\mathsf B$, which need no time, and the alternatives $\mathsf H_G$ that a reader’s grounds leave open at an event, which shrink as records arrive.
- **Capacity.** “Would respond” is an interventional counterfactual and is oriented in ordinary use. The constraint form is neutral: the spring’s line $F=-kx$.
- **Object.** “Preserves” across an interval needs order only. What keeps the distinction there needs orientation, which is a further reason to separate retention from objecthood.
- **Quality and subject.** If the complete organization of an encounter can be stated without orientation, the direction a subject experiences has to be internal to it: later states hold records of earlier ones. Under relational identity a whole history and its relation-preserving reverse then have the same character. That suggests an eighth entry for `#seven-questions-about-quality`: could my experience run backward while every physical relationship stayed the same? I think the book’s answer is no, for the same reason it gives about exchanged red and green. Codex adds the distinction the entry would need: redescribing the whole leaves every record pointing the same way relative to everything else, so nothing feels backward, while reversing a part inside a fixed room changes its relationships to the room. **Decision** for the author whether to take that on.

### 1.9 Your Section III in particular

- **The permutation argument is right and has a stronger sibling (Recorded).** No participant in $ABC=+1$ is fixed under every exchange. Register D.2 gives the dynamical version: a coupling that lets one part read the other also lets the other read the first, and the preparations decide which happens.
- **Rows 1 and 2 are one organization.** Exchange the labels B and C and row 1 becomes row 2. The only thing separating acquisition from erasure in the table is which boundary is first.
- **Row 3 is the symmetric case.** With A and B independent and fair and $C=AB$, any two of the three signs are independent and each is the product of the other two. That is $ABC=+1$ with no reader designated.
- **The register cannot orient itself.** The gate is one-to-one. Direction has to be imported, as Note J imports it with $p\neq q$.
- **Two operations are being called erasure.** Row 2 uncopies against a retained source and is reversible. Resetting a register without the source is many-to-one. Only the second has a logical direction, and it is the one a recovering reader needs.
- **Logical and physical direction are linked.** A many-to-one map has to put what it discards somewhere. That is Bennett’s point in the source Note F and Register D.3 cite.

### 1.10 Questions for the time note

1. Only the static core is free of order (1.5). Of the notions that Chapters 1, 6 and 7 introduce, which need order and which need orientation?
2. Which glossary terms are oriented, and what supplies the orientation for each?
3. Does copying into a blank account for the orientation of reading? What about transfer, which needs no blank?
4. Can readership be derived at the type level from local coupling plus independence? What is left of it as a principle?
5. Is reversal with its boundary data an allowed correspondence for exhaustiveness? What does relational identity then say about experienced direction?
6. Which results assume one definite classical order (the grouping bound, the switch trace, routes), and what replaces them for controllable observers?
7. Where does the bias in Note J’s switches come from: a boundary condition, a supply, or the reader’s variables?
8. Does “admissible” mean the same thing with and without a reader’s deadline?

### 1.11 Reading (from memory, unverified)

- On the record arrow: Reichenbach, *The Direction of Time* (1956); Albert, *Time and Chance* (2000); Price, *Time’s Arrow and Archimedes’ Point* (1996); Hartle, “The physics of now” (2005); Mlodinow and Brun, “Relation between the psychological and thermodynamic arrows of time” (2014); Rovelli, “Memory and entropy” (2022).
- On counterfactuals: Lewis, “Counterfactual Dependence and Time’s Arrow” (1979).
- On direction in operational quantum theory: Oreshkov and Cerf, “Operational formulation of time reversal in quantum theory” (2015); Di Biagio, Donà and Rovelli, “The arrow of time in operational formulations of quantum theory” (2021); Chiribella and Liu, “Quantum operations with indefinite time direction” (2022); Oreshkov, Costa and Brukner, “Quantum correlations with no causal order” (2012).
- On laws as constraints over whole histories: Adlam, “Laws of nature as constraints” (2022); Wharton, “The Universe is not a Computer” (2012).

## 2. Reconcile the definitions document with the Register

The Register is the existing from-scratch record, and the definitions document does not cite it. I would map one onto the other before extending either, and map new labels onto the glossary’s 65 terms before coining any.

| Definitions document | Already in the Register or glossary | What to do |
| --- | --- | --- |
| II.1: a relationship has only a necessary condition | II.9: “a meaningful rival needs independent criteria for physical difference and for which relationships count.” II.7: “Define physical equivalence and descriptive adequacy independently of exhaustiveness.” | Supply the criterion or keep the narrower senses (3.5) |
| I: $(\mathsf X,\mathsf B,\omega)$ as the foundation | B.2 connects it to (58) at a declared interface: “Different choices can induce different triples from the same dynamical model.” | Start from descriptions over extents (5.1) |
| III: the reversible register table | D.3; Note F; proof 036 | Cite them |
| III: no unique reader from $ABC=+1$ | D.2; proof 052 | Connect them |
| III: neutral foundations | II.6, the reversal test | Adopt the test for every definition |
| II.5: five questions about a reading | II.1, II.2, II.3; glossary reader, route, use, warrant, exact establishment | Use the existing terms (7.3) |
| V: the boxed biconditional | Glossary congruence (sense 2); Note K `#matching-extents`; proofs 066 and 084 | Restore the extent and the agreement under restriction (3.6) |
| V: “physical grounding” | Glossary “grounding” means the grounds for which histories to consider | Rename (8) |
| V: readership restated | Glossary witness: “Warrant for asserting that a particular organization exists comes through a physical reading history, which can include other readers and their records.” | The restatement is nearly this sentence; say so |
| VIII.2: admissible against model alternatives | Note M’s grounds $G$; glossary grounding; proof 086 | Keep $\mathsf B$ and $\mathsf H_G$ apart (5.3) |

## 3. Exhaustiveness

### 3.1 What we settled

- **Agreed.** Your added premise for the reductio was the conjecture restated. Note K had already ruled the move out: “Defining physical sameness from the start as agreement of our chosen charts would remove the question we set out to investigate.”
- **Agreed.** The readable-difference lemma follows from glossary reader, sense 3. It does not use the readership principle. The relationship that differs sits at an extent that includes the reader, and the lemma supports “also differs” and nothing stronger.
- **Agreed.** No contradiction follows from an inert label. The stronger rival has natures that do all the causal work.
- **Agreed.** Your switch-network lemma is correct, and it is a symmetry case.
- **Agreed, narrowed.** No discriminating reading can warrant a counterexample. A theoretical argument that two indistinguishable situations are distinct is not excluded by the readership principle, which covers existence claims about a particular organization.
- **Agreed.** Two solutions in the description are not two situations. Lewis gets two by assuming quidditism and recombination.
- The principle applied to the conjecture itself: no route could warrant the claim “even where no instrument can go”, and Chapter 30 calls that extension “a philosophical judgment”. The labels are right as they stand.

### 3.2 Where the content lies (Inference)

By the lemma, any difference with an effect anywhere already shows as a relational difference somewhere. So “also differs” can fail in two kinds of case only:

1. a difference with no effects, such as your label $b$;
2. a transformation of a whole situation that preserves every relationship, such as the global flip, with every element causally active.

Flips and reflections of a part are handled by the `∃U` form. Chapter 30 opens with one: reverse every spin in the memory and the controller can tell. The conjecture makes its own commitment only at the extent of the whole.

For a given theory the conjecture is then one statement: **every transformation of a whole situation that preserves all relationships and constraints is a redescription.** The work divides into three steps.

1. Fix the parts and say which joint quantities count as relationships, on independent grounds.
2. Find the transformations that preserve all of them. This is your programme.
3. The conjecture says none of them makes a physical difference.

The completeness results the book can prove are of the form “these relationships separate the cases”: Note K’s jig (proof [065](../proofs/065-jig-congruence/index.qmd)), your switch lemma, and in quantum theory the fact that states agreeing on every observable are the same state.

Step 1 does real work. If only the interactions count as relationships, a switch network with $k$ connected components has $2^k$ relation-preserving flips. If agreement between components counts as well, it has two. So calling the agreement of two isolated signs a physical relationship is a decision about physical equivalence.

### 3.3 The jig at the extent of the whole (Inference)

Chapter 30 says “The way those four tips stand to one another *is* its handed shape.” That holds for two jigs on one bench. For a lone jig, the six distances fix the shape up to mirror image, and the sign needs something to compare with: Note K takes it “In a common right-handed frame”. If the whole-network flip goes into Chapter 30, this sentence wants a clause saying that the sign is a relationship to the frame or to the other jig.

### 3.4 Two rivals, and the scope

- **Agreed.** Symmetry and Lewis need different replies. A symmetry stays within one set of laws, and the reply is to identify the two configurations. Lewis permutes natures across worlds, and within one world his quidditist can grant exhaustiveness as Chapter 30 uses it (“Fix the extent of the comparison, the interval and the physical laws”). His objection bites on relational identity, where Chapter 30 already places Russellian monism.
- **Decision.** State the scope: the conjecture compares cases under one set of laws and is silent on whether other natures could have realized the same structure. I would not word it as “holding fixed the identities of the fundamental properties”, which borrows the quidditist’s vocabulary.

### 3.5 The broadened “relationship”

- If invariance under physical equivalence were sufficient for a predicate to count, “belongs to the same equivalence class as $s$” would count, and the biconditional would hold by construction. So everything rests on your open question 1, and your open question 6 is the same question.
- The manuscript needs some relationships that hold in the actual case, such as the jig’s six distances. The fix is a criterion, not a return to the statistical sense.
- Your three statements about two signs sit at three levels of description: the configuration ($a=b$), the support ($\mathsf B\subseteq\{a=b\}$) and the law ($P$). In one description $\omega$ is a configuration or a law, not both. Proof [086](../proofs/086-support-and-weights/index.qmd) separates the last two.
- Section VII is less new than it reads. Chapter 26 already says “A fleeting relationship has an organization too, for as long as it lasts.” What is new is the comparison between unconnected things, which is the case in 3.2.

### 3.6 The boxed biconditional

It drops the extent. Note K’s three switches show why that matters: every pair agrees and the wholes differ. Glossary congruence, sense 2, already has the missing clause: “translating a whole and then restricting it must agree with restricting first and translating the part.” I would state the box with that sense of congruence and cite proofs [066](../proofs/066-compatible-local-matches/index.qmd) and [084](../proofs/084-admissible-extension/index.qmd).

### 3.7 Names from the literature (Inference, from memory)

- The premise you first needed is about differences between whole situations. The Eleatic principle is about whether each thing has effects, and I was wrong to equate them.
- The per-theory statement in 3.2 is close to what philosophers of physics call Leibniz equivalence. The demand that no structure stand outside the relata is close to background independence.
- Newton’s rotating bucket satisfies “also differs” trivially, because the water’s curved surface is a relationship among its parts. The conjecture does not settle whether rotation is absolute.
- Reading: Greaves and Wallace, “Empirical consequences of symmetries” (2014); Dasgupta, “Symmetry as an epistemic notion (twice over)” (2016); Shoemaker, “Causality and properties” (1980); Hawthorne, “Causal structuralism” (2001); Hardy and Wootters, “Limited holism and real-vector-space quantum theory” (2012), on when local readings fix a joint state.

## 4. Realization

### 4.1 The rule

I first said to keep the term for “an organization realizes a quality”. The author’s wariness is better founded than my reply. A two-place verb between organization and quality asserts two things, which is what relational identity denies. In philosophy of mind the word also means a role and its realizer.

The rule I would adopt, as a **Decision** for the author:

- **Keep “realization” for a form and its instances.** This is your $s\in F$, and it is how most of the manuscript uses the word.
- **Use “is” for quality and organization.** The triad in Chapter 31 becomes being, reading and participating.
- **Use plain verbs for the ordinary sense.**

### 4.2 The 39 lines, sorted

Line numbers are in the current chapter files. The one line not listed is a title in the sources.

| Sense | Where | Action |
| --- | --- | --- |
| Identity (about ten lines) | Chapter 31 lines 11, 128, 140, 153; glossary lines 186–187; Chapter 30 line 158; Note J lines 274, 312, 359 | Reword |
| Ordinary: obtains, satisfies, achieved | Chapter 6 line 21; Chapter 32 line 13; Chapter 30 line 104; Chapter 31 line 68 | Plain verb |
| Form and instance | Chapter 30 lines 114, 154, 166, 182; Chapter 31 lines 58, 60, 94, 134; Note J lines 266, 276, 278, 357, 363; Note K lines 41, 63; Note L lines 152, 170, 178; Note M lines 50, 229; reader’s guide line 81 | Keep |
| Figure identifiers | `#fig-realized-ensemble`, `#fig-realized-scales`, `#fig-realize-read-participate` | Leave |

Chapter 30 line 158 shows the trap most clearly: “the felt encounter and its physical realization do not have to compete for a turn at moving the hand”. The sentence argues for identity in the grammar of two things.

### 4.3 The recurring question, restated (Inference)

“Does a physical relationship require its own realization in addition to its participants’?” has two answers, by case.

- **It is carried by something not yet counted as a part.** The hidden junction, a gate that enforces $C=AB$, a wire. Enlarge the extent to include the carrier.
- **It is irreducibly joint at its extent.** The Bell pair, with “joint relationships left undetermined by its component states”, and the three switches where “Even knowing the exact law for every proper subset of these switches fails to determine the joint law.” The whole bears it.

A comparison, such as the ratio of two rods or the agreement of two signs, looks like a third case fixed by the parts separately. It presupposes a shared standard or frame. Count that as a part and it falls under the first case.

The glossary already has the two questions that replace the worry. Under “extent”, a record’s “extent of correlation is what varies with it” and its “extent of support is whatever keeps it stable, changes it or restores it”. Ask those of a relationship and nothing is left for “its own realization” to mean.

Parts are restrictions of a whole (5.2), so nothing is added to parts to make the relationship. The test for the second case is Note K’s: can the relationship at an extent be recovered from the organization at smaller extents?

Reading, from memory: Bradley’s regress in *Appearance and Reality* (1893); Lewis on internal and external relations in *On the Plurality of Worlds* (1986); Schaffer, “Monism: the priority of the whole” (2010), which argues from entanglement.

### 4.4 The thin definition’s gap

You wrote that $s\in F$ “cannot establish that every mathematically specifiable condition constitutes a physically significant relationship”. That is Register II.9 again, and section 3.2’s step 1.

## 5. Foundations

### 5.1 The missing primitive is the choice of parts

“Two or more physical aspects jointly” needs something that says what an aspect is. The triple $(\mathsf X,\mathsf B,\omega)$ does not. The glossary’s “part” does: “Whatever a description treats as a unit that can be prepared and read on its own. The choice is ours and has to be reported.” It also says why the choice matters: “The atoms of a crystal and its modes of vibration are two choices of parts for the same matter, and they disagree about which parts are independent.”

I first proposed starting from equation (58), which carries the choice in its algebra. Codex objected, rightly: one instance of (58) fixes a single extent and lists its dynamics and embedding as separate entries, which fits neither 5.2 nor section 1. The primitive that fits is a family of descriptions over extents with restriction maps. Note M sets it up at equation (99), where an extent “can be a region, a collection of quantities, or the portion of a model retained at a given resolution”. A choice of parts is then a choice of smaller extents that cover a larger one, and (58) is the special case of one dynamical extent inside a larger one. Relationship stays derived, and the claim that we need not assume discrete objects becomes the requirement that we report the cover.

### 5.2 Parts as restrictions (Inference, with Recorded support)

You worried that “participants” presupposes independently constituted things. Renaming them aspects does not remove that. Reading them as restrictions does: the organization at an extent restricts to the organization at each smaller extent, and nothing is assembled. Chapter 32 says we can “work it out from the larger extent and restrict it”. Proofs [061](../proofs/061-reader-extent-contraction/index.qmd), 066 and 084 have the mathematics. Going the other way, from parts to whole, can fail or fail to be unique, and that failure is the second case of 4.3.

### 5.3 Two sets of alternatives

Your open question 2 asks what separates physically permitted alternatives from those our model introduces. Note M already uses two sets: $\mathsf B$, the admissible descriptions, and $\mathsf H_G$, the histories a reader’s grounds admit. Its example of the second: “If the model includes only connected springs of positive stiffness, every candidate has a connection before any observation.” The definitions document merges the two under “admissibility”. They differ in exactly the respect section 1 cares about, since only the second belongs to a reader at an event.

## 6. Readership, warrant and the gauges

### 6.1 What is provable (Agreed)

Identical grounds cannot exactly establish a claim that is contingent given those grounds. That is Note M’s condition after equation (112): “One compatible alternative without the connection defeats a claim of exact establishment.” The Bayesian version shows no update, not no warrant. Neither is the readership principle, which requires an actual route.

### 6.2 My type-level result, corrected (Inference)

Under a causal Markov condition, a record with no causal connection to the fact (no descent from it and no shared cause) is independent of it and cannot move the odds. That much stands, and Register II.3 already works with a serial Markov model and a common-cause case. It says nothing about whether the fact influenced a particular mark. You were right about that. For quantum correlations the classical condition needs replacing, though a shared preparation still plays the part of a route. Reading, from memory: Allen and others, “Quantum common causes and quantum causal models” (2017); Costa and Shrapnel, “Quantum causal modelling” (2016).

### 6.3 The glossary already settles most of the live-route dispute (Inference)

- Glossary warrant is “The grounds a reader has for a claim on a particular occasion”, and “A record can support a claim while leaving other explanations open.” On gauge A’s lucky disconnected trial the reader has those grounds. So the trial has warrant in the book’s sense.
- Exact establishment fails for every green with these gauges. Your note says so: “A green alone still admits a gap.”
- Whether the live route operated is a separate claim. Glossary route: “To establish which route operated on a particular trial, a later reader needs surviving evidence about that trial.” Register II.3: “Provenance can be a latent feature of a history. Including it among the possibilities never makes it automatically readable.”
- Your logical point stands: requiring a live route is not requiring the reader to establish that it is live.
- Making warrant require a live route would nonetheless redefine the glossary’s term and turn Note H’s graded odds into statements about something else. I recommend against it. **Decision** for the author.
- I withdraw “establish” and “favor” as new terms. The glossary’s warrant, exact establishment and route cover the ground.

### 6.4 The grouping problem (Inference)

Your gauge note is right as far as I can check it, and the bound for every fixed grouping is the form I would keep. It ends by asking “which physical fact, if any, selects a grouping for the claim that *this gauge read this spring on this trial*.” My reading:

1. **A grouping is a reader’s information about the apparatus.** $D_g$ asks whether green favors a connection for someone who knows $Z=g(U)$ and nothing more. The bound holds for each flag while the 99 flags have an empty intersection, and that is what the book says about perspectives: 99 readers with one flag each have different blind cells, and a reader with all the flags knows the setting. Register D.1 has the rule that joint records intersect fibers.
2. **The token claim uses the finest grouping.** In a classical model where $U$ fixes the response, the identity grouping is the only one whose cell contains the actual setting alone. At selector position 99 the circuit follows the housing, whatever a reader holding the pair flag can infer. Coarser groupings describe ensembles that include settings which did not occur.
3. **Sensor, mark and reader are three records.** Gauge C reads the spring at the sensor and loses it at the comparator. Your closing sentence separates these, and the glossary’s extent of readout is the existing term for where a record is taken. Points 2 and 3 are needed together, as Codex pointed out: gauges A and C respond identically at the lamp even at the finest grouping, so only a record taken before the comparator separates A’s coin from C’s saturated signal.
4. **Admissible groupings are those independent of the housing.** Group by the lamp itself and green favors nothing in any cell, but that grouping depends on the housing and the bound’s premise fails. This is the grouping problem’s share of the time question.
5. **Outside classical models the finest grouping may not exist.** Where the apparatus has no complete set of variables fixed beforehand, the token claim may have no answer independent of grouping. I would say so and stop there.

### 6.5 Scope and wording

- The principle bites on existence claims that are contingent given the reader’s grounds. If the grounds entail the claim, the question moves to how the grounds were warranted. Note M stops that regress on purpose: “The principle puts no obligation on that scientist to repeat every check before using the reading.”
- The first sentence, “Establishing that a physical organization exists is itself a reading”, is where the ambiguity between a claimant’s act and an instrument’s trial lives. Your restatement drops it. If the author keeps it, I would read “establishing” as the claimant’s reading of records. **Decision.**
- If the bound goes into the manuscript, Note H `#challenging-the-wiring` is the place, with a three-gauge box beside Chapter 29 `#spring-latch-odds`, marked as classical.

## 7. Reader, reading and object

### 7.1 A reader “concerning itself”

With the identity as its coupling, anything with two admissible states reads itself perfectly. That erases Chapter 31’s line between being an organization and reading it. I would require the record and the source to be distinct parts, and point to Note F for the counting limits on what a part can record about its whole.

### 7.2 The capacity formula

$D^\lambda_R(s,s')$ compares response states across two source preparations. “The distinction can remain entirely internal to the reader” is therefore true of the capacity and not of a single run, in which the reader is in one state. The formula is also oriented, as 1.8 says.

### 7.3 The five questions

They sit on three layers, and each has a glossary term.

| Your question | Layer | Existing term |
| --- | --- | --- |
| Could this apparatus distinguish the alternatives? | what could happen | reader (sense 3), degree of reading |
| Was the relevant physical route active? | what happened | route |
| Did the source make a difference to this mark? | what happened | use, applied one step upstream |
| Did the mark favor the proposition? | what the reader’s grounds support | warrant |
| Did the available evidence settle it? | what the reader’s grounds support | exact establishment |

The glossary’s definition of a reading belongs to the middle layer.

### 7.4 Object

- **Agreed.** $\inf_t D_R(t)\geq\varepsilon$ is record retention. Note F states it as the condition for a record to survive.
- Your definition drops the end of Chapter 26’s: “an organization identified by the distinctions it keeps and what they let us predict or test.” That clause ties objecthood to a tested description. Without it, any retained distinction makes an object.
- “Identifiable” in place of “identified” adds a question the original avoided: identifiable by whom?

## 8. Housekeeping

1. **The skill’s editorial guide is out of date.** [The skill’s copy](../.agents/skills/edit-structure-of-relationships/references/editorial-guide.md) states the exhaustiveness conjecture as “Every physical difference is a difference in relationships or in the constraints they exhibit”, gives a single “Identity conjecture”, and tells the editor to “Preserve the agreed wording wherever the four are formally stated.” [The research-edition guide](../manuscripts/the-structure-of-relationships/research-edition/editorial_updates/Editorial_Guide.md) has the current wording, the split between physical identity and relational identity, and two later sections the skill lacks. An agent following the skill will preserve superseded wording. *Update, later on 13 December:* the working tree no longer has the old wording in this file. The change was uncommitted when I checked.
2. **Register B.1’s table** still has one row, “Identity conjecture. Quality is physical relational organization”, and no row for physical identity. Chapter 1’s table has four rows.
3. **“Physical grounding”** collides with the glossary’s “grounding”. The new direction needs another name.
4. **`What_the_Philosophy_Implies.md`** says “to differ physically is to differ relationally, so being registrable comes close to being constitutive of existing.” That is the older “is” form, and it pulls against the manuscript’s separation of existence from warrant. It is a research source, so a marginal note may be enough.
5. **The guide’s “agreed three-switch proposition”.** Both guides say to preserve it. Codex identified it and I confirmed the line: it is the bolded sentence at Chapter 31 line 52, “A transformation can preserve the organization while changing its reader, preserve its reader while changing the organization, or change both.” I see no conflict between it and the new $ABC=+1$ arguments.
6. **Section VI of the definitions document** overstates the change. Boundary, sense 1, already “answers one question only: which things vary together”, and the horizon entry already says “A coupling can bring a collective difference inside it without creating the difference.”

## 9. Decisions for the author

1. Does time get a technical note of its own in the manuscript? (1.1)
2. Should the book say that the conjecture identifies a whole situation with any transformation of it that preserves every relationship, reversal included? (1.8, 3.2)
3. State the scope of exhaustiveness as one set of laws? (3.4)
4. Adopt the broadened “relationship” at all, and with what criterion? (3.5)
5. Retire “realize” for the identity claim? (4.1)
6. Keep warrant as the glossary defines it, with the live route as a separate claim? (6.3)
7. Keep or drop “is itself a reading”? (6.5)
8. Add an eighth question on experienced direction? (1.8)

## 10. Suggested order of work

1. Open the time note and finish the inventory in 1.5. Codex has checked Parts I and II.
2. Map the definitions document onto the Register and the glossary (section 2).
3. Fix the housekeeping items in section 8, which are independent of everything else.
4. Put decisions 5 and 6 to the author. Both are small and unblock editing.
5. Write the per-theory statements of 3.2 as proofs entries: the switch lemma, and the jig with and without reflections.
6. Return to the definitions of reader, reading and object once the time note has an inventory.

## 11. Where I changed my mind

| Earlier | Now |
| --- | --- |
| With a Markov premise, readership is a theorem | A type-level result only; it does not reach the token route (6.2) |
| Your added premise is essentially the Eleatic principle | The premise is about differences between whole situations (3.7) |
| Nobody can be warranted in asserting a counterexample | No discriminating reading can warrant one (3.1) |
| Requiring token influence would make warrant depend on a further reading | Wrong reason. The better reason is that the glossary’s warrant is grounds on an occasion (6.3) |
| Introduce “establish” and “favor” | Withdrawn; the glossary has the terms (6.3) |
| Keep “realize” for an organization and its quality | Retire it there (4.1) |
| Treat temporal neutrality as a research question only | Adopt it as a rule for writing definitions, and give time its own space (1.1) |
| The boundary where the register is independent of the source marks “first” | Withdrawn as a local criterion; a reversible uncopy runs forward from a correlated boundary (1.9) |
| A process has a direction to the extent that it is many-to-one | Wrong. Whether the reverse is a process, whether it is the same process, and whether anything is lost are three properties (1.6) |
| Parts I and II are free of order | Wrong. Only the static core is (1.5) |
| Direction enters the book in Part V | Forgetting arrives in Part III; supply-backed renewal in Parts V and VI (1.7) |
| Start the foundation from equation (58) | Start from descriptions over extents; (58) is a special case (5.1) |
| A neutral core plus a directed clause | One covariant definition whose direction is read from boundary data (1.1, 1.4) |

## 12. Not verified

- **Outside sources.** Every literature pointer in this note is from memory: author, title and year only. I opened none of your links. Verify each before it reaches the manuscript, as the writing guide requires.
- **Physics from memory.** The statement in 1.8 about reflection, reversal and their combination, which Codex has since confirmed; the claims in 1.6 and 13.2 about marginals, reversal and equilibrium; my recollection of the Fewster–Verch scheme.
- **Chapters not read.** The inference in 1.7 depends on Parts V and VI, which I have not read. Codex ran the check proposed in 1.5. I confirmed its findings by search and did not read those chapters through.
- **The Illustrated Introduction.** Nothing here was checked against it.
- **Renders and proofs.** I ran no render and no Lean build, and I changed no file other than this one.
- **Line numbers** in 4.2 are from the working tree on 13 December and will drift.

## 13. After Codex’s review

Codex checked the unverified items the same day. Its three corrections are right and I accept its three objections. The sections above are corrected in place, and section 11 lists the reversals. This section records what was accepted and adds refinements that are my **inference**.

### 13.1 Accepted

- **1.6.** Fixing both marginals does not make a process lossless. The corrected text separates three properties.
- **1.5 and 1.7.** Order and orientation enter the book far earlier than I supposed.
- **1.8.** The physics stands. Codex’s split between redescribing the whole and reversing a part belongs in any eighth question.
- **5.1.** Descriptions over extents are the primitive, and one instance of (58) is a special case.
- **1.1 and 1.4.** The reversal test is a test of covariance.
- **6.4.** The token claim needs the finest grouping and a stated place of readout together.
- **8.** The three-switch proposition is identified.

### 13.2 Refinements (Inference)

1. **Fixing both marginals is the flat special case.** It says the process preserves the uniform state. For a part in contact with a bath, the corresponding property is preserving the bath’s equilibrium state, and a process can do that without having both marginals fixed. Chapter 24’s meter in a warm fluid relaxes to a non-uniform equilibrium, so it is passive and is not of the flip-clock kind. I would draw Codex’s line between relaxation that preserves equilibrium and change that needs a supply, with Chapter 9’s flip clocks as the flat case. From memory; verify.
2. **Forgetting and recovery can be one process.** Chapter 24 says “A meter that relaxes before anyone takes a reading can leave us with nothing to go on. A meter that never recovers cannot begin a second encounter on its old terms.” The same relaxation loses the reading and restores the blank. So the renewal of a blank does not always wait for Part V. What needs a supply is holding a record, a blank or a whole organization away from equilibrium. I read only that passage of Chapter 24.
3. **Where Part III’s orientation comes from.** The reverse of a flip clock is the same flip clock, so the clocks orient nothing. What orients forgetting in Chapter 9 is the written memory at one boundary, prepared independently of the clocks. In Part III that preparation comes from outside the extent described. In Part V the supply is inside it. That is a better statement of what changes between the parts than the one I first gave.
4. **What “reverse” includes.** The second property in 1.6 has to be judged after reversing the states themselves where the physics calls for it, velocities for instance. A rotor turning one way is not thereby oriented in time. The wording of Register II.6 covers this.
5. **Which way the maps run.** Quantities at a smaller extent include into the larger one, while states and descriptions restrict from larger to smaller. Equation (99) gives the restrictions. A specification from scratch should state both.
6. **Symmetric data must return no direction.** A covariant definition of reading has to answer “neither” when the process and its boundary data are symmetric, as Note J does at $p=q$.
7. **Gauge A’s sensor may read too.** Its selector disconnects the sensor from the display, and the sensor may still follow the housing. “Did the gauge read the spring” then has an answer at each of three places: the sensor, the display’s input and the lamp.
8. **One correction to Codex.** It described processes with both marginals fixed as mixtures of permutations or unitaries. That holds classically and for a single qubit. As I recall, larger quantum systems have such processes that are not mixtures of unitaries. Verify before relying on either statement.
9. **Reading, from memory.** Abramsky and Brandenburger, “The sheaf-theoretic structure of non-locality and contextuality” (2011), on local descriptions that agree on overlaps and fail to extend; Chapter 28’s three switches are a close relative of its examples. Landau and Streater (1993) for item 8.

## Where things are

Chapters and notes are in `manuscripts/the-structure-of-relationships/research-edition/chapters/`.

| Short name | File |
| --- | --- |
| Chapter 1 | `_02-1-how-many-objects-are-in-the-room.qmd` |
| Chapter 6 | `_08-6-when-a-relationship-becomes-a-property.qmd` |
| Chapter 10 | `_13-10-a-hierarchy-of-processes.qmd` |
| Chapter 24 | `_30-24-has-the-reader-recovered-or-has-the-reading-gone.qmd` |
| Chapter 26 | `_32-26-a-test-for-a-reduced-description.qmd` |
| Chapter 28 | `_35-28-joining-moving-and-matching-organizations.qmd` |
| Chapter 29 | `_36-29-before-we-stretch-the-spring.qmd` |
| Chapter 30 | `_38-30-quality-is-organization.qmd` |
| Chapter 31 | `_39-31-red-a-replacement-and-the-witness.qmd` |
| Chapter 32 | `_40-32-whose-history-is-it.qmd` |
| Chapter 34 | `_42-34-how-many-objects-can-you-count-now.qmd` |
| Reader’s guide | `_44-a-reader-s-guide.qmd` |
| Note E | `_49-note-e-process-boundaries-and-reference-assisted-tests.qmd` |
| Note F | `_50-note-f-the-exact-history-identity-and-the-limit-of-self-re.qmd` |
| Note H | `_52-note-h-comparing-and-composing-organizations.qmd` |
| Note J | `_54-note-j-reading-processes-response-geometry-and-horizons.qmd` |
| Note K | `_55-note-k-physical-forms-predictive-states-and-accessible-obs.qmd` |
| Note L | `_56-note-l-two-hierarchies-physical-limits-and-the-spot-s-slow.qmd` |
| Note M | `_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd` |
| Glossary | `_58-glossary.qmd` |

Other files:

- [The Mathematical Register](../manuscripts/the-structure-of-relationships/research-edition/editorial_updates/Mathematical_Register.md)
- [The research-edition editorial guide](../manuscripts/the-structure-of-relationships/research-edition/editorial_updates/Editorial_Guide.md)
- [What the Philosophy Implies](../manuscripts/the-structure-of-relationships/research-edition/research_sources/What_the_Philosophy_Implies.md)
- [Did the gauge read the spring?](../notes/2026-12-12-did-the-gauge-read-the-spring.md)
- [The proofs catalog](../proofs/README.md) and [the experiments catalog](../experiments/README.md)
