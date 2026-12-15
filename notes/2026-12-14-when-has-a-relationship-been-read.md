---
title: "When has a relationship been read?"
date: "2026-12-14"
status: open
tags: [reading, evidence, causation]
---

# When has a relationship been read?

**A relationship can hold between two parts before anything has compared them.** In the [meeting after the camera trial](2026-12-14-what-can-a-comparison-establish.md#when-the-technician-and-inspector-meet), the technician $[0,18]$ and inspector $[12,18]$ already hold compatible memories at 13 while in different rooms. When they compare their accounts over $[17,18]$, what has been added to the world?

Here is a proposal for [Q05][q05]. A reading may itself be a relationship among physical relationships. Specify a distinction in one organization, a response in a second, the encounter connecting them and the alternatives across which the distinction survives. Give each its extent in space and time.

The two organizations are separately considered. They can be parts of one machine and need no independent handles. Light can carry a distinction between distant sites. Where two parts press against one another, the same interaction can establish a load and register it in a bending catch. A second inspection of the catch is optional.

The [glossary][perspective] calls the structure of differences an organization can register its *perspective*. Readability is a capacity. What would count as exercising it on one occasion? The word *through* in “through an encounter” bears much of the weight. Defining the encounter by the very dependence we are trying to explain would decide the following case in advance.

## A stroke without contact between tips

Use the boards of [Chapter 23][press]. A 1 means out. Consider the press, boards, pins, catches, guides, drive and stop over $[0,4]$. The operator $[0,1]$ sets A under a cover, locks it, prepares B in view and leaves. In the basic test the operator can change just the second pin on A before locking. B's pins slide freely. The drive brings the aligned boards together over $[1,3]$ until there is room for just one projecting pin at each place. The boards separate over $[3,4]$. B keeps its new extensions. Catch loads disappear.

An inspector $[0,4]$ knows the contact law and the two possible rows on A, 1010 and 1110. She copies the starting row of B at 1, then the gap and B's extensions at 3. She retains these observations and the trial labels through 4. Can she establish which A row was fitted? She has no view of A and no strain gauge. A different question concerns what the second pin on B registered during $[1,3]$.

Take A at 1010 and leave only the second pin on B out. The press closes fully. No two tips touch. Yet B's second pin now occupies the space a projecting partner would have required. Compare three fresh preparations of B.

| B at 1 | B at 3 with A at 1010 | B at 3 with A at 1110 | Tip contacts on 1010 |
|---|---|---|---|
| 0100 | 0100 | 0000 | None |
| 1111 | 0101 | 0001 | First and third |
| 1011 | 0001 | 0001 | First and third |

The [stroke law][law] is $b'_i=(1-a_i)b_i$. The inspector can answer in the first two rows. The last two give the same tip contacts on the actual stroke, yet only one of them tests slot two. Contacts elsewhere can supply evidence of common travel under the stated mechanics. They supply no force across the gap at slot two.

What if the operator could leave the second socket on A empty? In the first row the inspector can establish **clearance**. To establish that a pin was there and recessed she also needs grounds for occupancy. The same distinction returns in the [camera experiment][camera].

## Where would the comparison occur?

At 3 let $g=1$ mean that the frame reached the stop. With the stated geometry the claim that B's second tip occupies the disputed space is $g b'_2=1$. In the first trial this relationship comes to hold during the stroke. The drive brought the tip there. The model specifies no part that then responds jointly to stop arrival and pin extension.

Try fitting a sensor $[3,4]$. Delay release until 3.5. A local switch samples both conditions over $[3,3.5]$ and sets an initially blank latch to their conjunction. The inspector can see this bit at 4. The switch distinguishes the occupied space from an open frame with the tip out and from a closed frame with the tip in. It still misses the difference between an empty socket and a recessed partner.

There are now three claims to assess.

1. The closed geometry contains the distinction.
2. Some part of the press has compared the two conditions.
3. The press has read the earlier setting of A's second pin.

The added switch gives us a place and a time for the second claim. Moving the boundary of our description around both boards would already have included A's setting before the stroke. A proposed reading within that larger extent needs an account of which response bore the distinction.

## Reverse the question

Keep the schedule and give the inspector the locked A row at 1. Vary the preparation of B instead. In the contact model the peak load indicator of catch $i$ over $[1,3]$ is $c_i=a_i b_i$. The inspector can infer the loads from the preparations and a verified stroke even after the loads have died away.

- Fix $a_2=0$. The catch at two is unloaded for either value of $b_2$. This says what the catch can distinguish about B. Our first question varied A.
- Fix $a_3=1$. If $b_3=1$ the tips meet and the catch strains. If $b_3=0$ it stays unloaded. Across the two preparations the load distinguishes B's starting bit perfectly. On the unloaded trial we face the same question as on the untouched trial at slot two.

Now repeat the forward test with B initially 1111 and its second pin jammed out. Keep the drive command fixed. A projection at slot two stalls the frame before any free pin retracts. A recess permits closure. B's second **extension** is fixed throughout. Its **load** during the stroke and the **travel** observed at 3 separate the alternatives. With an idle drive all three responses agree across the two settings. Requiring successful closure in every comparison would remove the revealing case. [What the second pin contributes][parts] gives the resulting sets of sufficient records.

## A wire used only on failed trials

Return to the first row with both opposing pins installed. A gate $[1,3]$, set independently of A, enables the aligned stroke with probability $p$, where $0<p<1$. Otherwise it keeps the boards apart. The inspector $[0,4]$ still sees the preparation at 1 but now sees only the final extension of B's second pin at 4. She knows the deadline, calibration and wiring. She has no record of the gate.

Fit a second installation with a separate actuator $[1,3]$ that monitors the gate and pushes the pin in by 3 on every disabled trial. It has independent power and covers every admitted disabling mode. On live trials it leaves the pin alone. Assume it changes neither the position nor the load history at the pin on either live setting.

| Trial | Ordinary pin at 4 | Pin with failure line at 4 |
|---|---|---|
| Live, partner recessed | Out | Out |
| Live, partner projecting | In | In |
| Disabled, either setting | Out | In |

The probabilities of an out pin under recess and projection are $(1,1-p)$ in the first installation and $(p,0)$ in the second. The total variation distance between the two position laws is $p$ in each. Only in the second can the inspector conclude from **out** that the test ran and the partner was recessed. She cannot always tell whether the test ran when she sees **in**.

This gives a short argument by contradiction. Suppose the verdict about a reading by this pin is fixed entirely by its local history on the live recess and the paired live projection. Suppose also that exact certification of a live recess from the final extension is necessary and sufficient for that verdict. The first condition gives the same answer in both installations. The second gives different answers. At least one condition has to go.

The argument leaves room for a reading that supplies partial evidence. It also leaves room for a criterion that takes the disabled cases into account. A single admitted bypass that the extra actuator misses would defeat the exact inference.

## Does a needle at zero face the same question?

Use a separate clock. An inspector $[0,3]$ knows the calibration, sees the reset at 0 and copies a difference needle's position at 2, retaining it to 3. A sheet, two edge drives and the meter $[0,3]$ start at rest. The drives raise or lower each edge by one unit over $[0,1]$, hold it through 2, then release it. The inspector knows the pulse ran and the meter settled by 2. She has no view inside the housing. At the calibrated equilibrium the display is $2q=L-R$ for edge displacements $L,R$ and shaft displacement $q$. A zero settles equal motion. Either common direction fits.

Two ideal spring arrangements give the same external forces. In one, separate springs with stiffness $k$ pull on the shaft through levers. In the other, a differential drives one shaft spring and a second spring responds to the common motion of the edges alone. Their energies agree identically,

$$
\frac{k}{2}(q-L)^2+\frac{k}{2}(q+R)^2
=k\left(q-\frac{L-R}{2}\right)^2+k\left(\frac{L+R}{2}\right)^2.
$$

At $L=R=1$ and $q=0$ the first shaft bears two opposing pulls of magnitude $k$. The spring attached to the shaft in the second arrangement is relaxed. Even the three external force laws agree, by differentiation. An inspector who sees zero cannot tell which loads the shaft bore. In the second arrangement the spring remains attached. A claim of a literal gap would need more evidence.

A zero can even be an explicit command. Keep the meter schedule. A comparator $[1,2]$ senses the two held edges and drives a lamp $[0,3]$, initially dark. In one version only a tilt sends a pulse. In the other, equal motion sends a pulse to a catch within the lamp that holds it dark. The inspector copies the lamp at 2 after the command window and compares it with the known reset by 3. The displays agree on every input. On equal motion the catch in the second version briefly bears a load. The inspector would need additional evidence of the wiring or that transient to tell which encounter occurred.

## What remains open

I would keep four questions separate. What can be recovered **from** the specified response? What operations are available **to** the organization? Which of them ran? What reached the reader who must answer later? The [meeting and replay tests][meeting] show how far apart the answers can be.

A mere association supplies too little for a reading. Once a distinction physically registers, its being incidental seems no reason to discount it. The unsettled case is a completed test in which the channel that distinguishes the alternatives is silent on this occasion. Would we credit the bare tip, a working apparatus that combines the silence with its own checks, or only a further reader drawing a conclusion from those records? Any criterion should give reasons for its treatment of the unloaded catch as well.

The stronger inquiry in [Q03][q03] concerns which relationships belong to the physical organization in the first place. Calling a reading a relationship cannot make physical relationships depend for their existence on someone reading them.

[q05]: open-questions.md#q05-a-reading-on-this-occasion
[q03]: open-questions.md#q03-physical-relationships
[perspective]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_58-glossary.qmd#g-perspective
[press]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_29-23-a-reader-that-recovers.qmd#pin-boards
[law]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_54-note-j-reading-processes-response-geometry-and-horizons.qmd#pin-perspectives
[camera]: 2026-12-14-what-did-the-camera-read.md
[parts]: 2026-12-13-must-a-part-be-accessible.md#what-the-second-pin-contributes
[meeting]: 2026-12-14-what-can-a-comparison-establish.md
