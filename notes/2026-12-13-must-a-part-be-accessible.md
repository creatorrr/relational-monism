---
title: "Must a physical part be independently accessible?"
date: "2026-12-13"
status: resolved
tags: [parts, reading, causation]
---

# Must a physical part be independently accessible?

**Working decision for Q01.** Independent access is a further property a part can have relative to a particular apparatus. Removing a handle can take away an experiment while leaving the part in place. Reserve the [glossary’s present test][part] of separate preparation and readout for an *independently accessible part*. This is a proposal for the terminology. The manuscript still uses its original definition.

We can examine any specified extent. To call it a unit for a particular physical argument, say what singles it out and which changes should preserve that role. A bob has a material boundary. A mode has a characteristic motion spread across both bobs. These grounds can coexist. Whether every selection of constituents also forms a part in its own right remains open, as does the status of anything inaccessible to every physically possible reader.

## Two pendulums and one handle

In [Chapter 6][modes] the bobs have displacements $x_L,x_R$. The common and difference coordinates are $u=(x_L+x_R)/2$ and $v=(x_L-x_R)/2$. The inverse gives $x_L=u+v$ and $x_R=u-v$. Translate the handle and the ruler along with the positions.

| Operation | Bob coordinates | Mode coordinates |
| --- | --- | --- |
| Hold the right bob at zero and set the left one | $(a,0)$ | $(a/2,a/2)$ |
| Give each bob a handle | $(a,b)$ | $((a+b)/2,(a-b)/2)$ |
| Read the left ruler | $x_L$ | $u+v$ |

With one handle, three meters reporting $x_L$, $2u$ and $2v$ agree on **every** preparation at release. A second handle lets us set $(4,4)$ mm. The three meters now report 4, 8 and 0 mm.

Waiting gives us another test. Release the bobs from rest at $(4,0)$ mm. Choose a light spring giving the difference mode twice the frequency of the common mode. In the undamped small-motion model, after half a common period $u$ has changed sign and $v$ has completed one cycle. The readings are now 0, −4 and 4 mm. In general, at this delay the left ruler reads $-x_R(0)$. Waiting changed what the ruler could tell us. The right bob was still fixed at zero during preparation.

A change of coordinates preserves the experiment when it carries across the preparations, evolution, physical couplings, permitted operations and readouts at their stated times, in both directions. In [equation (58)][embedded] the dynamics and the embedding do different jobs. A mode may evolve independently even when the handle always excites two modes together.

## How to pick out a part

**Follow a specified part through the description.** [Note M][restriction] gives the restriction $r_{UV}$ from the whole to a chosen extent. We can describe where the left bob is without installing a ruler there.

**Specify what a separate adjustment would leave fixed.** Write $g(x)$ for the selected value and $s(x,v)$ for replacing it by $v$. Suppose both maps are total and obey

$$
g(s(x,v))=v,\qquad s(x,g(x))=x,\qquad s(s(x,v),w)=s(x,w).
$$

Choose a reference value $v_0$. The map $x\mapsto(g(x),s(x,v_0))$ exhibits a product of the value space and the states whose value is $v_0$. Its inverse sends $(v,c)$ to $s(c,v)$. The three identities verify both round trips. [Johnson, Rosebrugh and Wood, Corollary 13, p. 741][writes] give this result for sets. The existence of the maps leaves us to establish which adjustments the apparatus can perform.

**Find a mode from the equations of motion.** Write $x=(x_L,x_R)^{\mathsf T}$ and the free equations as $\ddot x=-Kx$, with two distinct squared frequencies $\lambda_s<\lambda_f$. Then

$$
\Pi_f=\frac{K-\lambda_s I}{\lambda_f-\lambda_s}
$$

annihilates the slow mode and preserves the fast one. For the identical bobs it sends $x$ to $(v,-v)$. A change of linear coordinates $T$ carries the projector to $T\Pi_fT^{-1}$. Now give the apparatus only equal drives on the bobs and a meter of their average displacement. Opposite motions can stretch the spring and remain invisible to this meter for the entire experiment. We can identify the difference mode from the equations even then. If $K$ is a multiple of the identity, the free equations single out no preferred direction.

### Does difficulty separating a part measure how much it belongs?

The suggestion in *How does a part belong, and how is it picked out?* (13 December, §3) gives two precise tests. With a fixed split into $V,W$, arbitrary replacement of $v$ holding $w$ fixed stays admissible exactly when the admissible pairs fill the product of their projections. For a joint probability law $p$, independently resampling $V$ from its marginal restores the same law exactly when $p=p_V\otimes p_W$.

Neither test settles how the parts interact. Give two bits independent setters and allow every pair. Apply the reversible operation $(a,b)\mapsto(a,a\oplus b)$. Independent fair inputs give independent fair outputs, since this merely permutes the four equally likely pairs. Prepare $b=0$ and the second bit copies the first perfectly. The same registers support separate adjustment before the gate and a reading across the cut during operation. Configuration, statistical dependence and coupling require separate tests.

## Which parts can the elementary moves reveal?

Suppose we know exactly which states of a finite apparatus are one elementary change apart. Join those pairs by edges. In one special case the graph itself picks out coordinates. Assume every combination of coordinate values occurs and two states are adjacent exactly when they differ in one coordinate. Each coordinate has at least two values. This is a Hamming graph. See Wilfried Imrich and Sandi Klavžar, [*On the Complexity of Recognizing Hamming Graphs and Related Classes of Graphs*, §3.1, p. 213][hamming].

Group edges in the same triangle and opposite edges of every square with no diagonal. Continue joining groups with a common edge. A triangle changes only one coordinate. A square without a diagonal alternates between two. These rules therefore never merge distinct directions. They also find every edge in a direction. At fixed values of the other coordinates the edges form a complete graph, linked by triangles or consisting of one edge. Changing one other coordinate links corresponding edges by a square. Delete one direction. The remaining connected components are exactly the value classes of that coordinate. This recovers the coordinates up to relabeling. It grants no separate control over them.

**What if we can see every state but only at fixed ticks?** Consider a four-position register, drive and clock over $[0,2n]$. Label the positions $00,01,10,11$. At each integer step the drive makes one fresh random choice. An investigator $[0,2n]$ has both move diagrams in memory. Can she tell by $2n$ which drive is installed? She can prepare any position at 0, copy the entire position at every even tick and choose a new start after each copy. She retains all choices and replies until $2n$. No record of an intermediate move reaches her.

- One drive moves to either neighbor on the square, each with probability one half. Exactly one digit changes.
- The other stays put or moves directly to the opposite corner, each with probability one half. Its only edges between distinct positions are the two diagonals.

After two steps either drive leaves the register at the starting corner or its opposite with equal chances. The exact two-step laws agree at every start, so even adaptive choices at even ticks give the same record laws. A single view at 1 with the starting position retained separates the designs perfectly. Only the first graph supplies the square's two coordinate directions. The example limits what one sampling schedule can establish about elementary changes. The graph test is a sufficient way to identify candidate parts in a particular model. Changing the clock resolution can change our evidence for those parts without removing anything from the apparatus.

## Which parts contribute to a reading?

Fix a finite list of candidate parts, a reader, source alternatives, permitted operations, accuracy and deadline. Let $\mathcal R_O(S)$ be the tasks the reader can perform with access to the responses of $S$ in the intact organization $O$. Assume additional access can be ignored.

$$
B_O(P_i\mid S)=\mathcal R_O(S\cup\{P_i\})\setminus\mathcal R_O(S),
\qquad
\operatorname{Pick}_O(q)=\min_{\subseteq}\{S:q\in\mathcal R_O(S)\}.
$$

The first function gives the additional tasks made possible by access to $P_i$. The second returns every sufficient set from which no member can be dropped. These are [minimal path sets in reliability theory][paths].

For an achievable task $q$, the union of its minimal sufficient sets gives all parts that can contribute in some group. Their intersection gives the indispensable parts. To see the first claim, take a successful group that would fail without $P_i$ and discard dispensable members. Every reduction to a minimal sufficient set must retain $P_i$. Conversely, removing any member of a minimal set loses the task. The second claim follows because every successful group contains a minimal one.

A message $x$ might be available directly at $A$, and also through two registers $B=r$ and $C=x\oplus r$, with $r$ an independent fair bit. A reader able to combine the registers has two minimal routes, $\{A\}$ and $\{B,C\}$. All three contribute. None is indispensable. This test selects among parts already specified.

## What the second pin contributes

Use [the press][pins] with A set to 1010 or 1110. Write $a$ for its second bit. B starts at 1111. A 1 means out. Assume rigid parallel boards, equal pin travel and a drive strong enough to move free pins. If a projecting partner meets a second pin jammed out, the drive stalls before any pin retracts. Keep the drive command fixed when varying $a$. Let completion follow from the mechanics.

Give a technician access to selected final positions by the deadline. The question is whether the drive was engaged with a recess at position two.

| Cases admitted | Possible final rows on B | Minimal sufficient sets of pin positions |
| --- | --- | --- |
| Driven, second pin free | 0101, 0001 | $\{2\}$ |
| Driven, second pin jammed out | 0101, 1111 | $\{1\}$ or $\{3\}$ |
| Either mechanism, also allowing idle trials | 0101, 0001, 1111 | $\{1,2\}$ or $\{2,3\}$ |

Only 0101 answers yes. In the last row the answer is $(1-b'_1)b'_2=(1-b'_3)b'_2$. Either neighbor supplies the completion check.

Now lock the jammed pin in the recessed position, keeping the drive engaged. Both settings of $a$ give 0001. Its fixed outward position had revealed nothing, yet its ability to block the stroke enabled the distinction elsewhere.

Let $O^{[-i]}$ denote the apparatus after a specified intervention disabling a contribution of $P_i$. Comparing the full task sets of the two arrangements gives the capacities lost, $\mathcal R(O)\setminus\mathcal R(O^{[-i]})$. Name the replacement, preserve the question and check the other routes. Removing hardware can also open a new route.

[Note J][nested] separates what is present, accessible, used and lost under intervention. [Chapter 32][belonging] asks about support in both directions for membership in a self-maintaining loop. These tests can disagree. Finding a sufficient set for a technician leaves open what the press registered during the encounter.

**Return to the [untouched pin][handoff].** A completed stroke can be evidence the technician already has. Requiring completion of every alternative stroke can exclude the very obstruction that reveals what the jammed pin does. Which histories should decide whether the pin itself made a reading?

[hamming]: https://www.mathe2.uni-bayreuth.de/axel/papers/klavzar%3Aon_the_complexity_of_recognizing_hamming_graphs.pdf#page=5
[part]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_58-glossary.qmd#g-part
[modes]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_08-6-when-a-relationship-becomes-a-property.qmd#worked-example-two-coupled-pendulums
[embedded]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_38-30-quality-is-organization.qmd#eq-organization
[restriction]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#spring-extensions
[writes]: https://www.jucs.org/jucs_16_5/algebras_and_update_strategies/jucs_16_05_0729_0748_johnson.pdf#page=13
[paths]: https://arxiv.org/pdf/1401.0803#page=1
[pins]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_29-23-a-reader-that-recovers.qmd#pin-boards
[nested]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd#nested-readership
[belonging]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_58-glossary.qmd#g-belonging
[handoff]: 2026-12-13-what-could-have-differed.md
