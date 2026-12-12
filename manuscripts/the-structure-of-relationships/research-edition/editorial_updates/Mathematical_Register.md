# The Structure of Relationships

## Consolidated mathematical register and research agenda

The classifications in Part I refer to the *Quality and History* edition from which this register began. “Existing” identifies a manuscript result or an immediate consequence. “Simplification” gives existing content a shorter expression. “Amendment” supplies a qualification or an explicit operational definition. “Addition” identifies a result worth incorporating, including established results from other fields. Some topics occupy two categories because the book can advance a conjecture before anyone has devised a test for it. Part II takes account of the spring and gauge calculations in Chapter 29 and Notes H and M of the current edition.

## I. What belongs in the manuscript

### A. Existing formulations and immediate consequences

**1. Connected relationships and independence.** For a state on specified tensor factors, equation (5) defines $K_{AB}=\rho_{AB}-\rho_A\otimes\rho_B$. Equations (8)–(9) give the all-order construction and its inverse. Writing $\Pi(S)$ for the partitions of $S$,

$$
K_S=\sum_{\pi\in\Pi(S)}(-1)^{|\pi|-1}(|\pi|-1)!\bigotimes_{B\in\pi}\rho_B,
\qquad
\rho_S=\sum_{\pi\in\Pi(S)}\bigotimes_{B\in\pi}K_B .
$$

Across a cut, write $L=\sum_{S\text{ crossing }A|B}\|K_S\|_1$. Equations (11)–(12) give $\|\rho-\rho_A\otimes\rho_B\|_1\leq\min(2,e^L-1)$. Vanishing crossing terms characterize product structure. Equation (15) gives $\|K'_S\|_1\leq\|K_S\|_1$ for separate local channels. These results concern the chosen state description.

**2. Constraints and their order.** Equation (107) gives the closure of a finite set of admissible words under tests on up to $k$ coordinates,

$$
\mathsf B^{(k)}=\bigcap_{1\leq |S|\leq k}r_S^{-1}\bigl(r_S(\mathsf B)\bigr).
$$

$\mathsf B\subsetneq\mathsf B^{(1)}$ means some combination of individually admissible values is forbidden. When every word is possible, correlations can still change its probability. Note M explicitly distinguishes these two cases, and also distinguishes the order of support exclusions from the order of connected cumulants.

**3. Constrained descriptions, restrictions and extensions.** Note M gives $\mathcal C_U=(\mathsf X_U,\mathsf B_U,\omega_U)$, with $\omega_U\in\mathsf B_U\subseteq\mathsf X_U$. Equation (98) is the resting-spring instance. For $W\subseteq V\subseteq U$, equation (99) gives $r_{UU}=\mathrm{id}$, $r_{UW}=r_{VW}\circ r_{UV}$, and the inherited possibilities are $\mathsf B_{V\mid U}=r_{UV}(\mathsf B_U)$. Equation (100) gives

$$
\operatorname{Ext}_U(A_1,\ldots,A_m)=\mathsf B_U\cap\bigcap_i r_{UU_i}^{-1}(A_i).
$$

The extension set records incompatibility, uniqueness or residual ambiguity at the declared resolution, after identifying equivalent descriptions.

**4. Dynamics and sameness of form.** For a pair-interaction Hamiltonian, equation (66) places crossing terms $\mathrm{Tr}_j[V_{ij},\rho_{S\cup\{j\}}]$ in the equation for $\dot\rho_S$. At a bipartite product input, equation (67) gives

$$
\dot K_{AB}=-\frac{i}{\hbar}[V-V_A\otimes I-I\otimes V_B,\rho_A\otimes\rho_B],
$$

with $V_A,V_B$ the effective local terms obtained by averaging over the other input. This derivative can vanish for a particular preparation despite genuine coupling. For corresponding processes, (57) asks for $T\circ\mathcal E_u^A=\mathcal E_u^B\circ T$. Note K's $q\circ F_u=\overline F_u\circ q$ is the reduced-dynamics version. Exact descriptive congruence in Note M additionally calls for a physically interpreted invertible $f$ preserving admissible sets, actual values, relevant couplings, laws, interventions and restrictions. A many-to-one reduction can predict its chosen readouts while discarding other relationships.

**5. Record discrimination, certainty and Gaussian composition.** Equations (28)–(29) use the contractive distance $d_{\mathcal R}(a,b)=\tfrac12\|\mathcal R(\rho_a)-\mathcal R(\rho_b)\|_1$. For two equiprobable alternatives, (32)–(33) yield $\|K_{H:S}\|_1=d$ and $P_{\rm success}=(1+d)/2$. For prior $p=P(H=1)$, (73) gives $\|K_{H:S}\|_1=4p(1-p)d$, while (74) uses $P_{\rm success}=(1+\|p\rho_1-(1-p)\rho_0\|_1)/2$. For classical records $d$ is total variation. Equation (45) evaluates it for equal-covariance Gaussians. In (56), $D_{AB}^2=D_A^2+D_B^2$ adds squared mean separations for conditionally independent Gaussian blocks with the stated noise model. With different fixed covariance blocks, use their squared Mahalanobis separations. Total variations themselves do not add.

**6. A record that settles a claim.** For a deterministic $R$, (111) gives $\varnothing\ne\mathsf F_R(y)=R^{-1}(y)\subseteq E$. A nonempty fiber inside $E^c$ settles the negative. If the fiber meets both sides, the record leaves the claim open. Equation (112) takes $E=\{z:\exists j\,P(z,j)\}$, and the witness $j$ may vary with $z$. Recovery on *every* attainable record has the stronger condition $q=g\circ R$, equivalent to $q$ being constant on *every* fiber. The equivalence classes of $R(h)=R(h')$ form the reader's deterministic partition.

**7. Comparing readers and bounding decisions.** For one translator available across all alternatives, (51) defines

$$
\varepsilon(A\to B)=\inf_T\sup_\theta d(T\sigma_\theta^A,\sigma_\theta^B).
$$

Equation (75) gives the triangle inequality under admissible contractive composition. Exact simulation at zero deficiency requires attainment. For two classical histories, finite records and unrestricted stochastic translators, (52) gives $\varepsilon(A\to B)=\max_p[P_B^*(p)-P_A^*(p)]_+$, where $P_i^*(p)$ is the optimal guessing score at prior $p$. Note H already transfers bounded losses through an approximate translator. In the finite deterministic case, (97) gives $\varepsilon(R\to C)=1-1/\max_y m_y$ for unrestricted randomized translation, where $m_y$ is the number of different target values in source fiber $y$. Chapter 34 already gives the empirical limitation for a rival that matches every trial.

### B. Simplifications

**1. One definition and three proposals.** The book defines its subject in these words. **Organization is the structure of physical relationships, including the constraints they exhibit.** Let $\mathcal O_U(s)$ denote the organization at extent $U$ in case $s$, $\mathcal C_U(s)$ its description, and $R_{r,e}$ the reading map for reader $r$ at event $e$. The definition fixes what the book means by organization. The following two conjectures and proposed principle make claims about the world and the evidence available to its readers.

| Proposal and statement | Compact formulation | Scope |
|---|---|---|
| **Physical exhaustiveness conjecture.** Wherever there is a physical difference, some physical relationship or constraint also differs. | $s\not\equiv_{\rm phys}s'\Rightarrow\exists U:\mathcal O_U(s)\not\cong\mathcal O_U(s')$ | Two physically different cases must differ somewhere in their organization. The criterion for physical difference, the extents and the allowed correspondences require independent grounds. If only a local cover is available, its matches must fit together. |
| **Identity conjecture.** Quality is physical relational organization. | $Q_U(s)=\mathcal O_U(s)$ | The quality at the specified scale is the physical organization constituting it. The equality expresses the thesis about its bearer. It is stronger than an invertible mapping between two descriptions. |
| **Proposed readership principle.** Establishing that a physical organization exists is itself a reading. Its warrant comes from a physical route by which the organization, or evidence bearing on its existence, becomes available to a reader. | $W(r,e,E\mid G)\Rightarrow\exists\Gamma\,\mathrm{Evidence}(\Gamma,E,r,e\mid G)$ | For an existence claim $E$, the implication gives a necessary condition for warrant. Applying it to every empirical claim is a further proposal. |

Exhaustiveness allows a critic to suppose that an intrinsic nature necessarily accompanies a complete relational form. On that supposition the nature could never vary while all the relationships and constraints stayed fixed. Identity makes a further claim about quality. The rival in Chapter 34 proposes $Q=f\circ B$ over physically possible cases under the relevant laws. Mutual determination makes $f$ bijective between the realized basis and quality values, after appropriate identifications. Identity says the organization at the relevant extent *is* the quality. Under identity, exact congruence of the *complete constitutive form* entails qualitative congruence at that extent. The claim that a particular $\mathcal C_U$ captures that form needs separate grounds. Truth in the actual history, $h_*\in E$, is also a separate statement from the existence of a route or the reliability of a test.

If the theory specifies only local extents, the safest statement of exhaustiveness uses congruence of the entire diagram of organizations and their restrictions. Exhaustiveness then says a coherent physical match of that diagram implies $s\equiv_{\rm phys}s'$. The individual-witness version in the table assumes the chosen extents can expose any failure of such a match. The distinction is between finding an isomorphism separately at every extent and finding one family of isomorphisms that commutes with all restrictions. A full extent carrying the cross-part constraints provides one way to meet this requirement.

**2. Connect the two descriptions at a declared interface.** In (58), $(\mathfrak A,\omega,\mathfrak D,\iota)$ specifies observables, state, dynamics and embedding. Choose an extent, preparation family and physically interpreted quantities or histories. Their candidate values give $\mathsf X_U$, the model's allowed values or laws give $\mathsf B_U$, and the realized value or law gives $\omega_U$. Different choices can induce different triples from the same dynamical model. Conversely, a static force–extension triple can omit the clock, internal dynamics and embedding needed to reconstruct (58).

**3. Unify the notation for records.** Use $Y=R_{r,e}(h)$ on fully resolved histories and $K_{r,e}^p(dy\mid\theta)$ for the law of $Y$ under protocol $p$ and preparation or model $\theta$. A deterministic record induces a point-mass law. A quantum apparatus first leaves a state $\sigma_\theta^R$. Measuring that state produces the outcome law. The glossary's holder of a result, measurement apparatus, responding organization and further witness can each enter this description. The coupling that furnished a record and the subsequent action that used it remain physical facts to specify.

### C. Amendments and qualifications

**1. Keep the scope of each establishment test.** Equation (110) says $|x_0|\,|k_1-k_2|>2\epsilon$ separates two springs' entire predicted force intervals in one trial with bounded error. It assigns no noise probabilities. Equation (111) asks what follows from *one attained reading*. For a deterministic counterexample, let $E=\{a,b\}$, $R(a)=1$, and $R(b)=R(c)=0$. Seeing 1 settles $E$, although the cross-boundary pair $b,c$ has distance zero. In a finite stochastic model a true alternative can give a distinctive mark with probability $1/2$ and otherwise the same blank as the false alternative. Seeing the mark settles the claim if the stated supports exhaust physical possibilities, even though the two laws have TV distance $1/2$. Conversely, zero false-affirmation probability in a continuous model need only mean an exception is null. Specify attainable histories or the physical resolution of the acceptance event before taking an exact limit.

**2. Index the fiber by its grounding and deadline.** Set

$$
\mathsf F_{r,e}(y\mid G)=\{h\in\mathsf H_G:R_{r,e}(h)=y\},
\qquad y=R_{r,e}(h_*).
$$

Use independently grounded alternatives. If a replay, a broken gauge, a different assembly or a shared upstream cause can produce the mark under $G$, that history belongs in the comparison. To establish a particular provenance $L$ as well as the target claim, require the nonempty fiber to lie in $E\cap L$. An actual path carrying the evidence can begin at a calibration or common cause. In a relativistic model its record must have reached the reader by $e$, so its acquisition event lies in the inclusive causal past $J^-(e)$. This places the acquisition event. The target may be remote, future, or never directly probed. Note M already makes these distinctions in prose.

**3. Specify the physical decoder.** Replace unrestricted factorization, when addressing a situated reader, with $\exists D\in\mathcal D_{r,e}(\mathbf b):q=D\circ R_{r,e}$. A claim about an answer actually produced also requires execution. Chapter 27 and Note L already give the separation. Supply all 100 signs on wires at once and ask for their parity on one output. After six ticks of two-input gates, at most 64 inputs can affect that output. Under independent fair signs the best success probability is $1/2$. A balanced tree finishes in seven ticks with success one. The complete raw record has singleton fibers at both deadlines.

**4. Give minimal readership a degree indexed by the experiment.** Fix the recipient state $\nu$, the source alternatives $\mathcal S_W$, the product-preparation protocol, the joint process $\mathcal E$, and the accessible measurements $\mathcal M_V$. Write

$$
\sigma_V(w)=\mathrm{Tr}_W\mathcal E(\nu\otimes w),\qquad
D_{V\leftarrow W}=\sup_{w,w'\in\mathcal S_W}\sup_{M\in\mathcal M_V}
\mathrm{TV}\bigl(M(\sigma_V(w)),M(\sigma_V(w'))\bigr).
$$

With all local measurements the inner supremum is trace distance. Positive $D$ exhibits a distinction the specified interface can carry. It quantifies capacity under these preparations. Some choices of readout also require a physical reference, such as the clock against which a phase is measured. Attributing a particular record to an encounter requires the actual route as well. Note J already uses a related probe supremum in (85). Note E distinguishes nonproduct processes from signaling. A random common flip of two bits has nonproduct noise even when interventions on either input leave the other output's law unchanged. A controlled endpoint effect can in turn be mediated. Calling a Hamiltonian term a *direct* coupling requires specifying the decomposition and removing local summands.

**5. Make descriptive adequacy an explicit premise.** Introduce $\operatorname{Adeq}_U(\mathcal C,\mathcal O)$. One candidate definition for organizational congruence uses the criterion $\mathcal O\cong\mathcal O'\iff\exists\mathcal C,\mathcal C'\,[\operatorname{Adeq}_U(\mathcal C,\mathcal O)\land\operatorname{Adeq}_U(\mathcal C',\mathcal O')\land\mathcal C\cong\mathcal C']$. Within the chosen description language, this yields a well-defined equivalence relation if every organization in the domain has an adequate representative, descriptive congruence is an equivalence relation, and all adequate representatives of any one organization are congruent. Alternative languages may require a common physical translation. These conditions identify what an adequacy account owes. A definition of $\equiv_{\rm phys}$ in terms of this same congruence would make exhaustiveness true by construction.

### D. Additions and results ready to use

**1. Exact composition and perspective.** On the same grounded history space, a deterministic relay $Z=f(Y)$ gives $\mathsf F_Y(y)\subseteq\mathsf F_Z(f(y))$. Joint records give $\mathsf F_{(Y,Z)}(y,z)=\mathsf F_Y(y)\cap\mathsf F_Z(z)$, with no independence premise. For deterministic readers, $\Pi_V$ refines $\Pi_W$ exactly when $R_W=T\circ R_V$ on attained records. Directional readers of opposite systems originally induce partitions on different domains. Pull back both to the same admissible histories before asking about refinement. With noisy readers, equal-law partitions discard magnitudes and joint correlations. Specify the joint experiment before asking what the readers can recover together.

**2. Reciprocal unitary capacity and asymmetric reading.** For local $A,B$ with $[A,B]=0$, Jacobi gives $[[H,A],B]=[[H,B],A]$. The stronger finite-time result holds for *unitary evolution of a finite-dimensional bipartite quantum system with full local observable algebras and unrestricted inputs*. For $\mathcal A_V=\mathcal B(\mathcal H_V)$,

$$
U^\dagger(\mathcal A_V\otimes I)U\subseteq\mathcal A_V\otimes I
\quad\Longleftrightarrow\quad U=U_V\otimes U_W .
$$

The inclusion says the $V$ output observables depend only on the $V$ input for all preparations. In finite dimension the included algebra has the same dimension as the local algebra. Its automorphism is implemented by a local unitary. Removing that unitary leaves an operator in the commutant $I\otimes\mathcal A_W$. Thus a nonproduct bipartite unitary permits some signaling experiment in each direction. Realizing both directions can require different preparations. This is an established theorem. [Beckman, Gottesman, Nielsen and Preskill, Theorem 7](https://doi.org/10.1103/PhysRevA.64.052309)

For $H=gZ_V\otimes Z_W$, let $V$ start in $|+\rangle$ and vary $W$ between $|0\rangle$ and $|1\rangle$. At $gt/\hbar=\pi/4$, the $V$ outputs are respectively $|+i\rangle$ and $|-i\rangle$, up to phase, using $U=e^{-iHt/\hbar}$ and $Z|0\rangle=|0\rangle$. Holding $W$ in either eigenstate while varying $V$ leaves $W$ unchanged. The forward and reverse degrees for those preparations are 1 and 0. More generally, with all sender states and local readouts allowed and the recipient's input Bloch vector fixed,

$$
D_{V\leftarrow W}=\bigl|\sin(2gt/\hbar)\bigr|\sqrt{r_{V,x}^2+r_{V,y}^2}.
$$

The two extreme $Z_W$ inputs rotate the transverse part of $V$'s Bloch vector in opposite directions. Every other $W$ input gives a mixture of those outputs. Interchanging $V,W$ gives the reverse degree and solves the preparation-asymmetry question for this interaction.

For a balanced coherent source with *two identified branches* leaving pure marker states $v_0,v_1$, $D_{01}=\sqrt{1-|\langle v_0|v_1\rangle|^2}$ and normalized fringe visibility is $\mathcal V_{01}=|\langle v_0|v_1\rangle|$. Here $D_{01}^2+\mathcal V_{01}^2=1$. With three branches a marker can perfectly distinguish 0 from 1 while treating 0 and 2 identically, preserving their full relative coherence. Thus an unrestricted supremum for $D$ cannot be paired with an arbitrary remaining coherence. [Englert, *Fringe Visibility and Which-Way Information*](https://doi.org/10.1103/PhysRevLett.77.2154)

**3. Reversible acquisition and retention.** With a binary source $a$, the same reversible operation $U(a,b)=(a,a\oplus b)$ writes a perfect local record from $(a,0)$ and clears it from $(a,a)$. The first output is always $a$ for these classical inputs, whatever bit arrives at the other port. A reversible swap $(a,b)\mapsto(b,a)$ also gives the recipient a perfect record of $a$, even when its old bit $b$ was an independent fair bit. The source receives $b$ in the exchange. Copying with the controlled gate and transferring by a swap make different demands on the initial state. If the recorded bit then evolves by the identity, it can retain the distinction indefinitely in the ideal model. Acquisition and retention alone therefore supply no strictly positive universal lower bound on entropy production. Preparation, exposure to noise, maintenance and cyclic reuse are additional physical questions. [Bennett, *The thermodynamics of computation*, §5](https://doi.org/10.1007/BF02084158)

**4. Operational separation of theories.** Define $\Delta_{\mathcal P}(T_1,T_2)=\sup_{p\in\mathcal P}d(P_{T_1}^p,P_{T_2}^p)$. If it is zero, the two theories give identical laws on this protocol family. For common data of positive likelihood under both, the Bayes factor is one. Chapter 34 gives the example of a bridge law that matches identity on every available protocol. Common evidence then leaves their prior odds unchanged. To design a test with positive separation, state the rival predictions and establish how the readout bears on each.

#### 5. What follows for graded evidence

Fix grounding premises $G$, a protocol, and a set of admissible preparations or hypotheses $\Theta_G$. Write $K_\theta$ for the resulting record law on $\mathsf Y$. Assume the affirmative claim $E$ and its complement are both nonempty in $\Theta_G$. A randomized decision rule $\delta(y)\in[0,1]$ gives the probability of affirming upon observing $y$. Its worst-case false affirmation and missed truth are

$$
\alpha_E(\delta)=\sup_{\theta\notin E}\mathbb E_{K_\theta}[\delta(Y)],
\qquad
\beta_E(\delta)=\sup_{\theta\in E}\mathbb E_{K_\theta}[1-\delta(Y)].
$$

These numbers evaluate the whole procedure, including any selection of which result to report. The evidential force of a particular observed record remains a separate question. An unobtainable affirmative outcome can have zero false-affirmation rate. Even for an obtainable outcome, a null event can contain possible histories in a continuous model. To recover exact establishment from zero error in a finite discrete model, specify that every admissible record under each hypothesis has positive probability, and require an affirmative record that actually occurred.

**The composite testing problem has a finite solution.**

Take finite hypothesis and record spaces and allow every randomized rule. Let $\mathcal K_0$ be the convex hull of the record laws for $\theta\notin E$, and $\mathcal K_1$ the corresponding hull for $\theta\in E$. Then

$$
\min_\delta[\alpha_E(\delta)+\beta_E(\delta)]
=1-\min_{P\in\mathcal K_0,\ Q\in\mathcal K_1}d_{\rm TV}(P,Q).
$$

Indeed, the sum of worst-case errors is the maximum of $P\delta+Q(1-\delta)$ over the two hulls, where $P\delta$ denotes expectation. Finite minimax interchanges this maximum with the minimum over randomized rules. For fixed $P,Q$, affirm on the outcomes where $Q(y)>P(y)$. This attains $1-d_{\rm TV}(P,Q)$. For two simple hypotheses the hulls are singletons, giving the proposed two-alternative floor with equality. For composite hypotheses, comparing individual pairs may understate the difficulty. Consider the claim that a coin is fair against two alternatives, a coin that always gives heads and one that always gives tails. Each alternative lies at distance $1/2$ from the fair coin for one toss. Their equal mixture reproduces the fair coin exactly, so the minimum sum of worst-case errors is one. Suppose instead that we toss the same coin twice and affirm fairness when both faces appear. Within the three stated alternatives, $(\alpha,\beta)=(0,1/2)$. If a fresh always-heads or always-tails coin is chosen independently with equal odds for each toss, its entire sequence has the fair law. Apply the testing formula to the joint record laws of the protocol actually used.

**Relays, copies, and parallel tests.**

If $A$ simulates $B$ with directed deficiency $\varepsilon(A\to B)$, a test on $B$ can be run on $A$ with each error at most the original error plus $\varepsilon(A\to B)+\eta$, for any $\eta>0$. The tolerance vanishes when an optimum translator exists. This follows because an acceptance probability changes by at most the total variation distance between translated and target laws.

For a pure relay $Y\to Z$, every rule on $Z$ pulls back to a randomized rule on $Y$. If $Y'$ is a copy generated by a hypothesis-independent kernel given $Y$, the experiments $Y$ and $(Y,Y')$ have the same achievable error pairs under unrestricted randomized decoding. One direction discards the copy. The other simulates it. For any prior on $\Theta$, the same Markov condition gives $I(\Theta;Y'\mid Y)=0$. For general parallel observations, the joint reader can reproduce either marginal decision rule whenever it can discard the other observation. If two test decisions are independent conditional on every hypothesis and the joint rule requires both to affirm, then

$$
\alpha_{12}\leq\alpha_1\alpha_2,
\qquad
\beta_{12}\leq\beta_1+\beta_2-\beta_1\beta_2 .
$$

A shared calibration error can invalidate the independence assumption.

**What the reader can achieve by the deadline.**

The physically attainable region $\mathcal W_{r,e}(E\mid G,\mathbf b)=\{(\alpha_E(\delta),\beta_E(\delta)):\delta\in\mathcal D_{r,e}(\mathbf b)\}$ consists of the error pairs available to reader $r$ by event $e$ within budget $\mathbf b$. Enlarging the procedure class preserves every previously achievable pair. With compatible unrestricted randomized rules, pure relays satisfy $\mathcal W_Z\subseteq\mathcal W_Y$, and parallel records satisfy $\mathcal W_Y\cup\mathcal W_Z\subseteq\mathcal W_{(Y,Z)}$. To transfer a bound between physical readers, translation and decoding must fit the receiving reader's joint budget. If $\varepsilon_{\mathbf b}$ denotes deficiency with translators restricted to budget $\mathbf b$, then

$$
\varepsilon_{\mathbf b\oplus\mathbf c}(A\to C)\leq
\varepsilon_{\mathbf b}(A\to B)+\varepsilon_{\mathbf c}(B\to C)
$$

whenever the cost rule $\mathbf b\oplus\mathbf c$ admits the composition of translators from the two component budgets.

For an unrestricted finite reader, the smallest missed-truth rate at false-affirmation tolerance $\alpha_0$ is the value of the linear program

$$
\begin{aligned}
\min_{\delta,\beta}\quad &\beta\\
\text{subject to}\quad
&\sum_y K_\theta(y)\delta_y\leq\alpha_0 &&(\theta\notin E),\\
&\sum_y K_\theta(y)(1-\delta_y)\leq\beta &&(\theta\in E),\\
&0\leq\delta_y\leq1,\quad 0\leq\beta\leq1 .
\end{aligned}
$$

This provides a baseline against which to measure costs of access, preservation, or decoding. A physical procedure class can have a different feasible set.

Cai and Wu give the composite testing identity in equation (28) of [*Statistical and Computational Limits for Sparse Matrix Detection*](https://doi.org/10.1214/19-AOS1860).

## II. Research problems that remain

**1. What does a particular record warrant?** The workshop door gives a finite answer about the change in odds supplied by one mark. With positive likelihoods and freely chosen weights within each side of the claim, every prior assigning positive mass to both sides raises its odds exactly when the least likelihood inside exceeds the greatest outside. Weaker claims inherit exact establishment, while a newly included alternative can reverse graded support. The spring selector shows how the bound changes under a physical restriction on the weights. [One mark and the odds](../chapters/_52-note-h-comparing-and-composing-organizations.qmd#prior-free-reading)

The two benches give the same green mark a different consequence. Each technician may sign to release the housing or spend a minute inspecting it. The probability of connection is the same at both benches. The expected rework decides which use of the mark meets the workshop’s rule. [When is it worth opening the housing?](../chapters/_52-note-h-comparing-and-composing-organizations.qmd#inspection-threshold)

In a grounded experiment $(\Theta_G,\mathcal P,\{P^p_\theta\})$, seek an assessment $w(E;y,p,G)$, possibly a partial order. It should recover deterministic entailment on an attainable fiber, account for noisy or conflicting records, and distinguish a procedure’s false-affirmation rate from the evidential force of its observed outcome. The finite case below gives both kinds of calculation for a spring when the second lamp can show a copy, a fresh reading or a replay. A general account must also handle trials in which the record leaves the wiring uncertain and the available grounds give only bounds on its error.

**2. Which unresolved histories could defeat this claim?** Let $G$ specify the grounds for including particular source states, calibrations, faults and routes in a joint history space $\mathsf H_G$. For an attainable mark $y$ and a claim $E\subseteq\mathsf H_G$, the histories that could defeat an affirmative answer are

$$
\mathsf D_E(y\mid G)=\mathsf F_{r,e}(y\mid G)\cap(\mathsf H_G\setminus E).
$$

The mark settles the claim under $G$ exactly when this set is empty. Consider a lamp that can fail to light over a connection and can never light over a gap. A lit lamp settles the spring question however often the battery fails on other trials. An unchecked wire that could light the lamp over a gap would change that answer. An earlier shift can supply evidence about the wiring. If today’s reader also claims that the lamp is reliable, that further claim needs evidence of its own. The readership principle leaves the reader free to use grounds that others have established. [Note M, *Which uncertainty could change the answer?*](../chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#claim-defeating-histories)

When several models remain credible, let $\mathfrak G_y$ contain those that permit the observed mark. Exact robustness requires $\mathfrak G_y\ne\varnothing$ and an empty defeating set for $E_G$ in each of those models. For a graded test, the worst-case false-affirmation rate across the declared family is $\sup_G\sup_{\theta\notin E_G}P_{\theta,G}(\delta=1)$. What grounds have we for leaving a suspected fault outside that family? A test on a known gap could expose a wire that lights the lamp. An inspection record from the evening shift could tell us whether that wire was in place when today’s trial began. Which of the histories still compatible with the mark could the reader distinguish by those means? The reader must deliver an answer by its deadline. Someone can reopen the housing tomorrow and discover an alternative that matters to today’s entry.

**3. Which route actually supplied the evidence?** Specify physical variables, local couplings and the reader’s accessible endpoint. Under a serial Markov model their kernels compose to give $K_\Gamma$. A common cause supplies another case, where the evidentiary route begins at a source shared with the target. If $L$ asserts a particular route, the exact test for jointly establishing the claim and that route is $\varnothing\ne\mathsf F_{r,e}(y\mid G)\subseteq E\cap L$. Provenance can be a latent feature of a history. Including it among the possibilities never makes it automatically readable.

**4. Which conclusions fit the reader’s resources?** Specify admissible decoders, translators and costs for $\mathbf b=(\text{time, energy, memory, communication},\ldots)$. Seek $\beta^*(\alpha_0;\mathbf b)=\inf_{\delta\in\mathcal D(\mathbf b),\,\alpha_E(\delta)\le\alpha_0}\beta_E(\delta)$. A budgeted deficiency triangle follows if admissible translators compose within $\mathbf b\oplus\mathbf c$. The physical work is to justify that accounting. For example, serial runtime can add even when a stage reuses its predecessor's memory. Note L's six-tick and seven-tick parity readers already exhibit the recovery gap.

**5. How should an open encounter and its asymmetry be identified?** At a declared decomposition, a Hamiltonian has a genuine coupling if it lies outside the local sums. For an open process, compare output laws under controlled changes to one input, and specify which intermediate carriers are included. A shared random drive can correlate outputs without signaling. Endpoint signaling can also travel through a mediator. Characterize the preparations giving $D_{V\leftarrow W}>D_{W\leftarrow V}$ for product interactions with local dynamics. A visibility bound needs a specified pair of source branches, interference measurement and normalization. Its two-branch result does not settle that broader question.

**6. What orients an acquired and retained record?** Seek $\mathrm{Read}_{\mathcal M}(V,W;\lambda)\iff\mathrm{Read}_{\mathsf T\mathcal M}(\mathsf T V,\mathsf T W;\mathsf T\lambda)$, where physical reversal includes the preparations, record interfaces and boundary conditions. For a common source label and specified prior, $\Delta_R=I(H;Y_{\rm out})-I(H;Y_{\rm in})$ diagnoses net information gain or loss. Its vanishing can conceal a change in which distinctions survive. For a *fixed* distinction and readout, define retention by $d_R(t)\ge d_0$ throughout an interval of length $\tau_{\rm ret}\gg\tau_{\rm int}$. The identity of the part that registers a source difference leaves a question about time. Under which boundary conditions do useful records of this kind accumulate and survive in one temporal direction? Quantitative thermodynamic questions require a noise model, lifetime, permitted error, and a specification of how records are prepared, refreshed or reset.

**7. Which descriptions capture the whole form at an extent?** Define physical equivalence and descriptive adequacy independently of exhaustiveness. Protocol discrepancy $\sup_p d(P_{\mathcal C}^p,P_{\mathcal O}^p)$ measures agreement over the chosen interventions. Dynamical closure $qF_p=\overline F_pq$ covers predictions at a reduced interface. Constitutive adequacy must preserve the actual relationships that constitute the proposed form. Across a covering family, ask whether restrictions jointly separate realizations up to physical congruence and when local maps satisfying $f_Vr_{UV}=r'_{UV}f_U$ extend globally. Uniform laws on all eight bit triples and on the four even-parity triples agree on every proper marginal. Their supports have different sizes. By comparison, even and odd parity are exchanged by a one-bit flip if that relabeling is allowed.

Chapter 30 gives a finite answer for the geometry of four marked tips. The independent criterion is whether one rigid jig can be moved into coincidence with the other, label for label, by translation and rotation. The six pairwise distances and the sign of the oriented volume settle coincidence for all noncoplanar configurations. This result concerns the marked geometry. The jigs may still differ in their material or in the load they can bear. [The workshop comparison](../chapters/_38-30-quality-is-organization.qmd#four-tip-jig) and [the completeness proof](../chapters/_55-note-k-physical-forms-predictive-states-and-accessible-obs.qmd#jig-fit-proof)

**8. When do readings belong to one continuing history?** Name the partition order. On grounded histories, full joint recovery requires a reader from whose physical record both $R_V$ and $R_W$ can be decoded by $e$. Its partition refines the nonempty intersections of the two readers' cells. A joint reader whose partition equals that common refinement carries exactly their pooled distinctions. Chapter 32 and Note J also ask about *joint use*. A next probe controlled by $LD$ uses both input signs while retaining only their product. Conversely a disconnected archive can retain every pair. Define maximality relative to a continuing process, interval and resolution. Keep maintained capacities and routes exercised on this occasion distinct. Several overlapping horizons may qualify.

**9. Which rivals can an experiment distinguish?** Specify competing theories and search for a protocol with $\Delta_{\mathcal P}=\sup_p d(P_1^p,P_2^p)>0$. Independently ground the candidate organizational basis and the qualitative distinctions. Note J already tests a proposed swap $g$ by $d_T(g)=\max_{t\in T}\mathrm{TV}(P_t,P_{gt})$. Quantify uncertainty, anchor the stimulus coordinates and test new trials. If $\mathrm{Aut}(\mathcal Q,d)=\{\mathrm{id}\}$, an onto isometry from a *specified* basis geometry, if one exists, is unique. Claiming $f$ has no adjustable part additionally requires fixing the basis, allowed map class, metrics, parameters and anchors independently. Even a unique map permits a rival bridge law with all the same predictions. For exhaustiveness, a meaningful rival needs independent criteria for physical difference and for which relationships count.

### The finite case and the next experiment

Chapter 29 works through the spring housing and a binary gauge calibrated to say “connected” with probability $0.9$ for a connection and $0.1$ for a gap. The rule requires two affirmative displays. With a literal copy of the first reading, the error pair $(\alpha,\beta)$ is $(0.1,0.1)$. With two conditionally independent readings of the same assembly, it is $(0.01,0.19)$. If the second display instead replays an independent earlier trial whose reading was affirmative with probability $1/2$, the pair is $(0.05,0.55)$. These numbers give the expected performance of the rule under each wiring.

What do two green lamps tell us on this trial? Give the connection and the gap equal prior odds, and suppose the three wirings were equally likely under either housing. The pair gives odds of 13.5 to 1 for a connection. Reading a faithful selector latch that shows “fresh” raises them to 81 to 1. With a green first lamp and a dark second one, assuming freshness in error can cost evidence. The odds stay even for two fresh readings and rise to 9 to 1 for the replay. Two wirings that give the same display law on each housing will supply the same likelihoods for the spring. To establish a claim about which wire carried the mark, the reader needs evidence that distinguishes those wirings. Compare the latch with an independent coin used to decide whether to release a single green mark. Requiring $n$ heads multiplies both the true-affirmation and false-affirmation probabilities by $2^{-n}$. Their ratio stays at 9. [Chapter 29, *Before we look behind the display*](../chapters/_36-29-before-we-stretch-the-spring.qmd#spring-latch-odds)

The answer can arrive earlier on some histories than on others. In Note H a faithful two-contact latch tells the reader whether the second lamp is fresh. Its first contact settles that question on a copy trial at tick three. A fresh or replay trial requires the second contact at tick four. The earliest tick at which the accumulating records settle the question is a stopping time. A noisy challenge gives a different decision. On ten independent challenges the fresh sensor matches with probability $0.9$ per trial. A copy or replay with no access to the fresh, fair challenges matches with probability $0.5$ per trial. Accepting at least eight matches gives a false-affirmation rate of about 5.5 percent and a missed-truth rate of about 7.0 percent. In a follow-up that can stop or change the test after seeing an early run of matches, which rule would meet those error bounds by a given deadline? The calculation must include the choice to stop. [Note H, *Can the second lamp follow a fresh challenge?*](../chapters/_52-note-h-comparing-and-composing-organizations.qmd#challenging-the-wiring)

Another experiment covers the housing labels and gives the technician several gauges. With symmetric errors that are independent conditional on the housing, the raw product moments satisfy $m_{ij}=\mathbb E[Y_iY_j]=c_i c_j$, where $c_i=2p_i-1$ and $p_i$ is gauge $i$’s accuracy. Three nonzero pair moments identify the three accuracies once the orientation of one gauge is known. Four gauges give testable equalities among the products of disjoint pairs. A copied display in the book’s example violates those equalities. Finite samples give estimates of the moments, so an observed departure also needs a sampling-error assessment. [Note H, *What can the gauges learn from one another?*](../chapters/_52-note-h-comparing-and-composing-organizations.qmd#gauge-agreement-network)

The cabinet’s shared polarity switch presents a harder question. It can reverse every indication together, giving $Y_i=S B N_i$ for housing sign $S$, common sign $B$ and independent local error signs $N_i$. On each trial choose a fair housing sign, a switch position and the local errors independently, with fresh draws across trials. Then $S B$ is fair however often the switch reverses the lamps. The whole display law fits gauges reading a fair hidden sign. If the switch itself is fair, even the complete set of displays carries no information about which housing was present. More gauges behind the same switch preserve that ambiguity. Suppose each local sensor is 90 percent accurate. Two lamps agree on 82 percent of trials, while a perfect instrument that bypasses the fair switch agrees with each lamp only half the time. Scoring the instruments by mutual agreement would give the perfect one the lowest score. Which check that bypasses the switch would give the technician useful bounds on accuracy about the spring, at a cost the morning shift can afford? The answer depends on what housing she can prepare, which wires she can reach, and how much time she has to compare the readings. [Note H, *When all the gauges share a setting*](../chapters/_52-note-h-comparing-and-composing-organizations.qmd#when-all-the-gauges-share-a-setting)

## III. Readers and their histories — current revision

See [the revision map](Readers_and_Their_Histories.md), Chapter 28 and Note H (shared-context chains and induced transforms), and Chapters 32–33 and Note J (nested restrictions and temporal readers). The new exact results and their assumptions are recorded there. In particular, marginal channel laws do not specify composition under shared errors; the deterministic transform criterion is stability of record fibers; nested restrictions agree exactly on shared observables of the same physical realization; the noisy-mask example gives a conditional-information increment of one minus binary entropy. The general physical calculus and its application to human phenomenal organization remain a research program.
