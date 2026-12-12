---
title: "Recovering the clocks behind the reported percentages"
date: "2026-12-11"
status: resolved
tags: [reading, evidence, memory]
---

# Recovering the clocks behind the reported percentages

*After reading the chapter review and the older material in the feedback collection.*

Several settings missing from [Chapters 9](../manuscripts/the-structure-of-relationships/research-edition/chapters/_12-9-an-empty-memory-is-still-a-memory.qmd), [11](../manuscripts/the-structure-of-relationships/research-edition/chapters/_14-11-when-two-fading-memories-remember-something-together.qmd) and [19](../manuscripts/the-structure-of-relationships/research-edition/chapters/_24-19-can-an-object-use-its-own-information.qmd) can be recovered. An earlier draft excerpted in *Explain Universal Entanglement*, PDF pages 41 and 43, gives enough information to calculate the percentages. The results agree with the frozen text to its printed precision. The most useful editorial repair would be to mention **one extra clock** between the 87% and 53% examples.

## What changes between the two trials

In the first trial the wired triples are {1, 2, 4} and {3, 5, 6}. Each pair within either triple has a clock of rate 1 that flips both signs. Each site also has its own independent clock of rate 0.01. The parity of a complete triple thus reverses at rate 0.03. No pair clock can change it. The old preparation group, sites 1, 2 and 3, has four fast clocks crossing its boundary. Its parity reverses at rate 4.03.

In the second trial the two displayed signs are the **two triple parities**. Add a new clock at rate 0.25 that flips sites 4 and 3 together. That reverses both displayed signs and leaves their agreement intact. For a fair sign reversed at total Poisson rate $r$, the recovery probability at time five is $(1+e^{-10r})/2$.

| What is read | Rate | Probability of correct recovery |
| --- | ---: | ---: |
| Old preparation group | 4.03 | 50% to the precision shown |
| Wired triple before the extra clock | 0.03 | 87.04% |
| One wired triple after the extra clock | 0.28 | 53.04% |
| Agreement of the two triples | 0.06 | 77.44% |

The 53% would be puzzling if “individual starting signs” meant individual spins. Each spin already has two fast clocks.

## The controller can be checked without sampling

Page 41 gives a fair external switch with exponential waiting times of mean one, instantaneous lossless changes of encoding and a read at time five. The sign correlation decays at rates 0.06 and 0.56 for single-group storage with the switch off and on. Agreement decays at rate 0.12 in either setting.

Let $G$ have rows $(-1,1)$ and $(1,-1)$. For replay use two independent switches, with generator $G\otimes I+I\otimes G$, ordered by actual setting first, recorded setting second. If $Q$ is the appropriate generator and $r$ lists the decay rates, the vector of expected surviving correlations given each starting state obeys $a'=(Q-\operatorname{diag}r)a$ with $a(0)=\mathbf1$. If the mean of its entries at time five is $m$, the recovery probability is $(1+m)/2$.

| Policy | Decay rates in state order | Calculated | Printed |
| --- | --- | ---: | ---: |
| Single group | 0.06, 0.56 | 62.193% | 62.2% |
| Agreement | 0.12, 0.12 | 77.441% | 77.4% |
| Live | 0.06, 0.12 | 81.946% | 81.9% |
| Replay | 0.06, 0.12, 0.56, 0.12 | 68.266% | 68.3% |

I checked this a second way by including the stored sign in the Markov chain and flipping it at half the decay rate. Both methods agree within $10^{-12}$. For this explicit model the information lower bound in [Note L](../manuscripts/the-structure-of-relationships/research-edition/chapters/_56-note-l-two-hierarchies-physical-limits-and-the-spot-s-slow.qmd) is 0.06902 bits using the unrounded probabilities. The book’s 0.0682 is correct for the rounded inputs it specifies. Use the unrounded probabilities before rounding the derived quantities, particularly in a column labeled “at least.” For replay $2p-1$ is about 0.36533, a little below the printed 0.366.

The earlier draft provides a model with the right numbers. I would identify the table as a model calculation if that is how it was made. If the numbers came from sampled trials, their count and uncertainty still matter.

## A partial check on the magnet

Pages 43–44 also give a candidate protocol for [Chapter 14](../manuscripts/the-structure-of-relationships/research-edition/chapters/_18-14-where-is-the-memory-really.qmd). Use a periodic four-by-four Ising square with unit coupling, zero field and temperature 2. Choose a site uniformly with replacement each attempt. If its four neighbors sum to $h$, reset it to plus with probability $1/(1+e^{-h})$. A sweep is sixteen attempts.

Starting with all spins up, I computed the distribution in two ways. One implementation groups configurations into 805 classes under translations and square symmetries. The other follows all 65,536 configurations separately. The two agree to eight decimal places at the crossings. Start the parity clock at sweep 20 and the majority clock at 24. For parity use the covariance of the initial and later sign divided by the initial variance. For majority use their mean product, with an independent fair tie at the start and zero for a later tie. To compute either curve, weight the starting distribution by its initial sign, centered and scaled for parity, evolve those signed weights by the same transition rule and sum against the later sign.

Interpolating the first crossing of $1/e$ gives **0.504 sweeps for parity** when sampled every attempt and **255.93 for majority** when sampled once a sweep. The book reports estimates of 0.60 and about 274. I recover the separation of time scales. I cannot reproduce the particular estimates from this information alone. Sampling intervals matter. Observing parity only once a sweep moves its interpolated crossing to 0.802. The original sample sizes, measurement times and uncertainty for the small magnet would help here. I did not repeat the 144-spin trial or the cut-block experiment.

---

The page references identify extracts from earlier work in the local PDF, including “A record of the switch and a change of encoding,” “Which clocks can erase a parity?” and “Two signs in one magnet.” This is a reconstruction, separate from the [independent reading](2026-12-11-who-saw-the-fleck.md) and the [postscript on who maintains whom](2026-12-11-who-keeps-whom-reading.md).
