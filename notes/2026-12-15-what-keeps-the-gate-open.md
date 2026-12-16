---
title: "What keeps the gate open?"
date: "2026-12-15"
status: open
tags: [parts, evidence, causation]
---

# What keeps the gate open?

**A wire and a local jumper can give exactly the same table of allowed settings.** Interrupt the wire and the gate can distinguish the two installations. On the very same interrupted trials the inspector's pin can fail to distinguish them. This separates the site of a constraint, its physical support, the response to a change and the evidence left for a reader.

## The bench

Use the [press][press] without a failure actuator unless explicitly fitted. The inspector $R$ over $[0,4]$ asks at 4 whether a stroke ran opposite a recessed partner. At 0 she has the clock, trial ID, calibration and grounds that the specified build and controls persist through 3. At 1 she sees the starting row of B by reflected light. She retains it with those grounds. At 4 she sees only the final extension of B's second pin, again by reflected light. She can compare these records but has no view of the gate, A or the stroke.

The operator over $[0,1]$ sets A under a cover and leaves only B's second pin out. The press $O$, including boards, pins, cover, gate, guides, stop and drive, spans $[0,4]$. Set $a=1$ for a projecting partner and $a=0$ for a recess. The controller $K$ and connection $J$, where fitted, span $[0,3]$. Their signal settles by 1 and is held through the stroke window $[1,3]$. The gate has no memory. Let $u_K$ be the outgoing command and $u_P$ the signal at the press input. A disconnected, unclamped input defaults to zero.

Write $g$ for permission, $d$ for availability of the drive, $s$ for a completed stroke in this ideal mechanism and $y$ for the retained extension at 4. The drive is reliable here, $d=1$. A projecting partner retracts the free pin on a completed stroke. The boards separate over $[3,4]$.

$$
s=gd,\qquad y=1-sa.
$$

The candidate reading at the pin concerns its extension relative to board B and its contact load over $[1,3]$. At a recess the pin has no tip contact and stays out. The tip can still travel relative to A with the board. Release removes that geometric difference. None of the following inferences settles the [question of a reading on a silent trial][silent].

## Three ways to restrict a table

1. **Selection.** An operator can choose $u_P=0$ or $1$, and $g=u_P$. At 4 the inspector considers only rows with $g=1$. That calculation does nothing to exclude a disabled trial on the bench. A reliable same-trial gate record could warrant the selection. This inspector lacks one.
2. **Lock.** A lock fitted to the gate over $[0,4]$ enforces $g=u_P\lor\ell$ with $\ell=1$. Either input is possible. The gate stays enabled.
3. **External controller.** An unlocked gate obeys $g=u_P$. The controller fixes $u_K=1$ and the live connection imposes $u_P=u_K$. The input is fixed by the assembly.

For the third build, joining the separate component constraints entails $g=1$. Considering the unlocked press with its input free admits $g=0$. Write $\mathsf B_O^{\mathrm{open}}$ for the press with its port free and $\mathsf B_{O\mid U}=r_{UO}(\mathsf B_U)$ for its permitted histories in the assembly $U$. The latter can be a proper subset of the former. The gate is where the value is realized. Its being fixed depends here on the controller, connection and gate law together. Moving the boundary changes which support is internal. A lock and controller together could provide redundant support.

The selected rows of the first build coincide with the third build's rows on $(u_P,a,g,y)$. The warrant for using them differs. A [failure actuator][failure] gives a fourth mechanism. Disabled strokes remain possible, but a separate actuator retracts B on every disabled run. Then an out pin also certifies a live recess. A fixed gate and an extra actuator can support the same conclusion for different reasons.

## Which routes can the pin distinguish?

Compare three installations under the schedule above. The inspector knows the design, including the alternative settings of a switchable controller, but cannot see its current command. Place the C2 jumper inside $O$. Removing the remote connection then leaves the press input clamped. Moving the boundary inside the jumper would put that restriction in the surroundings. Take the actual command to be 1.

| Installation | Upstream and local support | Possible intact gate values | Does out certify a live recess? |
| --- | --- | --- | --- |
| C1 | Fixed controller, live wire | 1 | Yes |
| C2 | Fixed controller, dummy wire, local input clamped to 1 | 1 | Yes |
| C′ | Switchable controller, live wire | 0, 1 | No |

C1 and C2 have the same intact table even on $(u_K,u_P,a,g,y)$. At $u_K=1$, imposing $u_P=u_K$ or independently imposing $u_P=1$ has the same solutions. A description retaining carrier variables or the component laws can distinguish the routes. C1 and C′ instead have the same open press and actual boundary drive. The unused setting of the distant switch changes which histories fit the assembly and the inspector's evidence. It need not alter the local motion on this occasion.

For a diagnostic run, give $R$ the two candidate designs C1 and C2 without the build label. The operator sets an installed series switch on $J$ during $[0,1]$. It remains in place through 3. At 1 reflected light gives $R$ the switch setting. She retains that observation until 4. Her calibration guarantees that the switch interrupts only the remote line, that its setting persists and that the drive stays available. Her sighting at 1 alone cannot certify any of these conditions. The columns below are separate runs of the same duration.

| Final extension | C1 intact | C1 interrupted | C2 intact | C2 interrupted |
| --- | --- | --- | --- | --- |
| Recess | Out | Out | Out | Out |
| Projection | In | Out | In | In |

The two finite differences are $\Delta_a y=-s$ and $\Delta_s y=-a$. A recessed partner hides the effect of the interruption at the pin even though the gate and travel differ. This is a reason to specify **where** the effect of a cut is sought.

Among just C1 and C2, on the interrupted run with $a$ hidden, **in** settles C2 and projection together. **Out** leaves C1 with either setting and C2 with a recess. For a two-sided diagnostic let the cover be transparent during preparation. At 1 the inspector sees the locked projection by reflected light and keeps that record with the trial ID until 4. Applying the result to another trial would also require evidence of continuity of the build between trials.

### When was the wire needed?

The first interruption test cannot validate the assumption that the gate has no memory. A latch that takes the input at 1 and holds it through 3 would give exactly the C1 rows. A live wire backed up by a local lock would give the C2 rows. Both challenges concern the list of candidates.

For a further test inherit the diagnostic schedule twice, with local times $[0,4]$ and $[5,9]$ on one clock. Keep the same hardware and inspector over $[0,9]$. Her grounds now include continuity of the build, the reset between trials, two trial labels, and knowledge that neither interruption affects the power supply. The operator resets the press and switch in $[4,5]$, then repeats the preparation. On each run the inspector verifies projection at local time 1. Delay drive motion until local $[2,3]$. A possible latch samples at 1 and does not update again on that trial.

On the first run the operator opens the switch before 1. On the second the operator remains at the control through local time 1.5 and opens it during $[1.4,1.5]$, with time for the change to reach the gate before 2. On both runs the inspector sees the switch at local 1 and 1.5 and the pin at 4. She retains the labeled records and compares them at 9.

| Candidate support | Early interruption | Later interruption |
| --- | --- | --- |
| Continuous command needed at the stroke | Out | Out |
| Command stored at 1 | Out | In |
| Jumper, local lock or live wire backed by a lock | In | In |

The extra timing choice separates one possible memory from continuous dependence. It still does not tell the inspector whether a redundant live wire is present. If the switch could also disable the drive, an out pin opposite a known projection would establish a missed stroke while leaving its cause open.

## Resolving an interaction into a path

A separate optical experiment shows what is lost in eliminating the connection. The press is absent. Use laboratory times in units with flight time one. An emitter $K$ over $[0,2]$ is enabled or disabled by an operator present during $[0,1]$. A detector and its latch $D$ over $[0,4]$ are initially blank. The path $J$ over $[0,3]$ is initially dark. In the live version a pulse emitted by $K$ over $[1,1+\delta]$, $0<\delta<1$, reaches $D$ over $[2,2+\delta]$. In the substitute version an ideal absorber and independent timed emitter are present over $[0,3]$, at one quarter and three quarters of the path respectively. The absorber intercepts the enabled pulse during $[1.25,1.25+\delta]$. The substitute emits during $[1.75,1.75+\delta]$ regardless of the command to $K$. It reproduces the live version's enabled incident field at $D$ over the same reception window. Assume no reflections or other signals at the retained resolution.

On an enabled trial the pulse at the midpoint during $[1.5,1.5+\delta]$ is present only in the live version. No detector is installed there. The two latches retain the same positive result from reception to readout.

Here $R$ over $[0,4]$ retains the trial ID, clock and the two design descriptions from 0 and receives only the latch through an exterior display over $[3,4]$. On the enabled run the latch cannot tell her which emitter supplied the light. Heat in the absorber or energy spent by the substitute might be evidence elsewhere. No record of either reaches her by 4. On a diagnostic trial let her see the disable latch at $K$ by light arriving at 1. With that record retained, the command held fixed and the substitute schedule unchanged, absence of a pulse at $D$ identifies the live path and a pulse identifies the substitute under the two stated designs. If the timing budget also permits a triggered repeater, it could copy the dependence on $K$ on both trials. Establishing that dependence would still leave the route open.

At the ends one can describe a delayed response. Retaining the path gives emission, a field in transit and reception, with different local encounters. Eliminating the intermediate variables does not uniquely reconstruct them in reverse. In a region of the live path before arrival, the field can differ while the detector's state still agrees. This motivates treating the carrier as an organization in its own right when its internal relationships matter. It supplies no general criterion of reading by energy transfer and no argument for a last level of parts. A finite explanation can stop once the retained variables suffice for the stated comparison.

See [Note M on composition][ext], [Chapter 30 on embedding][embedding] and the [uniform field test][field]. The open question is which conditions on possible continuations to count in a part's own organization.

[press]: 2026-12-14-when-has-a-relationship-been-read.md#a-stroke-without-contact-between-tips
[silent]: 2026-12-14-when-has-a-relationship-been-read.md#what-remains-open
[failure]: 2026-12-14-when-has-a-relationship-been-read.md#a-wire-used-only-on-failed-trials
[ext]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#spring-extensions
[embedding]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_38-30-quality-is-organization.qmd#eq-organization
[field]: 2026-12-15-what-can-adjoin-a-field.md
