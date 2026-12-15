---
title: "Did the gauge read the spring?"
date: "2026-12-12"
status: open
tags: [reading, evidence, causation]
---

# Did the gauge read the spring?

A lamp lights over 99% of connections and 1% of gaps. Among the greens over real connections, at least 98 in 99 come from groups of trials in which green favors a connection. This holds for **each fixed way of grouping the apparatus settings** before an independent choice of housing. Yet every one of those green trials can belong to a group in which the lamp tells us nothing, if we change the grouping.

The bound is sharp. Whether it describes a physical reading on a particular trial depends on what the groups represent.

## Three gauges with the same calibration

Let $X=1$ mean a spring connects the ends and $X=0$ mean a gap. Let $Y=1$ mean a green lamp. Choose the apparatus settings and noise first, then randomize the housing independently. These are exact probabilities in three classical models.

- **A.** On 98% of trials the lamp reports the housing faithfully. Otherwise a selector disconnects the sensor and sends the result of a fair coin toss.
- **B.** The sensor always measures the housing. A switch reverses its answer on 1% of trials.
- **C.** The sensor always measures the housing. The lamp lights when $X+N>1/2$, where $N$ takes the values $-1,0,+1$ with probabilities $0.01,0.98,0.01$.

Let $L$ mean the live measurement entered the display circuit on this trial. For a fixed setting including all noise, write $Y_0,Y_1$ for the answers the circuit would give over a gap and a connection. The first four numbers in each row count 100 equally weighted settings. The last two columns condition on a green over a real spring, $X=Y=1$.

| Gauge | Always dark | Follows housing | Reverses answer | Always green | Live input $P(L\mid X=Y=1)$ | Necessity $P(Y_0=0\mid X=Y=1)$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 1 | 98 | 0 | 1 | 98/99 | 98/99 |
| B | 0 | 99 | 1 | 0 | 1 | 1 |
| C | 1 | 98 | 0 | 1 | 1 | 98/99 |

A and C agree even on the joint law of $(Y_0,Y_1)$. On the always-green setting, A receives a coin result. In C the live signal reaches the comparator and the offset is large enough to keep the lamp green over either housing. A tap before the comparator could expose a distinction the lamp loses.

## A bound for any fixed grouping

Write $U$ for the preselected apparatus variables and $Z=g(U)$ for the information retained about them, such as the position of a selector. Both housing choices have positive probability. For each setting group of positive probability, put

$$
p_x(z)=P(Y=1\mid X=x,Z=z),\qquad
p_x=P(Y=1\mid X=x).
$$

Write $D_g$ for the event $p_1(Z)>p_0(Z)$. This asks whether green **favors** the connection within that group. A lamp that reliably reverses its answer can also distinguish the housings, with the opposite sign.

Independence of $X$ and $Z$ gives the same group weights under either housing. The groups where green fails to favor a connection can therefore contribute at most as many greens over connections as all groups together contribute over gaps.

$$
\begin{aligned}
P(Y=1,D_g^c\mid X=1)
 &=\mathbb E[\mathbf 1_{D_g^c}p_1(Z)]\\
 &\leq\mathbb E[\mathbf 1_{D_g^c}p_0(Z)]\\
 &\leq p_0.
\end{aligned}
$$

For $p_1>0$ it follows that

$$
P(D_g\mid X=1,Y=1)\geq 1-\frac{p_0}{p_1}=\frac{98}{99}.
$$

With equal starting odds, $P(X=1\mid Y=1)=0.99$. Multiplication gives $P(X=1,D_g\mid Y=1)\geq 0.98$. Gauge A attains both bounds when the grouping records which input the selector used. This proof uses only conditional probabilities. Estimates from finite calibration runs would need their own uncertainty bounds.

Two physical interpretations require additional premises.

- **Live input.** Suppose the grouping identifies the route and every nonlive route is isolated from the fresh housing choice, so $p_1(z)=p_0(z)$ within each nonlive group. Then $D_g$ implies $L$ and the bounds carry over to $L$. [Note H's fresh challenge](../manuscripts/the-structure-of-relationships/research-edition/chapters/_52-note-h-comparing-and-composing-organizations.qmd#challenging-the-wiring) explains why a copied display with access to the same challenge would spoil that inference.
- **Necessity.** If $U$ fixes the response under either choice and we retain all of $U$, then on $X=Y=1$, $D_g$ holds exactly when $Y_0=0$. This recovers the lower bound on the probability of necessity in Jin Tian and Judea Pearl, *Probabilities of Causation*, [definition 7](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=9) and [theorem 1, equation 30](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=16). This interpretation uses a joint counterfactual model.

## The same green, three answers

Implement B with a uniform selector numbered 1 through 100. Only setting 100 reverses the answer. Suppose the selector landed on 99 and the lamp lit over a spring.

| Information retained about the selector | Green over a spring | Green over a gap | Does green favor a spring? |
| --- | ---: | ---: | --- |
| None | 0.99 | 0.01 | Yes |
| It lies in the pair 99 and 100 | 0.50 | 0.50 | No |
| It is exactly 99 | 1 | 0 | Yes |

The middle row concerns the particular group containing 99. Over the whole bench, a reader who also sees the flag can always ignore it. With equal starting odds the best success rates using the lamp together with each successive level of information are 99%, 99% and 100%. In the middle experiment the other 98 settings give a perfect answer and the flagged pair leaves a fair guess.

For each $i$ from 1 to 99, define in advance a flag $g_i$ that reports whether the selector belongs to the pair $\{i,100\}$. Given a green over a spring, each fixed flag leaves exactly one of the 99 possible settings in a group where the lamp gives no discrimination. Each setting is that exception for one flag. Thus

$$
P(D_{g_i}\mid X=1,Y=1)=\frac{98}{99}\quad\text{for every }i,
\qquad
P\left(\bigcap_{i=1}^{99} D_{g_i}\mid X=1,Y=1\right)=0.
$$

Giving a reader all 99 flags together would identify the setting exactly. Asking whether each flag **separately** makes green favor a spring is a different experiment.

## Keeping the earlier answers

Suppose an investigator asks about the flags one at a time and keeps every answer. **Among greens over real springs at least 98 in 99 still favor a spring at every stage of one such investigation**, even if the next question depends on the earlier replies.

The gauge, housing selector and lamp operate over $[0,1]$. At 0 an archive $[0,n+1]$ stores the setting $U$ before the independent choice of housing. At 1 the investigator $[1,n+1]$ copies the light and trial label. She knows the calibration and the flag rules. At each of $2,\ldots,n+1$ she can ask for a function of that trial's $U$. Her memory keeps the light, the ordered questions and their replies. She knows the setting law and can compare the chances of green within the remaining group at each step, answering by $n+1$. She has no other access to $X$.

Fix a strategy for green, the same for both housings. Imagine applying its questions to every possible $U$, including the settings where the lamp would have been dark. This gives a tree of groups defined on the original settings. Each retained answer refines the grouping. Write $\nu_x(C)=P(U\in C,Y=1\mid X=x)$. Because the setting weights agree under both housings, green ceases to favor a spring in a group $C$ precisely when $\nu_1(C)\leq\nu_0(C)$. Mark the first such group along each path. These first groups are disjoint. Every later group inside a marked one already has a first failure.

Let $B$ be their union. Summing only over the first marked groups gives

$$
P(U\in B\mid X=1,Y=1)
=\frac{\sum_C\nu_1(C)}{p_1}
\leq\frac{\sum_C\nu_0(C)}{p_1}
\leq\frac{p_0}{p_1}=\frac1{99}.
$$

In the selector example, a first negative flag excludes 100 for the rest of the investigation. Throwing away earlier answers would let each successive flag make a different green neutral. Keeping them changes the guarantee. It still permits a single green to go from favorable to neutral and back again. This bound concerns the evidence in one accumulating record. It leaves the physical route of that green open.

## What belongs to the apparatus?

Imagine one technician computing the flag tomorrow from an archive that was sealed during the trial. Another wires that same flag to a second lamp visible during the trial. The conditional probabilities agree. Only the second arrangement made that bit available at the bench in time. The selector followed the same rule in both arrangements.

[Chapter 29](../manuscripts/the-structure-of-relationships/research-edition/chapters/_36-29-before-we-stretch-the-spring.qmd#two-gauge-displays) separates a mark from its wiring. [Note M](../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#grounded-reading-histories) requires every admissible history left by a record to satisfy a claim for exact establishment. A green alone still admits a gap. The 98% bound concerns a connection and favorable conditional evidence together.

The open question is which physical fact, if any, selects a grouping for the claim that *this gauge read this spring on this trial*. A proposed definition should specify whether it concerns the sensor, the displayed mark, or the evidence that reached a particular reader by a deadline.
