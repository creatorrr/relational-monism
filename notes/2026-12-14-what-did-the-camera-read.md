---
title: "What did the camera read when the port was dark?"
date: "2026-12-14"
status: open
tags: [reading, evidence, memory]
---

# What did the camera read when the port was dark?

**A camera can receive light from the very part in question and still miss the difference between its two positions in that light.** Give the camera a second optical path. What the two paths accomplish together on a dark trial is a harder question.

This is the [untouched pin][pin] with a longer history. A bare plate left dark could have faced an empty fixture. Begin earlier, when the source was shining.

## Which claim and whose answer?

Use one laboratory clock. Each name below carries its stated interval through the remaining comparisons unless a change is specified. The base case is a deterministic optical model with a working port, clear paths, faithful sampling and no stray light.

- **Technician $T$, $[0,7]$.** At the fixture, $T$ remembers the installation and the setting commanded at 5. At 7 the technician can report those acts. The camera has yet to finish.
- **Camera $C$, $[0,11]$.** From reset through its decision at 11, the camera has the clock, optics, stores and circuit below. It receives no setting command.
- **Inspector $R$, $[12,14]$.** At 12 the inspector receives the tested rule and the admitted faults from a calibration record held over $[0,14]$. At 13 the inspector sees only the trial report. Both records survive to 14. The inspector can apply the rule and withhold if any compatible history defeats the proposed conclusion. There is no private exchange with $T$.

Let $Q$ mean that a working source was present and its main port was dark during $[6,7]$. Let $H$ add that **this same source** lit during $[1,2]$ and remained installed through 7. A different dark source installed at 5 could satisfy $Q$ and fail $H$. Neither claim specifies when the light went out in the intervening gap.

We can also ask whether the detector received a late pulse, whether the circuit made a comparison and whether the inspector can establish $H$. Keep all three separate from the question of a reading by $C$.

## The two exposures

| Participants and interval | Encounters and memories |
|---|---|
| Technician and isolated controls $[0,7]$, fixture $[0,7]$, source and vane $[1,7]$ when present throughout | Load by 1. Open the port for the first emission $[1,2]$. Set the vane at 5 and hold it for $[6,7]$. Open emits, closed emits nothing. An empty fixture emits nothing. For the replacement comparison, the first source occupies the fixture over $[1,5]$ and its successor over $[5,7]$. |
| Seal and latch $[1,7]$, transmitter $[7,9]$ | Seal after loading and before the first emission. Any later opening sets the latch through 7. Every removal or replacement requires opening. After the last check at 7 the transmitter sends a positive code for either state, delivered at 9. |
| Main path $[1,9]$, possible light pulses $[1,4]$ and $[6,9]$ | Each ray takes two ticks from port to detector. The two arrival windows are $[3,4]$ and $[8,9]$. |
| Clock and shutter $[0,10]$, monitor $[3,10]$ | The schedule held since reset opens the shutter for both arrival windows. The monitor records whether both openings and closings occurred as scheduled. |
| Detector $[0,9]$, sampler $[3,9]$ | Start unexcited. After the last possible arrival at 4 copy the detector bit. Reset the detector at 5. After the last possible arrival at 9 copy the new bit. A completed sample writes a zero even if the detector received nothing. |
| Four stores $[0,11]$ | Start blank, distinct from either bit. Keep the first hit $p$ from 4, the second hit $z$ and intact seal $k$ from 9, and the shutter check $v$ from 10. All survive through the decision. |
| Circuit $[10,11]$, display $[11,13]$ | After the final write, check $p=k=v=1$ and a completed second sample. Withhold on any failure. Otherwise report DARK for $z=0$ and LIT for $z=1$. Reset the display before writing at 11. It retains the report until inspection. A disabled circuit leaves a distinct no-report state. |

On the trial at issue the first flash arrives and the port is then closed. Nothing arrives along the main path in the second window. The circuit compares $(p,z,k,v)=(1,0,1,1)$ and gives DARK. An unexcited detector, a stored zero, an unwritten blank and a withheld answer have different histories.

Allow the following four changes, each on a fresh trial with the same schedule. In the removal case the source occupies the fixture only over $[1,5]$. The failed shutter is detected.

| Trial | $p$ | $z$ | $k$ | $v$ | Report |
|---|---|---|---|---|---|
| First flash, then dark | 1 | 0 | 1 | 1 | DARK |
| Empty throughout $[1,7]$ | 0 | 0 | 1 | 1 | WITHHOLD |
| Continued light | 1 | 1 | 1 | 1 | LIT |
| Remove the source at 5 | 1 | 0 | 0 | 1 | WITHHOLD |
| Continued light behind a shut shutter $[8,9]$ | 1 | 0 | 1 | 0 | WITHHOLD |

Each rival falsifies $H$ while changing just one bit. Every proper subset of these four raw records leaves at least one rival to the actual history. One displayed answer after the comparison suffices. This is a result about those particular records and rivals. It gives no universal lower bound of four bits.

## Where does the first flash count?

Keep all other intervals and the question at 14 fixed. Give $R$ the design of each variant at 12.

- **Begin at 5.** The segment $C_{[5,11]}$ inherits $p$ and the first window check. The flash at $[3,4]$ falls outside this segment. Exactly the same comparison runs.
- **Erase at 6.** An eraser $[5,6]$ clears $p$ to blank. The first flash still arrived on the live trial. The circuit withholds.
- **Substitute at 6.** An earlier trial uses this same schedule shifted back 14 ticks. Its first flash arrives over $[-11,-10]$. An archive $[-10,6]$ retains that hit. A switch $[5,6]$ copies it over $p$. An empty fixture can now give DARK.
- **Prevent removal.** A mount $[0,7]$ locks after loading at 1 and cannot open through 7. Remove the seal, transmitter and $k$ store, and omit that check from the rule. The first hit and the physical constraint can exclude an empty fixture at the second exposure. The camera receives no new evidence of continuity from the mount.

In the last variant a physical constraint does work a record did in the original apparatus. Giving the inspector extra grounds about the mount at 12 would change only the inspector's evidence. And in either arrangement a shutter opening leaves the transmission of light along the rest of the path untested.

## Can the camera see the part while it is dark?

Equip the camera $C^+_{[0,11]}$ with an illuminator $[4,5]$ and an isolated auxiliary path $[4,9]$. The pulse travels out over $[4,7]$, strikes the vane itself during $[6,7]$, and returns over $[6,9]$. The receiver and sampler $[8,9]$ write a mark or an explicit no-return symbol at 9 into a fifth store $u_{[0,11]}$, initially blank and retained to 11. An empty fixture gives no return.

The auxiliary view resolves one patch on the vane. A closed vane presents a circle. An open vane presents a circle in build P and a stripe in build D. Both views have the same distance, angle and brightness. Neither position obscures the auxiliary path. The camera has no other view of the markings. The inspector receives the fitted build with the calibrated rule at 12 unless that label is expressly withheld.

Use the original checks. Additionally require a return. A main hit with either mark gives LIT. No hit with a circle gives DARK. In every other case the circuit withholds. There is no build label in the circuit.

Assume a working source installed throughout, all three checks passed and both samples complete. Now allow a possible screen on the main path during $[6,9]$. It leaves the other path clear.

| Vane $[6,7]$ | Main path $[6,9]$ | $z$ at 9 | P, return and report | D, return and report |
|---|---|---|---|---|
| Closed | Clear or blocked | 0 | Circle, DARK | Circle, DARK |
| Open | Clear | 1 | Circle, LIT | Stripe, LIT |
| Open | Blocked | 0 | Circle, DARK | Stripe, WITHHOLD |

On the actual closed trial, every scheduled camera record is the same in P and D. Over the two emission windows the marking facing the auxiliary axis went from circle to circle in P and from stripe to circle in D. The auxiliary pulse never sampled the first position. A difference in that relational history survives in none of the camera's trial records.

**What can $R$ conclude at 14?** With the main path guaranteed clear, DARK settles $H$ in both builds. Admitting the screen leaves an open port possible in P. In D a circle still establishes the closed position. Getting from that position to darkness relies on the working port. If a false circle could also be supplied over $[8,9]$ by a substitute mark, the blocked open case could defeat this conclusion in D too. A reader lacking the build record at 12 must allow both builds.

## Two comparisons for one response

For a specified response $s$ and actual history $h_*$, let $h'$ be a matched source alternative and $h_c$ a run with a specified physical link interrupted at the actual setting. On a deterministic bench we can ask for

$$
\left(\mathbf 1[s(h_*)\ne s(h')],\ \mathbf 1[s(h_*)\ne s(h_c)]\right).
$$

The first comparison changes what is presented. The second changes the route. The model supplies both comparisons. $R$ has no direct access to the stores. In the pin rows use the [press schedule][stroke], with the opposing pin initially recessed. In the camera rows the actual port is closed and both paths are clear before any intervention.

| Response | Matched change | Interruption | Pair |
|---|---|---|---|
| $B_2$ extension at 3, idle drive | Project partner | Remove partner at preparation | $(0,0)$ |
| $B_2$ extension at 3, full stroke | Project partner | Remove partner at preparation | $(1,0)$ |
| Main sample $z$ at 9 | Open port | Block main path $[6,9]$ | $(1,0)$ |
| P's return $u$ at 9 | Open vane | Disable illuminator $[4,5]$ | $(0,1)$ |
| D's return $u$ at 9 | Open vane | Disable illuminator $[4,5]$ | $(1,1)$ |

The pair belongs to the response, window and two interventions. A double zero only reports agreement on these tests. A live route can be redundant at the output. A reversible relabeling preserves both comparisons. Merging marks can remove a difference. For a noisy device the response laws can differ even when two trials leave the same mark. Pairing individual outcomes across unrealized trials then takes a further premise.

In P the return bears on occupancy and enables the report. It is blind to position. Disable the illuminator and the circuit withholds on both clear settings. Instead let a switch $[8,9]$ write a circle into $u$ on every run. Both builds still separate the two clear settings. The blocked open case shows what D has lost. The [replay test][replay] pursues this difference between using a record and needing it for discrimination.

## The open choice

During $[10,11]$ a comparison of records actually occurs. On the dark trial no light travels from the main port to the detector during $[6,9]$. Should we credit the whole camera with reading that the port was dark during $[6,7]$?

One proposal credits a completed comparison that uses evidence of a present source and a valid opportunity for a signal. This would include the four-store camera on the clear bench. A stricter proposal requires a signal on this trial that would itself differ under the specified change. D supplies that for vane position. P supplies it for occupancy. A view that credits P because it met the very part at issue must explain why that encounter counts for a distinction the return misses.

Any answer should also handle the [blank register on the first pass][gate] and the [healthy meter at zero][zero]. A statement about how well a pair of preparations can be distinguished leaves the individual silent trial open. The [readership principle][principle] concerns warrant for existence. The inspector can have a physical route to relevant evidence even where a proposed signal from the target never arrived.

[pin]: 2026-12-14-when-has-a-relationship-been-read.md
[stroke]: 2026-12-14-when-has-a-relationship-been-read.md#a-stroke-without-contact-between-tips
[replay]: 2026-12-14-what-can-a-comparison-establish.md#what-replay-cannot-establish
[gate]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_50-note-f-the-exact-history-identity-and-the-limit-of-self-re.qmd#reversible-register
[zero]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_41-33-the-narrator-is-one-of-the-readers.qmd
[principle]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_58-glossary.qmd#g-readership-principle
