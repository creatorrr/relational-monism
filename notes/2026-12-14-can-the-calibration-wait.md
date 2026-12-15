---
title: "Can the calibration wait?"
date: "2026-12-14"
status: resolved
tags: [reading, memory, quantum]
---

# Can the calibration wait?

**An inspector who knows whether a delivery is early or late can read the lever perfectly every time. If she must reduce the signal to a classical record before she learns which delivery it was, she can give an error-free answer on at most half the trials.** She can keep as many written results as she likes. Keeping one qubit lets her answer every time.

The question for [the reader with a deadline][deadline] is when she needs each piece of the calibration. All three inspectors below have the same calibration by the time they must answer.

There is a second question. Suppose the inspector sometimes has to guess. Can she keep one record that gives her both the most correct guesses and the most opportunities for certainty? For the inspector who must measure before the labels arrive, [the two best scores cannot go together](#two-questions-for-one-record).

## The reversible indicator

A lever points left or right. Call the position $x=0$ or $1$. A switch held straight or crossed, $k=0$ or $1$, sends a lamp the bit $s=x\oplus k$, where $\oplus$ means addition modulo two. The lamp shows red for zero and blue for one. Both colours are actively written.

A technician draws $k$ fairly and independently before each stroke, locks the switch and seals a record of its setting. An inspector who knows the code sees only the lamp at first. She copies the colour into a blank register, then opens the record for that stroke. Either lever position gives red half the time. Red alone leaves two possibilities, left with straight wiring and right with crossed wiring. Once the inspector has both records, she recovers $x=s\oplus k$. The wiring label can wait because she already knows what to copy.

Replace the lamp with a device that sends one qubit. Now there are two ways to write the bit.

## The inspector and the delivery

Follow the inspector from preparation to a deadline after both possible delivery times. She must report left, right or “withhold.” A wrong answer is forbidden on every allowed preparation. We count the fraction of trials on which she can answer.

The argument assumes an ideal encoder, faithful labels and an intact route from this lever. The inspector keeps a calibration table from earlier trials with known settings. She has grounds to rely on this arrangement. If a replay could replace today's signal, the table alone would leave that possibility open. Establishing the route would need [evidence about this trial][grounds].

1. A scheduler chooses early or late with equal probabilities. The technician sets the reversing switch as before. The scheduler and the switch each write a label for this trial. The lever is set independently. All three choices are fair.
2. With the lever and switch held in place, the encoder writes $s$ in the $Z$ basis for an early delivery or the $X$ basis for a late one. Call the basis $b$. One qubit travels to the inspector. Her only contact with the encoder is through this qubit.
3. The same pulse opens the receiving gate on arrival. The inspector has no clock, prior view of the gate or other physical indication of elapsed time. The receiving apparatus has no timed change of its own that could select a different measurement at the two arrivals.
4. After the late window closes, the two labels $(b,k)$ reach the inspector. She has time to use them with whatever she kept. She gets no second specimen or record of the lever.

| Delivery | Wiring | Left | Right |
| --- | --- | --- | --- |
| Early | Straight | $\lvert 0\rangle$ | $\lvert 1\rangle$ |
| Early | Crossed | $\lvert 1\rangle$ | $\lvert 0\rangle$ |
| Late | Straight | $\lvert +\rangle$ | $\lvert -\rangle$ |
| Late | Crossed | $\lvert -\rangle$ | $\lvert +\rangle$ |

Here $\lvert\pm\rangle=(\lvert 0\rangle\pm\lvert 1\rangle)/\sqrt{2}$. With the two controls locked, reversing the lever exchanges two orthogonal states in every row. With the wiring label withheld, even for a known basis, the two lever positions give the same state,

$$
\rho_{0\mid b}=\rho_{1\mid b}=I/2.
$$

The qubit alone has zero discrimination for the lever. The two labels alone also tell the inspector nothing about it.

## What survives until the labels arrive?

Each inspector starts with blank storage independent of the trial. The inspectors are alternatives on separate runs.

| What the inspector can do | What she keeps | Largest fraction answered without error |
| --- | --- | --- |
| Receive a copy of $b$ just before measuring | The outcome in basis $b$ | $1$ |
| Measure on arrival before either label | Any classical record of the measurement | $1/2$ |
| Wait to measure until both labels arrive | The intact qubit | $1$ |

The first and third inspectors measure in the indicated basis and use $k$ to undo the reversal. For the middle inspector, every system that could retain quantum information about the signal goes out of reach before the labels arrive.

She can measure in $Z$ and write down the result. On an early delivery she can answer. On a late delivery with straight wiring, for example, the mark zero could have come from either $\lvert+\rangle$ or $\lvert-\rangle$. The later labels settle which measurement would have worked. Both lever positions still fit her mark. She withholds.

## Why half is the limit for a classical record made on arrival

Allow any measurement. Group its classical outcomes by the answers the inspector will give for each possible pair of labels. There are only finitely many such answer tables, even with unlimited space for notes. Write $E_y$ for the positive measurement effect of one group $y$, so $\Pr(y\mid\rho)=\operatorname{Tr}(E_y\rho)$ and $\sum_y E_y=I$.

For an answer to be certain at given labels, the opposite lever position must give $y$ with probability zero. Its state must therefore lie in the kernel of $E_y$. If the same group allowed an answer for even one wiring in each basis, its kernel would contain a $Z$ basis vector and an $X$ basis vector. Those two vectors span the qubit space. The effect would be zero.

So each possible group can support an answer in at most one basis. For either basis the chance of the group is $\operatorname{Tr}(E_y)/2$. Seeing $y$ leaves early and late equally likely. The inspector can therefore answer on at most half the trials in each group. Measuring in $Z$ attains the bound.

This proof compares the probabilities of the record the inspector actually makes. It assigns no outcome to a measurement she leaves undone.

## One procedure through the whole encounter

For a measurement $M$ made before the labels, let $C_b(M)$ be the greatest fraction answerable without error conditional on basis $b$, using the retained result and both later labels. The difference is

$$
\frac{\max_M C_Z(M)+\max_M C_X(M)}{2}=1,
\qquad
\max_M\frac{C_Z(M)+C_X(M)}{2}=\frac12.
$$

The first calculation lets the delivery time select the measurement. The second asks what the inspector can do when that time is unavailable at the receiving gate. Exchanging the names of the two deliveries leaves both results unchanged. Bringing a clock bit to the gate changes what the inspector can do.

**A consequence for the [three questions][guide].** Exhibit one procedure the reader can carry out from the first encounter to the answer. At each choice, identify the records and physical controls available at that point. If two stages leave the reader in the same accessible condition, the procedure must work under both. A later record can guide a later operation. It cannot select an earlier one.

## Two questions for one record

Keep the inspector who must measure on arrival, the three fair choices and the same deadline. After she has saved her result, the examiner sends both labels and asks for one of two reports. The choice of report is independent of the trial. Score the **same procedure for making the record** under both requests.

- **Accuracy $A$.** If she must say left or right every time, how often can she be right?
- **Certainty $C$.** If she must never be wrong, how often can she answer?

Both scores average over all trials. The inspector may use the labels to interpret her mark. She cannot retrieve the qubit or choose her measurement again.

| Measurement on arrival | Best accuracy $A$ | Fraction settled $C$ |
| --- | ---: | ---: |
| Measure in $Z$ or in $X$ | 75% | 50% |
| Measure halfway between them | 85.36% | 0% |

Measuring in $Z$ settles the early deliveries. On the late ones a guess is right half the time. The halfway measurement does equally well on both deliveries. In a linear polarization experiment the two encoding bases are $45^\circ$ apart. Set the analyzer at $22.5^\circ$. After the labels arrive, the more likely answer is right with probability $\cos^2(22.5^\circ)$. Either lever position could have produced each mark. **She gets more answers right and cannot certify a single one.**

### Why a more elaborate measurement cannot get both scores

Group outcomes only if the inspector would give the same answers for both requests at every pair of labels. For a possible group $y$, normalize its effect $E_y$ by its trace. Let $r_Z,r_X$ be the $Z$ and $X$ components of the resulting Bloch vector, so $r_Z^2+r_X^2\leq 1$. For example, $r_Z=\operatorname{Tr}(ZE_y)/\operatorname{Tr}(E_y)$.

For a given basis $b$, the two possible written bits have equal prior probabilities. After seeing $y$, their probabilities are $(1+r_b)/2$ and $(1-r_b)/2$. The wiring label tells the inspector which bit means left. Since $y$ leaves the two bases equally likely, her best accuracy on this group of trials satisfies

$$
A_y=\frac12+\frac{\lvert r_Z\rvert+\lvert r_X\rvert}{4}
\leq A_*=\frac{2+\sqrt{2}}4.
$$

Equality requires $\lvert r_Z\rvert=\lvert r_X\rvert=1/\sqrt{2}$. Certainty requires one magnitude to be one, forcing the other to be zero. Such a mark gives accuracy $3/4$ and settles half its trials. All other marks settle none.

The marks permitting certainty must therefore account for a fraction $2C$ of all trials. Averaging gives the sharp bound

$$
A\leq 2C\cdot\frac34+(1-2C)A_*
=\frac{2+\sqrt2}{4}-\frac{\sqrt2-1}{2}C,
\qquad 0\leq C\leq\frac12.
$$

To attain any point on the line, choose $Z$ with probability $2C$ before the delivery and the halfway measurement otherwise. Keep the choice beside the mark until both labels arrive.

### A third delivery changes the result

Try three equally likely deliveries with polarization bases at $0^\circ,30^\circ,60^\circ$. The inspector still learns the basis and the wiring after measuring. Measuring in the first basis now attains **both** maxima. It settles one third of the trials and gets $(1+3/4+3/4)/3=5/6$ right. On the third delivery she uses the opposite assignment of the two marks.

One mark can settle at most one basis. To see the accuracy bound, double the polarization angles to get the three Bloch axes. For any normalized effect, choose the signs of the three unit axes so their projections on its Bloch vector are nonnegative. The signed axes sum to a vector of length zero or two. Since the Bloch vector has length at most one, the three absolute projections sum to at most two. Averaging over the three bases gives $A_y\leq 1/2+2/6=5/6$.

## What separate maxima leave out

Compare the two-basis apparatus with a second indicator for the same lever. Keep the reversing switch, delivery schedule, late labels and deadline. Replace the qubit encoder with two classical channels and a selector. On each trial an independent fair coin directs the bit $s$ to one channel. The first passes it faithfully. The second passes it with probability $1/\sqrt{2}$ and flips it otherwise. The inspector knows these rates. At delivery she copies the channel name and the outgoing bit into blank stores. No record of the possible flip reaches her.

Once $k$ arrives, the first channel settles the lever position. Either position remains possible on the second channel, where the best guess follows the outgoing bit after undoing $k$. The complete record gives

$$
A=\frac12\left(1+\frac1{\sqrt{2}}\right)=A_*,
\qquad C=\frac12.
$$

**The two arrangements have the same separate maxima. Only the second supplies both from one record.** The coupling to the lever differs. The question, prior odds, reporting rules and deadline are the same.

For an organization $O$, fix the preparation law, accessible systems, memory budget, requests and deadline. Let $\Pi_O$ contain the procedures it can carry out before the request is known. Write $S_i(\pi)$ for the best score on request $i$ using what procedure $\pi$ has made available, including any permitted later evidence. Compare

$$
\mathcal R_O=\{(S_1(\pi),\ldots,S_m(\pi)):\pi\in\Pi_O\}
\quad\text{with}\quad
\left(\sup_{\pi\in\Pi_O}S_i(\pi)\right)_{i=1}^m .
$$

The vector of separate maxima can lie outside the attainable region $\mathcal R_O$. [Chapter 27][comparison] asks what one record can supply in place of another. Here the inspector must also decide which record to make. For an account of [perspective][perspective], it may matter how the available readings constrain one another.

Once all evidence has arrived, two classical bits suffice to preserve both scores for this fixed binary question. Save the best guess and a flag saying whether the other answer is impossible. This summary can discard the odds and the evidence of which route supplied the mark. It also comes too late to help the inspector choose how to measure.

This leaves [a separate question][occasion] about the original lamp on a particular stroke. Reversing the lever with the switch locked would change the colour. With the switch redrawn each time, the colour alone gives no evidence of the position. Did the lamp read the lever position on that stroke, or only its relation to the wiring?

## A request that can come early

When we mark the deadline on a diagram, it is easy to credit a reader with information the apparatus never delivered. Here is an entirely classical example.

Follow a sealed housing, controller, latch and scheduler over $[0,5]$. At 0 the controller resets the latch to dark and selects a spring or a gap with equal chances. At 4 the gap lights the latch and the spring leaves it dark. The latch keeps its value until 5. Independently, the scheduler sends a single unmarked request at $e=2$ with probability $a$ or at $e=5$ otherwise, with $0<a<1$.

An inspector $[0,e]$ knows the rule. She sees the latch only on the request, has no clock or other cue to elapsed time and must answer immediately. A second version adds a clock bit $[0,5]$, initially zero and set to one at 4. A copy delivered with the request tells her whether the test has run. Neither version gets a second look.

| Record with the timing bit | Spring | Gap |
|---|---:|---:|
| Early, dark | $a$ | $a$ |
| Late, dark | $1-a$ | $0$ |
| Late, bright | $0$ | $1-a$ |

Without the timing bit the two dark rows merge. Even if we know the actual query came at 5, a gap at 2 remains possible for the first inspector seeing dark. Only bright settles anything for her. The second inspector can answer on either late result.

The fraction answerable without error rises from $(1-a)/2$ to $1-a$. The best forced guess succeeds with probability $1-a/2$ in both versions. Without the bit, guess spring on dark. With it, answer every late request correctly and guess on the early ones. The timing bit changes the warrant of a particular answer while leaving average guessing accuracy alone.

## Sources and related notes

- Manuel A. Ballester, Stephanie Wehner and Andreas Winter, [*State Discrimination with Post-Measurement Information*, p. 6 of the preprint][post]. They specify the order of measurement, storage and the later announcement of the basis. The calculation above adds the reversing switch and derives the fraction of error-free answers with withholding.
- Deepthi Gopal and Stephanie Wehner, [*Using post-measurement information in state discrimination*, pp. 5–7][guess]. Their BB84 guessing probability applies to $s$. The later wiring label converts the guess to one about $x$.
- Nikola Andrejic and Ravi Kunjwal, [*Joint measurability structures realizable with qubit measurements*, Theorem 5 and Remark 2][axes]. For evenly spaced planar axes their construction uses directions along the axes for odd counts and halfway between adjacent axes for even counts.
- Pavel Sekatski and colleagues, [*Certification of quantum correlations at arbitrary distances through routed Bell tests*, Appendix B.2, Lemma 2][region]. The two-basis bound above also follows from their steering result. Use the normalized effects $E_y/\operatorname{Tr}(E_y)$ as their ensemble of states with weights $\operatorname{Tr}(E_y)/2$. For each mark that settles one basis, withhold on the equally likely other basis where the guess is a coin toss. Give the best guess everywhere else. Their answer rate is then $T=1-C$. Withholding on fair guesses leaves the probability of a correct answer minus that of an incorrect one unchanged at $W=2A-1$. The edge between their vertices for one and two answered settings gives the displayed line.
- [Quantum readings][quantum] and [what two visits can reveal][visits] ask which operations and memories a reader may use.

[deadline]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_34-27-when-do-two-readers-know-the-same-thing.qmd#reading-deadline
[guide]: ../guides/thought-experiments.md
[occasion]: open-questions.md#q05-a-reading-on-this-occasion
[post]: https://arxiv.org/pdf/quant-ph/0608014#page=6
[guess]: https://arxiv.org/pdf/1003.0716v2#page=5
[axes]: https://arxiv.org/pdf/2003.00785v2#page=10
[region]: https://arxiv.org/pdf/2502.12241v4#page=12
[comparison]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_34-27-when-do-two-readers-know-the-same-thing.qmd#ch-same-knowledge
[perspective]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_58-glossary.qmd#g-perspective
[quantum]: open-questions.md#q10-quantum-readings
[visits]: 2026-12-14-what-can-two-visits-reveal.md
[grounds]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#grounded-reading-histories
