---
title: "What can two visits to the same reader reveal?"
date: "2026-12-14"
status: open
tags: [reading, memory, quantum]
---

# What can two visits to the same reader reveal?

**A qubit can give exactly the same statistics at every instant under two source settings, yet a probe that visits it twice can tell the settings apart perfectly.** The probe can even leave the final state of the qubit and its distant partner exactly as it would have been. During the encounter it has to change a correlation between them.

This bears on a proposed condition for reading. A distinction should be recoverable in some degree **from** the specified response. The responding organization need never decode it. Before using that condition we have to say what counts as access to a response over time.

## A fair register

In [Note F][flip] a source bit $x$ controls a flip of a second bit. At $t_0$ the second register holds a fresh independent fair bit $b_0$. At $t_1$ the gate leaves it at $b_1=b_0\oplus x$, where $\oplus$ is addition modulo two.

An inspector arriving after the gate and given only $b_1$ gets a fair bit under either choice of $x$. Give another inspector access at both times, a blank memory bit and a comparator. Assume its first observation leaves the classical register alone. By $t_1$ it can recover $x=b_0\oplus b_1$. Losing the first bit before comparison would spoil the test.

Both descriptions hold on the same classical trajectories. The output distance in Note F is zero. The distance between laws of the two-time record in [Note J][trajectory] is one. This does not imply that at some intermediate instant the register held a readable copy of $x$. The gate equation leaves the intermediate motion unspecified.

## Two strokes with a retained setting

Use the [comparison press][press]. An investigator attends both strokes, sees the same pin at each release, retains its first position through the reset and can compare the two positions by the second release. The investigator knows the wiring and has no access to the inputs or the concealed latch.

Before the first stroke store a fair bit $u$ in the latch. Keep it through both strokes. A controller picks an independent fair first input and makes a separate choice to repeat or reverse it on the second stroke. On each stroke the technician samples the early position $x$ of $A_2$. A setter then writes $z$ to that pin. The technician sets $A_1$ to $x\oplus z$. The free press leaves $y=1-(x\oplus z)$ at $B_1$ and $v=1-z$ at $B_2$. Reset both boards and the technician’s working bit between strokes.

Write $\Delta x=x^{(1)}\oplus x^{(2)}$ and likewise for $y,v$.

| Setter | $y$ | $v$ | $\Delta y$ | $\Delta v$ |
| --- | --- | --- | --- | --- |
| I writes $z=u$ | $1-(x\oplus u)$ | $1-u$ | $\Delta x$ | $0$ |
| II reads $x$ and writes $z=x\oplus u$ | $1-u$ | $1-(x\oplus u)$ | $0$ | $\Delta x$ |

With known wiring I, two visits to $B_1$ settle whether the input changed. Either absolute input remains open. With wiring II the same role belongs to $B_2$. If the controller **guarantees a reversal** and the wiring is unknown, the investigator can instead identify the wiring. The change of input was already given.

Two memories matter here. Replacing $u$ by a fresh independent fair bit between strokes defeats the comparison even if the investigator remembers the first position. Forgetting the first position defeats it even if the latch holds.

In the earlier version with $A_2$ left alone, $z=x$. Then $B_1$ is constant and $B_2$ keeps $1-x$. The two contributions cancel at the first pin only.

## Two shutters and a changed address

Can a visitor keep the observed statistics intact while changing every trial? Consider two concealed shutters, a pointer and a display register over $[0,3]$. A preparer $[0,1]$ draws three independent fair bits at 0, the shutter values $r_0,r_1$ and the address $i$. At 1 the display shows $(i,r_i)$. An investigator $[1,3]$ knows the mechanism, sees only the display and retains this first pair. At 2 a source and gate $[2,3]$ take a fresh independent fair bit $x$, consult the shutter opposite the current address $j$ and overwrite the display with $c=x\oplus r_{1-j}$. The investigator sees $c$ at 3 and must recover $x$.

Leave the display alone and $j=i$. The mask is the unseen, independent shutter. Even the two visits together give no advantage. Instead use a switch and fresh fair coin over $[1,2]$ after the first copy and before the gate. Reverse the address and replace the displayed shutter value with the coin. Now $j=1-i$ and $c=x\oplus r_i$. The retained bit gives the answer exactly.

For either fixed $x$, three checks would pass in both arrangements.

- The displayed pair immediately before the gate consists of two independent fair bits.
- The joint law of that pair and $c$ is uniform on all eight triples.
- The final law of $(c,r_0,r_1)$ agrees because the gate's address is still uniform and independent of the shutters.

What fails is the earlier relationship to the shutters. Immediately before the gate the displayed bit used to match its addressed shutter every time. It now matches half the time. An extra latch $[1,3]$ copying the address just before the gate would let the investigator compare it at 3 with the address retained from 1. That check would reveal a reversal on every modified trial. The investigator's memory of the original bit is also absent from the three checks. A preservation claim has to name the records, times and surrounding relationships it covers.

## A qubit and a distant partner

The question is which of two operations a source performed. The choice $x$ is classical. The apparatus has calibrated axes. No information about $x$ enters through the controls of the measuring device.

| Event | Encounter |
| --- | --- |
| $t_0$ | Prepare $B,R$ together in $\lvert\Phi^+\rangle=(\lvert00\rangle+\lvert11\rangle)/\sqrt2$. Keep $R$ isolated in a vault. |
| $t_1$ | If a probe is admitted, its independent memory $M$ interacts with $B$ at the bench. |
| $t_2$ | The source applies $Z_B^x$ to $B$ alone. For $x=0$ this is the identity. For $x=1$ it reverses the sign of $\lvert1\rangle$. |
| $t_3$ | The same probe, if present, interacts with $B$ again. Its memory has remained coherent. |
| $t_4$ | The investigator must answer from the systems made available to it. |

**One visit.** With the probe absent, the reduced state of $B$ is $I/2$ for every local unitary along either evolution. An inspector given $B$ alone at any one time gets no evidence about $x$. An inspector able to reunite $B,R$ after the operation by $t_4$ can distinguish $\lvert\Phi^+\rangle$ from $\lvert\Phi^-\rangle$ exactly by measuring $X_B X_R$. Here $X$ exchanges $\lvert0\rangle$ and $\lvert1\rangle$.

**Two visits.** Keep the vault closed. Give the investigator a memory qubit $M$ initially in $\lvert+\rangle=(\lvert0\rangle+\lvert1\rangle)/\sqrt2$. At both visits apply the same controlled flip $C$ with $M$ controlling $B$. Read $M$ in the $X$ basis at the end. For either source choice,

$$
C(I_M\otimes Z_B^x)C=Z_M^x\otimes Z_B^x.
$$

On the $\lvert0\rangle_M$ branch the source acts as usual. On the $\lvert1\rangle_M$ branch it acts between two flips and $XZ^xX=(-1)^xZ^x$. This relative sign sends the memory to $\lvert+\rangle$ or $\lvert-\rangle$. It gives the answer with certainty. The identity holds on arbitrary inputs to $B$, including the input entangled with $R$.

The probe touches only $B$. What it distinguishes is the action between the visits. In the Heisenberg description $Z^x X Z^x=(-1)^x X$. A sign in the $X$ basis is preserved or reversed. This statement concerns these two possible operations. It needs no assignment of values to incompatible unmeasured observables.

[Halliwell, Section IV.A, equations (4.1)–(4.3)][halliwell] gives a related two-visit comparison. [Bisio, Dall’Arno and Perinotti, Definition 3][marking] formulate the more general task of labelling an operation while delivering its action on the input.

## What the first visit costs

For the probe above the state just before the source acts is

$$
\frac{\lvert0\rangle_M\lvert\Phi^+\rangle_{BR}
+\lvert1\rangle_M\lvert\Psi^+\rangle_{BR}}{\sqrt2},
\qquad
\lvert\Psi^+\rangle=\frac{\lvert01\rangle+\lvert10\rangle}{\sqrt2}.
$$

The original $Z_B Z_R$ correlation has fallen from one to zero. After the second visit the pair has exactly the state it would have had without either visit. Checking only the final pair would miss the change.

Even during the visits we can keep $B$ at $I/2$. Implement each controlled flip by a continuous controlled unitary. On each branch of $M$ the reduced state of $B$ undergoes a local unitary and stays at $I/2$. Tracing over the orthogonal control states gives the same mixture at every instant.

**Bound for this experiment.** Allow any first operation on $B$ and the investigator’s memory, one use of $I$ or $Z$ on $B$, then any readout of $B,M$. The investigator has no access to $R$ or to the source itself. Write $c=\langle Z_B Z_R\rangle$ just before the source acts. Let $D$ be the trace distance of the two states available on $B,M$ immediately afterwards. Then

$$
D^2+c^2\le 1.
$$

To see this, purify the state immediately before the source acts to $\lvert\psi\rangle_{BMRE}$, with any extra environment $E$ inaccessible. The two states on $B,M$ have purifications

$$
\lvert\psi\rangle,\qquad Z_B Z_R\lvert\psi\rangle.
$$

The extra $Z_R$ in the second expression merely chooses a purification. Tracing out $R,E$ removes its effect. The overlap is $c$, so the pure-state trace distance is $\sqrt{1-|c|^2}$. Discarding $R,E$ cannot increase it. These are [Watrous, equations (1.183)–(1.184)][watrous]. No later processing of $B,M$ can improve the optimal discrimination.

The bound is tight. Prepare $M$ as $\cos\theta\lvert0\rangle+\sin\theta\lvert1\rangle$ and use the same two gates. For $0\le\theta\le\pi/4$ the intermediate correlation is $\cos(2\theta)$. Measuring $X$ on the final memory gives probability $(1+(-1)^x\sin(2\theta))/2$ for the plus sign. The two outcome laws therefore have distance $\sin(2\theta)$.

Suppose we allow the correlation to drop by at most $\varepsilon$, so $c\ge 1-\varepsilon$. Choosing $\cos(2\theta)=1-\varepsilon$ gives the best possible separation

$$
D_{\max}(\varepsilon)=\sqrt{2\varepsilon-\varepsilon^2},
\qquad 0\le\varepsilon\le1.
$$

Every positive allowance gives some advantage. No fixed positive advantage survives as the allowance goes to zero. Perfect discrimination requires this correlation to vanish just before the source acts. Other correlations can survive.

## A proposed condition and its limit

State the alternatives, the extent $U$, the interval $J$ and a nonempty family $\mathcal T$ of permitted readouts. Name which systems a readout may touch, which memories it can carry between visits and what its first visit must preserve. For finite records put

$$
D_{\mathcal T}(q)=
\sup_{\tau\in\mathcal T}\frac12
\sum_y\left|P^\tau_0(y)-P^\tau_1(y)\right|.
$$

Here $P^\tau_i$ is the record law for the specified preparation with $q=i$. A value above zero means some such readout can distinguish the alternatives in degree. A test of the stored state and a test of the process can have different answers at the same site.

I would require this much for a claim of readable difference. Whether the organization registered that difference on a particular occasion needs another argument.

Start a free pin out. Its final position is $b'=1-da$, with $a$ the opposing projection and $d$ an independent drive bit active with probability $0<p<1$. A late inspector with just the final position and this calibration gets a likelihood ratio $1/(1-p)$ favoring a recess when the pin is out. The same ratio is assigned even on trials secretly left idle. A log showing the drive was idle would change the inspector’s grounds. See [the gauge on a single trial][gauge].

**Open question.** Which changes introduced by a readout still let us attribute the distinction to the original encounter? In the qubit test, preserving every single-time state of $B$ and the final state of $B,R$ allows perfect discrimination. Preserving their intermediate $Z_B Z_R$ correlation forbids it.

[flip]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_50-note-f-the-exact-history-identity-and-the-limit-of-self-re.qmd#transfer-to-a-fair-register
[trajectory]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd#note-j
[press]: 2026-12-14-did-the-first-pin-read-the-second.md#does-the-original-distinction-travel
[gauge]: 2026-12-12-did-the-gauge-read-the-spring.md#what-belongs-to-the-apparatus
[halliwell]: https://arxiv.org/pdf/1604.01659#page=16
[marking]: https://arxiv.org/pdf/1509.01062#page=2
[watrous]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=42
