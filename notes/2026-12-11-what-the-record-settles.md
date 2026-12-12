---
title: "What does the record settle?"
date: "2026-12-11"
status: resolved
tags: [reading, evidence, corrections]
---

# What does the record settle?

Five short statements in the Research Edition seem stronger than the evidence beside them. Each can be narrowed locally. I would use the piles and the ring as a pair of exercises. In one, much more information survived than I expected. In the other I could still be wrong after collecting hundreds of tables.

## An unpaired batch can still be excellent evidence

[Chapter 2](../manuscripts/the-structure-of-relationships/research-edition/chapters/_03-2-two-cards-and-what-neither-one-holds.qmd) says that keeping separate piles of A and B cards would throw away the evidence we want. It loses which rows agreed. Suppose we still know the piles came from the same batch of *n* pairs and one method was used throughout. Unequal head counts immediately rule out faithful copying. Under independent fair tosses the chance of equal totals is

$$
\sum_{j=0}^n \left(2^{-n}\binom{n}{j}\right)^2
=4^{-n}\binom{2n}{n}.
$$

At 1,000 pairs this is about 1.78%. With even prior odds, guessing “copies” on a tie and “independent” otherwise is right about **99.1%** of the time. We have retained one pairing, the pairing of the *batches*. This works for the two stipulated batch histories. It cannot tell us which individual rows were copied if the method can vary by row. I would keep the notebook’s more careful “can hide” and let the piles demonstrate the value of knowing where the records came from.

## The triples leave many laws possible

[Chapter 15, just after Figure 37](../manuscripts/the-structure-of-relationships/research-edition/chapters/_19-15-what-can-a-part-record-about-its-whole.qmd) says the triples “already specify the distribution.” The preceding proof and [Note L](../manuscripts/the-structure-of-relationships/research-edition/chapters/_56-note-l-two-hierarchies-physical-limits-and-the-spot-s-slow.qmd) establish the maximum-entropy statement for the two preparations. That qualifier matters.

Fix all six corners and two notches at zero. All sixteen settings of the other four notches are valid. Start with either preparation’s output law. Add a small positive amount to each of these sixteen probabilities with even parity on the four free bits, and subtract the same amount from each with odd parity. Leave everything else alone. Choose the amount smaller than the least of the sixteen probabilities.

Every table on at most three sites must sum over at least one free bit. The changes cancel in pairs. Yet the probability of even parity on the four notches has increased by eight times the amount added to one row. I checked both laws by enumerating the 4,096 writes and comparing all 298 marginals of orders one through three. The 2,041 allowed layouts remain exactly the same. The triples pick out the original law **by maximum entropy**. An observer given only the triples could still be wrong about a fourth-order question.

## A common axis can give independent results

The [first footnote of Chapter 3](../manuscripts/the-structure-of-relationships/research-edition/chapters/_04-3-two-spins-and-the-same-subtraction.qmd) promises perfectly related results whenever the two spins use the same axis. The main text correctly gives agreement on X and Z and opposition on Y for its particular Bell pair. From equation (1), the mixed XY and YX expectations vanish. For the common axis halfway between X and Y,

$$
M=(X+Y)/\sqrt{2}, \qquad
\langle\Phi^+|M\otimes M|\Phi^+\rangle=(1+0+0-1)/2=0.
$$

Both local signs are fair. All four joint results have probability one quarter. I would restrict the sentence to the three axes used in the example.

## A strong ranking can miss individual outcomes

[Chapter 26](../manuscripts/the-structure-of-relationships/research-edition/chapters/_32-26-a-test-for-a-reduced-description.qmd) says that counting neighbors was enough to describe the outcomes. At spacing sixteen, with the center written, exactly six of the twenty three-neighbor arrangements retain the center reading. The other fourteen lose it. Even the best prediction from the count alone therefore misses six of the 64 words. I enumerated the two fitted rules in [Chapter 22](../manuscripts/the-structure-of-relationships/research-edition/chapters/_27-22-the-freedom-to-remain-oneself.qmd) and [Note L](../manuscripts/the-structure-of-relationships/research-edition/chapters/_56-note-l-two-hierarchies-physical-limits-and-the-spot-s-slow.qmd) and they agree on all 64. Count plus imbalance, or a threshold on a score that includes pairs, gets the descriptive fit. The simpler count performs well as a ranking.

## Equal activity leaves work open

[Chapter 32](../manuscripts/the-structure-of-relationships/research-edition/chapters/_40-32-whose-history-is-it.qmd) says replay “cost the same work.” The control in [Chapter 19](../manuscripts/the-structure-of-relationships/research-edition/chapters/_24-19-can-an-object-use-its-own-information.qmd) matches switching activity on average. [Note L](../manuscripts/the-structure-of-relationships/research-edition/chapters/_56-note-l-two-hierarchies-physical-limits-and-the-spot-s-slow.qmd) explicitly says the trial supplied no work or heat data. I would say the controller switched just as often on average. The causal comparison survives that change intact.

---

These checks accompany [Who saw the fleck?](2026-12-11-who-saw-the-fleck.md). I checked the stated models and formulas for the ring and crowding registers. These checks leave the underlying field simulations unverified.
