---
title: "Did the first pin on B read the second pin on A?"
date: "2026-12-14"
status: open
tags: [reading, evidence, memory]
---

# Did the first pin on B read the second pin on A?

**A technician can pass an earlier setting of $A_2$ to $B_1$ through $A_1$.** She can also produce the same pattern by setting both pins from a card. In a further experiment, changing the earlier setting flips $B_1$ every time, yet seeing $B_1$ alone gives an inspector no evidence about that setting.

“One reader read another” cannot be chained without specifying what each one read. The second reader may register a different distinction in the first reader’s history.

## The same two rows

An inspector $r$ arrives when the press opens at $t_6$ and must answer by $t_7$. The inspector can see all four final pins on B, knows how the [free press][press] works and brings a reliable log of the preparation protocol. On ordinary trials the first two pins on A are set alike. The log leaves the order and method of setting them open. The inspector can invert a bit and compare rows. There is no view of the technician at work.

Ask two questions. Did $A_2$ project at the stroke? Did its earlier setting supply the value that reached $B_1$? The reader asked about is $B_1$. Its response is its position at the end of the stroke. It has no procedure for investigating how A was set.

| Time | Place and interaction |
| --- | --- |
| $t_0$ | At the bench the technician T resets B to 1111, sets $A_3A_4=10$ and clears her working memory $m$. A card bears one bit $u$. The first two pins on A have separate setters and can start in either position. |
| $t_1$ | T reads the card and sets one of the two pins, $A_i$, to $u$. |
| $t_2$ | At the bench T writes into $m$ either the value on the card or the position she samples at $A_i$. |
| $t_2$ to $t_5$ | T retains $m$. Pin $A_i$ stays in place. |
| $t_5$ | T sets the other pin $A_j$ from $m$ and locks A. |
| $[t_5,t_6]$ | The drive brings the boards together. Each projecting pin on A pushes its free partner on B into its recess. The frame keeps the boards parallel. The catches on A unload when the boards part. B keeps its positions. |
| $[t_6,t_7]$ | The inspector reads B at the bench and answers. Neither the card nor T’s choice of what to consult reaches the inspector. |

With $1$ for a projecting pin, [Note J][pin-law] gives $b'_i=(1-a_i)b_i$. Here $b_i=1$. The rows are 0010 giving 1101 and 1110 giving 0001. The inspector can recover $a_2$ from $1-b'_2$, or even from $1-b'_1$ given the protocol.

| What T consulted to set $A_j$ | How the value reached $B_1$ |
| --- | --- |
| The card again | Both A pins follow the card. $A_2$ contributes nothing to $B_1$. |
| A sample of $A_1$ | $A_1$ supplies both the copy at $A_2$ and the impression at $B_1$. |
| A sample of $A_2$ | $A_2(t_2)\to m\to A_1(t_5)\to B_1(t_6)$. |

Take $u=1$ so that $B_1$ actually moves. Compare two free strokes starting with the same locked $A_1$ and different settings of $A_2$. The result at $B_1$ is the same. Over the longer interval, the last row carries the earlier distinction through a relay. Even a film of every pin position and a log of the **value** of $m$ can agree in the first and last rows if T starts with $A_2$ in both. The viewer still cannot establish [the route][route].

## When to interrupt the copy

Give a second investigator access from the reset of the first trial through the readout of two further trials. The investigator records $u$, the site and time of each intervention and the resulting B row. Assume one fixed procedure throughout. A local switch can reverse a pin just after T sets it, before she can consult it. T has no other indication that the switch operated. Reset the apparatus and use the same card each time.

| T’s procedure | Reverse $A_2$. Does $B_1$ change? | Reverse $A_1$. Does $B_2$ change? |
| --- | --- | --- |
| Consult the card twice | No | No |
| Copy $A_1$ to $A_2$ | No | Yes |
| Copy $A_2$ to $A_1$ | Yes | No |

The investigator can compare each opposite pin with $1-u$ and look up the pair of answers. A single reversal at $A_2$ leaves two procedures possible after a negative result. Reversing either pin **after** T has finished copying leaves the opposite pin unchanged in all three cases.

In the notation of the [guide][guide], let $\mathcal C$ pair an ordinary trial with a trial in which the switch reverses $A_2$ between $t_1$ and $t_2$, with T starting at pin two. The target is $q(h)=A_2(t_2)$ and the response is $s(h)=B_1(t_6)$. On those pairs $s$ changes exactly when T samples the pin.

The late inspector’s $\mathsf H_G$ contains only ordinary trials. The row settles $A_2$ **at the stroke**. At $t_2$ T might still have had $A_2$ to set. Give the inspector a dated entry confirming that T started at pin two. Now the row settles $q$ as well. The surviving histories still disagree on what T consulted.

A surviving record of what T consulted could settle the original trial even if her procedure varied. Applying the later tests to the earlier trial depends on stability, as in [Chapter 8][relay].

This is why “leave everything earlier unchanged” needs care. T following a fixed card deterministically cannot write a different bit with the entire past and mechanism identical. Here the switch supplies a specified alternative input. We keep the card and copying rule fixed and let anything the altered pin feeds respond.

## The linkage and the frame

The claim that a linked pair admits no test was too broad. Specify the time and the quantity.

- **Once locked**, an ideal linkage imposes $a_1=a_2=q$. At the stroke $B_1$ registers the common setting at tip one. The intact assembly offers no pair of locked states differing only at tip two.
- **While being set**, the pair might be driven at tip two, at tip one or at a central handle. Give an investigator at the bench force sensors at the handles and a timed record of motion along the link from setting to release. If the record shows a push at tip two moving tip one through the link, that earlier action lies on the route. The one-coordinate constraint alone supplies no transmission history. Different handles can give the same $q$ and the same final $B_1$.
- **During the stroke**, even separate pins can affect one another through the frame. In the [jammed press][jam], let $A_1$ project and $B_2$ be stuck out. A projecting $A_2$ stalls the drive before any free pin retracts. A recessed $A_2$ lets $B_1$ retract. The drive command stays fixed. Completion changes. An inspector who knows this arrangement can infer $a_2$ from $b'_1$ at release. A contact between $A_2$ and $B_1$ was never required.

## Does the original distinction travel?

Return to the free press. Now T always sets $A_2$ first, samples it at $t_2$ and stores its value $x$. A new inspector arrives at $t_6$ with a checked description of the procedure T follows. From $t_6$ to $t_7$ the inspector can see only $B_1$. At $t_7$ that window closes. By $t_8$ a second window shows $B_2$. The inspector has one blank bit of working memory and can compare it with a visible bit. The question at both deadlines is **what was $A_2$ at $t_2$?**

Make two changes to the timeline. At $t_3$ an independent setter puts $A_2$ at $z$ and leaves it there. Both values of $x$ are possible with either $z$. At $t_4$ T either keeps the first sample, replaces it with the second or records whether the samples differ. In each case she writes $A_1=m$ at $t_5$. The press and both windows follow the same schedule.

| T’s memory at $t_5$ | First window $y=b'_1$ | What survives of $x$? |
| --- | --- | --- |
| Keep $m=x$ | $1-x$ | The inspector can recover $x$ at $t_7$. |
| Replace $m=z$ | $1-z$ | T read $x$ at $t_2$. Neither window retains it. |
| Compare $m=x\oplus z$ | $1-(x\oplus z)$ | The first window says whether the two samples agreed. |

Here $\oplus$ means addition modulo two. In the comparison, hold $z$ fixed and reverse $x$. **The first pin on B always flips.** Now let $z$ be a fair bit independent of $x$ and hidden from the inspector. Then

$$
P(y=1\mid x=0)=P(y=1\mid x=1)=\tfrac12.
$$

The first window leaves the odds of $x$ unchanged. If the inspector’s description omits whether T compared or replaced, even perfect knowledge of these two probabilities leaves the procedure open. Replacement gives the same probabilities, although reversing $x$ never changes its output.

Give the inspector the checked comparison rule again. Suppose $y=0$. Both $(x,z)=(1,0)$ and $(0,1)$ fit. At the second window $v=b'_2=1-z$. With the first bit still in memory the inspector can now answer

$$
x=y\oplus v.
$$

For example, $R_{r,t_7}(h_*)=0$ leaves both histories open. With $R_{r,t_8}(h_*)=(0,1)$ only $(x,z)=(1,0)$ survives. If all traces of the first bit were erased when its window closed, the second window alone would leave $x$ open. Waiting helped because a second record met a surviving first one. [Chapter 23][pair] gives the corresponding two-coin example. Here the two samples come from the same pin at different times.

## Can we hold the later setting fixed?

Keep T’s comparison rule. Change what happens at $t_3$. In one press leave $A_2$ alone. In the other fit a setter that restores the value on the original card. The inspector knows T’s rule and has no view of the setter. On every ordinary trial $x=z=u$. The pin positions and the bit in T’s memory agree at every listed time. Both windows together leave the choice of press open.

Give the investigator the earlier switch again. Keep $u$ fixed and reverse $A_2$ just before $t_2$, so $x=1-u$. Read $B_1$ at release.

| At $t_3$ | Second sample | First window on an ordinary trial | First window after the reversal |
| --- | --- | --- | --- |
| Leave the pin alone | $z=x$ | 1 | 1 |
| Restore from the card | $z=u$ | 1 | 0 |

In the first press T samples the changed value twice. Its two contributions cancel. In the second the setter restores the pin after the first sample. The effect survives in T’s memory. The investigator can identify the arrangement from the last column if these are the two possibilities.

**Keeping the same apparatus rule can require letting the later value change.** In the first press, holding $z$ fixed while reversing $x$ would require an additional intervention. In the second press the apparatus itself keeps $z$ fixed. The order of observations and the values they recorded on ordinary trials could never have supplied this difference.

## What can be proved for a binary relay

Consider a deterministic sequence of one-bit stores. Fix all additional inputs $z$ to the sequence. Each stage takes the previous bit as its sole input from the source. If any stage sends 0 and 1 to the same value, all later stages receive identical inputs in the two runs. Otherwise each stage copies or reverses the bit. Their composition preserves the distinction, with a reversal exactly when an odd number of stages reverse it.

Now allow $z$ to vary. Suppose both $x$ values remain possible at every $z$ and changing $x$ always flips the final bit $y=F(x,z)$. Then

$$
y=x\oplus k(z),\qquad k(z)=F(0,z).
$$

The equation follows by testing $x=0$ and $x=1$. Suppose a second record $w=g(z)$ reaches the same reader. **The pair $(y,w)$ determines $x$ exactly if and only if all settings giving that $w$ agree on $k$.** If they agree, undo the indicated reversal. If they disagree, take opposite $x$ values at the two settings. They give identical $(y,w)$. For recovery on every trial the condition must hold at every attainable $w$, and the reader must be able to carry out the decoding in time.

In the comparison press $k(z)=1-z=v$. The second pin tells the inspector which way to read the first. A reader need only recover the net reversal. Many different routes can still fit the answer.

## Which relation does the reference select?

A dial makes the role of the later setting visible. Follow a technician, two pointers $P,Q$, a marker $K$, a detent and a mechanical follower over $[0,3]$ on a dial numbered 0, 1, 2. Use arithmetic modulo three. At 0 the detent fixes $j$ and the follower holds $K=P-j$ as the technician sets the two pointers independently. Two contacts and a gate $[2,3]$ sample the settled positions at 2. The gate sends an ON pulse if either pointer matches $K$ and an OFF pulse otherwise. A lamp $[2,4]$ starts blank and retains the result from 3. An inspector $[3,4]$ knows the preparation rule, copies the lamp at 3 and keeps it until her answer at 4.

Let $d=P-Q$. The two conditions $P=K$ and $Q=K$ mean $j=0$ and $j=d$ respectively. This gives the following table.

| Detent | $d=0$ | $d=1$ | $d=2$ |
|---|---|---|---|
| $j=0$ | On | On | On |
| $j=1$ | Off | On | Off |
| $j=2$ | Off | Off | On |

Lock $j=1$. All nine pointer pairs remain possible. The apparatus answers exactly whether $d=1$. A match with a moving physical reference selects a distinction about the relation between the pointers. The answer can be exact without a separate register containing their difference.

Now admit only $d\in\{1,2\}$ and draw $j$ fairly from $\{1,2\}$ independently of $d$ on each trial. At either fixed detent every reversal flips the lamp. Over the admitted trials the lamp alone is equally likely to light for either offset. A second store $[0,4]$ copying the detent at 0 and delivering it at 4 would let the inspector recover $d$ perfectly. If the detent instead stays fixed but unknown across two strokes, an inspector retaining both lights can already tell whether the offsets agreed. Use two copies of the schedule shifted by four ticks, with the detent held over $[0,8]$ and inspector memory over $[3,8]$.

Even “remove the offset” needs a physical operation. Disconnect the follower and hold $K=2$ over $[0,3]$. Starting from $(P,Q)=(0,2)$, return $P$ to 2 on one fresh preparation or $Q$ to 0 on another. Both moves restore equality. Only the second extinguishes the lamp. The contact window opens only after settling. An inspector with just the original light cannot tell whether the original offset was made by advancing $P$ from $(2,2)$ or retreating $Q$ from $(0,0)$. A copy of the starting positions, written at 0 and kept to 4, would separate those histories.

## What remains open

The [three questions][guide] separate a physical influence, the distinction registered and the warrant available to an investigator. With the independent setter I would credit $B_1$ with reading **whether the two samples agreed**. For each fixed $z$ it distinguishes the two earlier $x$ values. Over the full set of preparations $B_1$ alone leaves $x$ open. [Note M][histories] explains what the joint record settles.

Should we credit $B_1$ itself with reading the earlier value when the sense of its response depends on a later setting it cannot separately access? A possible test is to lock the later setter at a known value, then let it vary unseen, then reveal it only to the inspector. The last change improves the inspector’s warrant while leaving every encounter inside the press intact. A definition that credits the pin with a new reading at that last step owes an account of what changed at the pin.

[guide]: ../guides/thought-experiments.md
[press]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_29-23-a-reader-that-recovers.qmd#pin-boards
[pin-law]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd#pin-perspectives
[route]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_58-glossary.qmd#g-route
[relay]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_11-8-the-object-that-outlives-its-parts.qmd#fig-relay
[jam]: 2026-12-13-must-a-part-be-accessible.md#what-the-second-pin-contributes
[pair]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_29-23-a-reader-that-recovers.qmd#pair-of-readings
[histories]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#grounded-reading-histories
