# Answering a thought experiment

Before giving a verdict, answer these three questions. A short example may need only a sentence for each. If the setup leaves something decisive unspecified, show how two ways of filling it in change the answer.

## 1. Who asks, over what interval, and what can they warrant?

Name the reader asking the question and the organization whose response is in question. They may coincide. Say what claim the first can assess, from what grounds and records, with what operations, and by when. Keep the time of the alleged reading separate from the time of the answer.

Write $r$ for the asking reader, $I_r$ for the interval over which we follow it, $e\in I_r$ for the answer event and $G$ for its grounds. Say how earlier checks became available to it. Give the procedures $\mathcal D_{r,e}(\mathbf b)$ it can run by $e$ with resources $\mathbf b$. State the standard of warrant, such as exact establishment or support at a stated error rate.

For a source $A$ and a possible reader $B$, specify

$$
q(h)=X_{A,J_A}(h),\qquad s(h)=S_{B,J_B}(h).
$$

Here $h$ is a history, $q$ the source quantity over $J_A$ and $s$ the response examined over $J_B$. Specify the window of the claimed reading, including any intervening steps. Name the claim $E$ by the histories in which it is true. “The pin projected at noon,” “the catch registered the projection” and “this mark came through the catch” can have different answers.

## 2. Who met whom, where and in what order?

Give each participating organization $O_i$ its extent and interval $I_i$. Include the preparer, controls, shared supports, carriers, stores and the asking reader wherever they can affect the answer. List each interaction with its participants, location or interface, time and physical action. For a local encounter write

$$
k=(P_k,\ell_k,J_k,\Phi_k),\qquad
J_k\subseteq\bigcap_{i\in P_k} I_i.
$$

$P_k$ indexes the participants at $\ell_k$ during $J_k$. Give their response rule $\Phi_k$ to the resolution needed. Specify the order $k\preceq l$ where the setup supplies one. Separate emission, travel and arrival. Allow overlaps and leave unordered events unordered. If the direction of acquisition is in question, say what fixes the order used.

For a comparison, identify the source change, its site and time, the controls held fixed and what can respond. Explain how each condition stays fixed. Holding a later value fixed can require a second intervention. Fixing the drive command can leave completion of the stroke free to vary.

Specify the allowed pairs of histories $\mathcal C$ and which pairs an experimenter can actually prepare. For $(h,h')\in\mathcal C$ with $q(h)\ne q(h')$, check whether $s(h)\ne s(h')$ in a deterministic model. Say whether this holds for one pair, every pair or the pair relevant to this trial. Trace the route.

## 3. What wrote each memory and what survived?

Trace each relevant memory, including the asker’s. Give its starting state, what wrote it and when, what survived each delay, and what was copied, overwritten, erased or read out. Identify the trial to which each record belongs. Include rival histories that end in the same state. If no memory enters, say which response is examined during the encounter.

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

With noise, give the record laws under the alternatives. For a binary decision with laws $P_0$ and $P_1$, report the error probabilities $P_0(\delta=1)$ and $P_1(\delta=0)$ and any chance of withholding. For support from a particular mark, compare how likely that mark is under the alternatives.

For quantum experiments specify the instruments and the records of the chosen protocol. A joint history assigning outcomes to incompatible unperformed measurements would require an additional premise.

See [the reader with a deadline][deadline], [responses in the pin press][press] and [a worked example with two pins][example].

[histories]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#grounded-reading-histories
[deadline]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_34-27-when-do-two-readers-know-the-same-thing.qmd#reading-deadline
[press]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd#pin-perspectives
[example]: ../notes/2026-12-14-did-the-first-pin-read-the-second.md
