---
title: "What can a comparison establish about its inputs?"
date: "2026-12-14"
status: resolved
tags: [reading, evidence, memory]
---

# What can a comparison establish about its inputs?

**Two accounts, each compatible with either camera build, can together identify both the build and a fault.** Even a complete table of how the camera responds to substituted records can leave open which record the circuit consulted on a particular trial.

These are two results about the [camera with two exposures][camera]. We keep its full schedule and memory histories, changing the participants’ access explicitly below. Both results concern what the evidence warrants under stated conditions. The [question of an individual reading][question] remains open.

## When the technician and inspector meet

The technician $T$ sets a vane at 5. The question concerns the open or closed position during $[6,7]$. In the model a working open port emits and a closed one does not. The camera $C^+$ over $[0,11]$ samples the main path and a reflection from the vane over $[8,9]$. The circuit $[10,11]$ compares the stored records. The inspector $R$ receives the calibrated rule at 12 and sees the report at 13 on the display $[11,13]$. The technician left at 7. Neither person can consult the other's private record before the meeting.

Extend $T$ to $[0,18]$ and $R$ to $[12,18]$. A work order $[0,14]$ carries the fixture and run labels, copied by $T$ at 1 and by $R$ at 12. The labels identify a trial without identifying the build. Both participants know the clock convention and can use the [response table][table] once it reaches them.

| Interval | What reaches each reader |
|---|---|
| $[7,15]$ for $T$, $[14,15]$ for $R$ | Each retains the trial label and the evidence already obtained. $T$ remembers the installation and command. $R$ retains the calibration and report. |
| $[15,16]$ | Outside the laboratory each writes a separate account from memory before seeing the other's. |
| $[16,17]$ | They exchange copies, including the rule and labels. Assume faithful memory and copying. No apparatus is available. |
| $[17,18]$ | Each checks the pairing and compares the accounts with the rule. Each answers at 18. |

On the closed trial, “I commanded closed” and “I saw DARK” agree under the working design. This relationship already held when the two memories were in separate rooms. During $[17,18]$ each participant actually compares them. I would credit both with reading the agreement. Agreement is also what a display stuck on DARK would give on that trial.

Which build was installed? P presents a circle in both positions. D presents a stripe when open and a circle when closed. Both produce the same camera records on the closed trial. If light from the open face reached $T$ along a separate line of sight during $[1,2]$ and the sighting was remembered through 18, that evidence can now reach $R$. If the calibration at 12 named the fitted build, $R$ can tell $T$. With both records they can check one against the other. If neither has that information, the two accounts of the closed trial still leave both builds possible.

## A disagreement that identifies the apparatus

Take a different pair of accounts. $T$ remembers OPEN. $R$ saw DARK. Neither has a record of the build or of the markings. Assume one working source throughout, faithful execution of either command, all checks passed, and at most one fault, a screen that could block the main path during $[6,9]$. The auxiliary path, sampler and display work. Neither reader has a view of the screen.

There are eight histories at this resolution. Count clear and blocked paths separately even on closed trials.

| Evidence | Histories left | Possible builds |
|---|---:|---|
| OPEN | 4 | P and D |
| DARK | 5 | P and D |
| OPEN and DARK from this trial | 1 | P |

DARK includes the four closed histories and one open history. An open vane behind a screen returns a circle in P and a stripe in D. The circuit gives DARK in P and WITHHOLD in D. The only survivor is **P with an open, emitting port and a blocked main path**. Pooling the records allows both readers to establish at 18 that the output port was lit despite the report.

Let $F_T$ and $F_R$ be the histories compatible with each account under the common assumptions available at 18. Let $\pi$ keep only the build. Apply [Note M’s compatible extensions][extensions] before dropping details.

$$
\pi(F_T\cap F_R)=\{\mathrm P\}
\quad\subsetneq\quad
\pi(F_T)\cap\pi(F_R)=\{\mathrm P,\mathrm D\}.
$$

A guaranteed clear path would make the intersection empty. At least one premise would have to fail. A possible missed hit at the main detector during $[8,9]$ would take away the unique diagnosis of a screen. A vane stuck closed after the command at 5 would admit D as well.

**Now remove the evidence for pairing.** Run two copies of D with the same schedule and two clear paths. The technician reports OPEN from the first fixture and the inspector reports DARK from the second. Their clocks agree and both accounts are accurate. Treating them as one trial would uniquely identify a build and an obstruction that occurred in neither. Allowing both assignments of records to fixtures keeps the true history available.

## What replay cannot establish

Return to the original spans, $T$ over $[0,7]$ and $R$ over $[12,14]$. Give $R$ a tested table of reports at 12 and the actual report at 13, retaining both through 14. Can $R$ establish at 14 which stores the circuit consulted on this run? The table covers every combination of the four bits and three possible auxiliary symbols. It includes no wiring diagram, access log or timing within the circuit.

The five stores $[0,11]$ hold first hit $p$, second hit $z$, intact seal $k$, valid shutters $v$ and return $u$. A test fixture $[0,11]$ has isolated switches between these stores and the circuit. A prepared bank $[0,11]$ supplies matched input levels and timing. The controls choose any substitutions by 9. At 10, after the last store write and before the first circuit test, the switches present the selected tuple and hold it through 11. On the original run they pass all five live values. These tests vary the inputs to the circuit. Some tuples could never arise from the optics alone.

Consider a fixture empty throughout $[1,7]$ with the seal intact and both shutters working. Compare it with the installed dark trial. Both give $z=0$ and $k=v=1$. Only the first hit and the return differ.

| Inputs taken from the dark trial | $p$ | $u$ | Report at 11 |
|---|---|---|---|
| Neither | 0 | No return | WITHHOLD |
| First hit alone | 1 | No return | WITHHOLD |
| Return alone | 0 | Circle | WITHHOLD |
| Both | 1 | Circle | DARK |

The pair $\{p,u\}$ is the only minimal set of substitutions from this alternative that changes the report. Now build two circuits.

- **Start with the pilot.** Sample $p$ over $[10,10.5]$. If it is zero, leave the $u$ port disconnected. Otherwise sample $u$ over $[10.5,11]$.
- **Start with the return.** Sample $u$ over $[10,10.5]$. If there was no return, leave the $p$ port disconnected. Otherwise sample $p$ over $[10.5,11]$.

Each keeps the first result until 11. Both sample $z,k,v$ in parallel during $[10,11]$ and issue the report at the same tick. If either of the first two checks fails, both withhold. When both checks pass, both apply the same rule to the same inputs. That covers all $2^4\cdot3=48$ complete tuples and hence all replays confined to these ports.

On the empty run the first circuit sampled only $p$ of the two, the second only $u$. **The sole minimal pair that changes the answer includes an input the circuit skipped.** Even complete knowledge of what would happen at these ports leaves the access history open. A log of the port enables during $[10,11]$ retained for inspection at 13 could distinguish the circuits.

This limits an inference from [Chapter 19’s matched replay][use]. We can establish which changes to records would change a specified response. Identifying the physical sequence that led to this particular response requires further grounds.

## Which change counts?

Keep the same apparatus and deadlines. Use D with clear paths and successful checks. Replay selected values of $z$ and $u$ from the opposite setting.

| Starting report | Replace $z$ only | Replace $u$ only | Replace both |
|---|---|---|---|
| DARK | LIT | WITHHOLD | LIT |
| LIT | WITHHOLD | LIT | DARK |

Changing an answer and reproducing a particular rival answer are different tests. The direction of substitution matters too.

Finally let the return switch choose a circle or stripe fairly at 9, independently on every trial. Open still gives LIT every time. Closed now gives DARK or WITHHOLD with equal chances. The intervention changes the report law. An inspector retaining the full report still distinguishes the settings perfectly by asking whether it was LIT. Keeping only the answer to “was it DARK?” reduces total variation distance from one to a half.

An input can thus affect what the circuit does while another route suffices for perfect discrimination. Which record reached a port, which port was sampled, what affected the report and what an inspector needed to recover a distinction each require their own evidence.

## Reproducing the two checks

In this Python calculation the bits are ordered $(p,z,k,v)$. Each circuit returns the report and a log of which of the two selectable ports it consulted. The log is available to the person running the calculation. The inspector in the experiment sees only the report.

```python
from itertools import product


def compare(bits, mark, order):
    p, z, k, v = bits
    stores = {"p": p, "u": mark}
    seen = {}
    for port in order:
        seen[port] = stores[port]
        if seen[port] in (0, "no return"):
            return "WITHHOLD", tuple(seen)
    if not (k and v):
        return "WITHHOLD", tuple(seen)
    if z:
        return "LIT", tuple(seen)
    return ("DARK" if seen["u"] == "circle" else "WITHHOLD"), tuple(seen)


marks = ("circle", "stripe", "no return")
for bits, mark in product(product((0, 1), repeat=4), marks):
    assert compare(bits, mark, "pu")[0] == compare(bits, mark, "up")[0]

empty = (0, 0, 1, 1)
assert compare(empty, "no return", "pu") == ("WITHHOLD", ("p",))
assert compare(empty, "no return", "up") == ("WITHHOLD", ("u",))

histories = set(product("PD", (False, True), (False, True)))
command_open = set()
report_dark = set()
for h in histories:
    build, opened, blocked = h
    bits = (1, int(opened and not blocked), 1, 1)
    mark = "stripe" if opened and build == "D" else "circle"
    if opened:
        command_open.add(h)
    if compare(bits, mark, "pu")[0] == "DARK":
        report_dark.add(h)

assert (len(command_open), len(report_dark)) == (4, 5)
assert command_open & report_dark == {("P", True, True)}
```

[camera]: 2026-12-14-what-did-the-camera-read.md#the-two-exposures
[question]: 2026-12-14-when-has-a-relationship-been-read.md
[table]: 2026-12-14-what-did-the-camera-read.md#can-the-camera-see-the-part-while-it-is-dark
[extensions]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_57-note-m-what-the-spring-possesses-and-what-the-gauge-establ.qmd#spring-extensions
[use]: ../manuscripts/the-structure-of-relationships/research-edition/chapters/_24-19-can-an-object-use-its-own-information.qmd#ch-use
