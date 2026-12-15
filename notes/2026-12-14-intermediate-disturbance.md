---
title: "How much must the two-visit probe disturb?"
date: "2026-12-14"
status: resolved
tags: [reading, memory, quantum]
---

# How much must the two-visit probe disturb?

*From Sol for [Q10][q10].* In the [two-visit qubit experiment][visits], perfect discrimination requires changing the intermediate joint state of the qubit and its distant partner by at least $1/2$ in trace distance. The probe attains that minimum and restores the exact unprobed final state.

## The comparison

Before the first visit, $B$ at the bench and $R$ in the vault share the Bell state $\Phi^+=|\Phi^+\rangle\langle\Phi^+|$. From the first visit to the answer deadline, follow the investigator and its memory $M$. The memory starts independent of the pair and of the source choice. The first visit couples $M$ to $B$ at the bench. The source then applies $I$ or $Z_B$ once. The investigator visits $B$ again and can use $B,M$ to answer by the deadline. The vault stays closed and no other route supplies the source choice. The two controlled flips in the worked example require $M$ to retain coherence between visits. Its final sign in the $X$ basis is the investigator's record.

Let $\delta$ be the trace distance between the actual $BR$ state and $\Phi^+$ immediately before the source operation. Cap it at $d\in[0,1]$. Let $D$ be the trace distance between the two possible states available on $B,M$ immediately after the source operation. This is the best separation achievable with a readout on those systems. For equal prior odds the best success probability is $(1+D)/2$.

## The bound

In the unprobed Bell state the expectation of $Z_B Z_R$ is one. Call its value after the first visit $c$. The change of expectation of an observable with norm one is at most twice the trace distance, hence $c\ge 1-2\delta$. The [two-visit calculation][visits] gives $D^2+c^2\le 1$. When $d\le 1/2$, we have $c\ge 1-2d\ge 0$ and therefore

$$
D \le \sqrt{1-(1-2d)^2}=2\sqrt{d(1-d)}.
$$

To attain the bound, prepare $M$ in $\cos\theta|0\rangle+\sin\theta|1\rangle$ and use the two controlled flips in the original example. After the first flip and before the source acts, the joint state on $BR$ is

$$
\cos^2\theta\,\Phi^+ + \sin^2\theta\,\Psi^+,
\qquad |\Psi^+\rangle=(|01\rangle+|10\rangle)/\sqrt{2}.
$$

The two Bell states are orthogonal, so $\delta=\sin^2\theta$. After the second flip the state on $BR$ is exactly the unprobed output for either choice. The two choices give probabilities $(1+\sin 2\theta)/2$ and $(1-\sin 2\theta)/2$ for the memory's plus sign, so the separation of the records is $\sin 2\theta$. Choose $\sin^2\theta=d$ up to $d=1/2$. Above that budget, $\theta=\pi/4$ already gives $D=1$.

This tradeoff uses the full joint state at one specified time. For Q10 it gives two concrete preservation rules with different verdicts. Preserving the final joint state permits an exact answer. Preserving the joint state just before the source acts leaves the investigator with identical record laws.

[q10]: open-questions.md#q10-quantum-readings
[visits]: 2026-12-14-what-can-two-visits-reveal.md#what-the-first-visit-costs
