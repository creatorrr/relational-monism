# Readers and their limits

These passages preserve the wording of an earlier 34-chapter edition. The links open the corresponding passages in the current manuscript. [Chapter 1 gives the current definition and three proposals.](../current_edition_source/content/EPUB/text/ch003.xhtml#definition-and-three-proposals)

## 12. Two different worlds that look the same

[Read this passage in context](../current_edition_source/content/EPUB/text/ch017.xhtml#reader-physical-budget).

Time alone can make the difference. Suppose the right action depends on whether a hundred cards carry an even or an odd number of minus signs, and the instrument can uncover only one card each second. One bit of memory may be plenty. What reaches that bit before the bell rings is another matter. [Chapter 27 gives the reader freedom to choose the cards and asks what that freedom buys.](../current_edition_source/content/EPUB/text/ch035.xhtml#reading-deadline)

## 13. Did the system forget, or did the reader?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch018.xhtml#thermal-readings-and-history).

We can ask a further question of the same two histories. Imagine hiding the history label in a long, isolated chain of spins. Give one reader a single spin and another the whole chain. Both have to guess which preparation we used. A common reversible evolution preserves the trace distance between the two whole-chain states. At one spin the two preparations may eventually give indistinguishable readings. That could mean both give “up” half the time. It could equally mean both give “up” every time.

Which result, if either, would tell us that the spin had *thermalised*? Suppose both preparations occupy the same narrow range of energy per spin and agree on the other relevant conserved quantities. Use the chain’s Hamiltonian to calculate the probability of “up” in an equilibrium ensemble with those constraints. At several specified late times, estimate the up frequency for *each preparation* on fresh trials. Compare each frequency with the thermal value. The two preparations can agree with each other every time and both miss it.

In many large, interacting systems the *eigenstate thermalisation hypothesis* offers a reason to expect agreement with equilibrium. For an observable such as a single spin reading, individual energy eigenstates in the same narrow energy window and symmetry sector can give nearly the same thermal average. As contributions from different energies lose their phase alignment, the observable can stay near that value for most late times. Whether this happens depends on the model and the observable. An integrable chain can conserve enough additional quantities to require a different equilibrium ensemble. [\[86\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-eth)

[The three-spin exchange](../current_edition_source/content/EPUB/text/ch012.xhtml#a-sum-the-exchange-preserves) gave us a useful check. The sum of squared Pauli moments stayed fixed while weight shifted between pairs and triples. The sum of the sizes of their connected terms changed. Neither sum tells us whether the late up frequency matches its equilibrium value.

## 14. Where is the memory, really?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch019.xhtml#source-order-and-redundant-readout).

How many windows can tell the story, and how many signs carry it at the source? These are two counts we can vary separately. In [the clock experiment](../current_edition_source/content/EPUB/text/ch013.xhtml#ch-empty-memory), the product of three signs survived each fast flip of a pair within the triple. With fair independent starting signs, any two left the original product completely open. Suppose we wire a device to read all three, then send its answer to a dozen lamps. Twelve visitors can now read the product from one lamp apiece. The kind of redundancy Zurek asks us to look for concerns those visitors’ access to the answer. Before any of the lamps could tell a visitor the sign, the first device had to bring three readings together. The source can keep a collective fact and its displays can each carry an ordinary copy.

## 15. What can a part record about its whole?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch020.xhtml#toric-sector-scene).

In the five-qubit code we could count the carriers the reader held. With three, any choice would do. Change the arrangement and *which* carriers the reader holds begins to matter. Picture a page ruled into eight rows and eight columns of squares, with a quantum spin on each edge. A pencil line that runs off the right margin comes back at the left. Top and bottom join in the same way. This is one way of drawing the torus in Kitaev’s *toric code* [\[87\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-kitaev).

A reader with access to one square can learn something certain. On a freshly prepared ground state, read its four edges along the Z axis and multiply the signs. The product is always plus. Each individual sign is still as likely to be minus as plus. Suppose you hold two edges of that square and I hold the other two. Your product predicts mine perfectly. We have found a relationship across the line between us. We would find it whichever ground state the preparer chose.

Now the preparer writes one of two labels in the notebook. The two chosen ground states differ in the parity of a horizontal loop that winds once around the page. Give me any seven spins, wherever I ask to put my probes. Even a joint measurement of those seven gives the very same odds for every result under either label. Give me the eight edges along one complete horizontal row, and I can read the label on a single preparation. I take the Z reading from each edge and multiply the eight signs. The two preparations give opposite answers. Eight edges gathered around a little patch would do me no such good. [Note L works through what the missing edge conceals.](../current_edition_source/content/EPUB/text/ch057.xhtml#toric-sector-derivation)

## 19. Can an object use its own information?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch025.xhtml#work-alongside-replay).

If we built the controller, we could put a meter on its power supply and ask how much work each policy cost per trial. Two controllers could draw the same power and put the bit in different places. We would still need to read the bit at the end. [Note L describes the work and heat measurements we could make alongside a replay.](../current_edition_source/content/EPUB/text/ch057.xhtml#controller-energy-comparison)

## 19. Can an object use its own information?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch025.xhtml#network-verb-intervention).

A similar swap is possible inside a neural network. Imagine a language model that has just read “The key beside the old locks.” Suppose it expects *is*. Give it “The keys beside the old locks” and it favors *are*. In both trials the last word it read was *locks*. Somewhere in the computation the earlier noun has made a difference.

Pause the model after *locks* and save the numbers at one position in a middle layer. Train a separate reader, a *probe*, to guess from those numbers whether the subject was singular or plural. Test it on sentences with nouns it has never seen. If it succeeds, we have found a place from which we can read the distinction. To ask what supports that reading, we can remove the directions the probe relied on, train a fresh probe of the same kind, and see how much it can recover. This removal is an *ablation*. Repeat it with the same number of randomly chosen directions to see how much any removal of that size costs. If the reading disappears, we have learned something about its support at this site for this kind of reader. Elazar and colleagues used such removals to test what readable features contribute to a model’s behavior. [\[89\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-amnesic)

We can ask the model itself. Run the singular sentence again. At the chosen position, replace the candidate signal with its value from the plural run, then let the computation finish. Does *are* gain ground against *is*? Try the reverse swap, repeat it with other nouns, and use a donor sentence with a different noun but the same number as a control. This exchange of internal values is called *activation patching*. If the verb follows the donor’s number under those controls, we have evidence that the route contributes to this choice on these sentences. The exchanged values might also carry a correlated feature. If the verb stays put, the model might have another route for agreement. Which inputs we exchange and how we score the result can change what the test reveals. [\[90\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-patching)

## 22. The freedom to remain oneself

[Read this passage in context](../current_edition_source/content/EPUB/text/ch028.xhtml#noisy-spot-question).

Two directions in which a spot can move are two coordinates a reader might use. Counting coordinates will not tell us how many distinguishable positions one picture can resolve. Even a bead in a double well can keep a bit for a while. A small displacement from the bottom of either well draws the bead back, yet the choice of well can survive until the next reading.

Think of a reader who returns to the healed spot after a long absence and finds its center to the left. A single shove to the left could have put it there. So could a succession of small shoves while the reader was away. The spot may stay round through every one of them. To find out how long its position tells us about the first shove, we need to repeat the visit at different delays. [Chapter 25 takes up that experiment](../current_edition_source/content/EPUB/text/ch032.xhtml#spot-retention-trial).

## 25. Find the state that carries the reading

[Read this passage in context](../current_edition_source/content/EPUB/text/ch032.xhtml#spot-retention-trial).

Suppose the supply keeps fluctuating after the spot has moved. How long could someone arriving late still tell which way it was moved? We propose writing one of two messages by placing the recovered spot a short distance to the left or right of a fixed mark. Each reader gets a single picture at an appointed time. The mark is visible. The earlier pictures and the fluctuations in the supply are hidden. On fresh trials with either message equally likely, we could count the correct guesses as the wait grows longer.

A wider spot might average out some small disturbances to its supply. What we want to know is whether that buys its reader more time. We would give a narrow spot and a wider one the same starting displacement and use the same camera and the same strength and scale of fluctuations in physical units. Making a wider stable spot may require changing how its chemicals spread. Any gain would belong to the family actually tested. We have yet to run the noisy trials. [Note L gives the controls and the rule for scoring a late reading](../current_edition_source/content/EPUB/text/ch057.xhtml#noisy-spot-protocol).

## 26. A test for a reduced description

[Read this passage in context](../current_edition_source/content/EPUB/text/ch033.xhtml#cost-of-winding-reading).

Recall the [eight-edge row on the torus](../current_edition_source/content/EPUB/text/ch020.xhtml#toric-sector-scene). The fourth-order check around a single square could establish a constraint across a cut. To recover the sign the preparer wrote around the torus, we needed the eighth-order reading on a row that went all the way around. We knew where to spend the extra readings because we had specified the sign we were trying to recover. Paying for every larger subset would have been a costly way to find that row.

## 27. When do two readers know the same thing?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch035.xhtml#reading-deadline).

Suppose someone needs our answer before a bell rings. There are a hundred cards face down on the table. Each bears a plus or a minus, chosen by a separate fair toss. The person who dealt them wants to know whether the number of minus signs is even or odd. Yesterday she made up a different set of cards and left the answer on a slip beside them. We could have finished yesterday’s job with a single glance. Today there is no slip.

The cards pass under a little window that can uncover one chosen face per tick. We get ninety-nine ticks. We can start wherever we like, keep every sign we see and let each new choice depend on everything we have learned. At the bell there is still a card we have never seen. Change just that card from plus to minus, or from minus to plus. Every decision we made would have taken us past the very same faces. Yet the answer we owe would now be the opposite one. The two ways that card could lie are equally likely. The best reader gets half its answers right.

Give the reader one more tick. It can start with “even” in memory and switch between even and odd whenever it sees a minus. After a hundred distinct faces it answers correctly every time. Together the hundred faces determined the answer before either bell rang. What changed between the two trials was the chance to finish a reading. This is the [time restriction we left open beside the tray detectors](../current_edition_source/content/EPUB/text/ch017.xhtml#reader-physical-budget).

There is a second way to be late. Give every card its own wire, so that all hundred signs arrive at once. At each tick a little box may multiply two signs. Place enough boxes side by side and the first tick gives fifty pair products. A second tick joins pairs of those products. After six ticks a single output can depend on at most sixty-four of the original signs. On the seventh, a tree of such boxes can give the parity of all hundred. This time every sign was already at the instrument. The difference was time to do the work inside it.

Yesterday’s slip makes better sense now. Someone inspected yesterday’s cards, worked out the answer and put it where a later reader could find it in time. If we want to credit a device with doing the *whole* job within a deadline, we ought to ask who had the cards before its clock started. [Note L shows how to compare readers on the same budget and what changes if one receives a key or an earlier record.](../current_edition_source/content/EPUB/text/ch057.xhtml#reading-budget-note)

## 29. Before we stretch the spring

[Read this passage in context](../current_edition_source/content/EPUB/text/ch037.xhtml#registry-computation-grounds).

Set a pocket calculator beside the case. Enter the two measured stiffnesses, choose “series,” and it gives 1.5. You can try the same calculation at home, with no springs anywhere nearby. Yesterday the gauge *registered* a force because a pull on the spring could move its pointer. This morning the calculator *computed* a consequence of the entries we gave it. As you enter the numbers, the calculator registers your keystrokes too. What it can compute from them gives it no independent access to the springs. We can learn what operation the calculator performs by trying many pairs of entries. To learn which springs it read about this morning, we have to follow the entries back to their source. Both devices keep their capacities while they sit unused. To say what either one actually registered or computed, we need the occasion on which it did the work. [\[95\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-physical-computation)

To *establish* the stiffness of this case takes the calculation and grounds for applying it here. Suppose somebody reopened the case overnight and changed the joint, or the housing itself carries some of the load. The calculator will still give 1.5 from yesterday’s entries. What gave us a reason to put that number beside the name of this case was the route from these springs, through the calibrated gauge and the technician’s record, to the morning shift. The inference holds over the loads and the assembly conditions that the evidence supports.

## 29. Before we stretch the spring

[Read this passage in context](../current_edition_source/content/EPUB/text/ch037.xhtml#reading-and-causal-horizons).

Imagine the technician made a second copy and took it to another workshop. Over there someone could open the page at nine and settle the question. Here, with the smudged original, we might have to wait until ten for a message. What changes at ten is our position as readers. The springs have carried the same load law throughout the hour. And even at ten the message might settle the stiffness at the handles while leaving us unable to say where the joint sits.

On a larger scale the same distinction acquires a physical limit. A message available to you *now* must have had time to reach you. Whether a signal from a particular distant event could *ever* reach you is a different question. Follow the path you will take through space and time, your worldline, and ask whether a signal from the event could meet you anywhere along it. In a spacetime with an event horizon for that worldline, some signals never will. Someone who was present at the distant event may already have a record. [\[96\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-horizons-davis)

Suppose the far technician chose how to join two springs by a fresh fair coin toss. Light sent from the workshop beforehand could have told us her instructions. Knowing those instructions gives us the odds for each joint. If the toss occurs beyond our event horizon and leaves no distinction in any evidence that can ever reach us, we cannot learn from here which joint she made. She can open the case and see.

Drawing the possible path still leaves a job for the workshop. Someone must keep the entry, send the message and interpret it. A calculation that finishes at noon cannot supply the morning shift with its answer at nine. Conversely, a reader need never receive a signal from the assembled spring itself to establish its stiffness. Earlier evidence can settle that particular question under the conditions we have checked. [Note M gives the test for what an available record establishes by a deadline.](../current_edition_source/content/EPUB/text/ch058.xhtml#warrant-along-reader-worldline)

## 30. Quality is organization

[Read this passage in context](../current_edition_source/content/EPUB/text/ch039.xhtml#wax-and-warrant).

Suppose someone presses a brass seal into warm wax and closes the box. Under ordinary workshop conditions the wax cools and keeps the impression. If the only seals in use were a star and a crescent, a clear star gives the next reader grounds for identifying the seal. That inference depends on the history we can support. If the wax could have been cast from a mold, the shape alone cannot establish that anyone pressed the brass into it. Nor could the impression, however sharp, tell us what it felt like to the hand on the seal. For that we would have to investigate the physical encounter of pressing. Identifying a mark and identifying the character of someone’s encounter are claims about different events.

An erased line cost the morning shift its grounds for choosing between two spring calculations. An independent copy could give those grounds back. A spot, too, can move before anyone asks which way it went, and a later reader may learn of its motion through someone else’s instrument. Our conjecture says what a physical difference consists in. To say that for each difference there must somewhere be a reader capable of registering it would be a further conjecture about access. Whether a particular reader acquired evidence of one remains a question about what physically reached it.

The wax example assumes ordinary classical records with an agreed history. To carry that assumption into a quantum experiment in which observers themselves can be coherently controlled requires an argument. Which physical encounter would a claim about quality refer to in that experiment? Who could record it, and under which premises could the readers combine their accounts?

## 34. How many objects can you count now?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch043.xhtml#final-notebook-availability).

A reader is a physical organization with a perspective that has sharp directions and blind ones. A part cannot in general record everything about the whole it belongs to, itself included. To say that a distinction is available, name the reader, the record it can reach, and the operations it can finish in time. The [hundred cards](../current_edition_source/content/EPUB/text/ch035.xhtml#reading-deadline) give an exact case. To say that an answer applies to this piece of the world, trace the record to the organization it is evidence about, as we did with [the spring notebook](../current_edition_source/content/EPUB/text/ch037.xhtml#registry-computation-grounds).

## 34. How many objects can you count now?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch043.xhtml#final-notebook-order).

The [toric code](../current_edition_source/content/EPUB/text/ch020.xhtml#toric-sector-scene) supplies a physical model in which a winding reading earns its cost. Where else, especially in systems whose preparations do not impose an explicit parity, can we identify the valuable higher orders before testing every subset?

## 34. How many objects can you count now?

[Read this passage in context](../current_edition_source/content/EPUB/text/ch043.xhtml#final-notebook-noise).

On the fed spot, [write a displacement and let the supply fluctuate](../current_edition_source/content/EPUB/text/ch032.xhtml#spot-retention-trial). How long can a reader recover the written side from one later picture, and how does that time vary with spot radius under matched conditions?

## Note L · Two hierarchies, physical limits and the spot’s slow dynamics

[Read this passage in context](../current_edition_source/content/EPUB/text/ch057.xhtml#toric-sector-derivation).

On a periodic square lattice with L × L faces, the ideal toric code has 2L² edge qubits and a four-dimensional ground space. At each vertex the product of X on the four incident edges is a check. Around each face the product of Z on its four boundary edges is another. All the checks have eigenvalue +1 throughout the ground space. Two commuting Z products on loops winding in the two independent directions label a basis of four ground states. For the horizontal test in [Chapter 15](../current_edition_source/content/EPUB/text/ch020.xhtml#toric-sector-scene), choose a pair with opposite horizontal labels and the same vertical label. [\[87\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-kitaev) [\[88\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-toric-local)

The code distance is L, the length of a shortest winding loop on the lattice or its dual. Let $P$ project onto the ground space. A Pauli product $E$ supported on fewer than $L$ edges either anticommutes with a check, giving $PEP=0$, or has only a scalar action in that space. In the latter case it is a product of checks up to a phase. Every observable on those edges is a linear combination of such Pauli products. Its expectations, hence the entire reduced state, are identical for every encoded state. This remains true for disconnected sets of fewer than L edges. Reaching L removes that guarantee. The particular support and observable then decide what the reader can distinguish.

There is an exact connection to cumulants for the straight, simple horizontal loop in the chapter. Any nonempty proper subset of its Z readings has a product with zero expectation. The subset leaves at least one open endpoint, where the X check reverses the sign of that product without changing the state. Every subtraction involving a partition into smaller sets therefore vanishes. The ordinary connected cumulant of the measured Z signs on the complete loop equals its product expectation, +1 in one chosen state and −1 in the other. An equal mixture of the two gives zero for this observable. The local four-edge check still gives +1 in each case. A bipartition can consequently have correlations across it even when its smaller side has no information about the encoded label. Code distance counts the support required for a logical distinction. A norm of the connected terms across a cut or an entropy drop in a reconstruction answers a different question.

## Note L · Two hierarchies, physical limits and the spot’s slow dynamics

[Read this passage in context](../current_edition_source/content/EPUB/text/ch057.xhtml#noisy-spot-protocol).

**How long could a wandering spot keep one bit?** The proposed trial starts with the recovered fuel and product profiles translated together by equal distances to either side of a fixed origin. Choose the side by a fair toss. This writes a known displacement without adjusting the dose of shade for each spot size. Record the displacement, the half-height radius and the accuracy of a reading at zero delay.

During the wait, make the reservoir concentration fluctuate around its usual value. One reproducible convention is to tile the physical sheet in fixed squares. In each square and each fixed time interval, toss an independent fair sign and add or subtract the same small amount from the reservoir concentration. Keep the concentration positive. Specify the square’s width, interval and amplitude in the original physical units. Randomize the tile origin from trial to trial independently of the written side. The camera error is a separate draw, applied only when taking the picture. A repeat on another mesh should average the same physical supply pattern onto its cells. Giving every new mesh point its own fluctuation changes the experiment.

For the size comparison, hold the physical domain, mesh spacing and time step fixed at a resolution checked for both radii. One way to seek a family of stable, single spots is to multiply both diffusion coefficients by the same factor, with feed and removal held fixed. Measure the radii obtained. Compare spots well separated from their periodic images. Changing diffusion also changes the response to a disturbance of fixed width. A difference between members of this family alone would not establish a size law for other media.

At each delay the reader gets one product image averaged onto the original unit cells, with independent Gaussian measurement errors of standard deviation 0.05 per cell. Use the same field of view and fixed coordinate origin for every condition. Give the reader a center-estimation rule and calibrate its decision on separate trials. Count correct left-or-right decisions on held-out runs. Specify in advance the required accuracy, for example 75%, and record the first tested delay below it, together with the uncertainty in the success rates. If every tested delay meets the criterion, report the longest delay tested and the sampling schedule. Those observations leave longer waits open. Record extinction or splitting separately and retain those trials in the overall score under a declared rule, such as guessing at random when no unique center can be read.

Run the same writes with a steady supply to measure deterministic drift. Use unwritten spots with the fluctuating supply to measure spontaneous motion. For each written side, keep track of the mean position and the spread about that mean. The two means can move together, or the clouds of positions can spread until they overlap. Both can lower guessing accuracy. A variance growing approximately linearly with delay would support diffusion over that interval. A neutral translation mode by itself gives neither a diffusion rate nor a retention time, and counting modes does not establish how either changes with radius. In a neural-field model Kilpatrick and Ermentrout found that noise could make a localized bump wander and spatial heterogeneity could temporarily pin it [\[92\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-wandering-bumps). The chemical spot’s retention curve remains to be measured. [Return to the reader’s one-picture test](../current_edition_source/content/EPUB/text/ch032.xhtml#spot-retention-trial) or [the two ways a healed spot could have moved](../current_edition_source/content/EPUB/text/ch028.xhtml#noisy-spot-question).

## Note L · Two hierarchies, physical limits and the spot’s slow dynamics

[Read this passage in context](../current_edition_source/content/EPUB/text/ch057.xhtml#controller-energy-comparison).

A work measurement would answer a separate question about this controller. In a physical implementation, specify the boundary around sensor, memory and actuator. Meter the work entering that boundary and, if a heat measurement is available, the heat released to the bath. Compare live and replay trials over equal intervals, with the same preparation, distribution of environmental conditions and switching activity. Account for any change in stored energy and say whether obtaining and playing the replay falls inside the measured boundary. Report the two recovery rates alongside the energy per trial. The five-unit experiment measured bit recovery and supplied no work or heat data.

For a specified thermodynamic feedback protocol, information acquired by a measurement can enter a bound on average work. Translating that bound to this device would require a physical model of its degrees of freedom, bath and driving protocol. Either signal could cost more to process in a particular implementation. A warmer controller, by itself, tells us nothing about whether its sensor led it to the right storage. [\[91\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-feedback) [Return to the live and replayed controller.](../current_edition_source/content/EPUB/text/ch025.xhtml#work-alongside-replay)

## Note L · Two hierarchies, physical limits and the spot’s slow dynamics

[Read this passage in context](../current_edition_source/content/EPUB/text/ch057.xhtml#reading-budget-note).

For [the hundred cards on the table](../current_edition_source/content/EPUB/text/ch035.xhtml#reading-deadline), let $X=(X_1,\ldots,X_{100})$ be independent fair signs and $H=\prod_i X_i$. The product is plus when the number of minuses is even. A correct report costs zero and a wrong report costs one. For a prior $\pi$, a loss $\ell$ and a set $\mathcal A_b$ of reading procedures that fit a budget $b$, the best average loss is

$$
R_b=\inf_{A\in\mathcal A_b}\mathbb E_\pi[\ell(H,A(X,Z))].
$$

Here $A$ sees only what its permitted queries reveal about $X$. $Z$ names any separately supplied evidence. A fair comparison keeps the target, prior, loss, available evidence and cost accounting fixed while varying one restriction. The budget here is a hard limit on exact single-card queries per trial. The reader may remember its answers and compute their running product in time for the bell. A reader limited by energy, storage or processing time needs the corresponding operations and costs specified too.

With at most 99 queries and no side information, fix the reader’s random choices and any attainable transcript. At least one card is unread. Flipping that card pairs each compatible deal with an equally probable deal of opposite parity and exactly the same transcript. Thus either parity has conditional probability one half, even if the reader decides where to look next or when to stop. The least error is $R_b=1/2$ for $b\leq99$ and $R_b=0$ for $b\geq100$. A fixed scan needs one working bit for the running product, apart from the mechanism that presents the next card. The full vector on the table has one bit of Shannon mutual information with $H$. The transcript through the 99th query has zero. No amount of extra calculation on that transcript can identify the last sign.

For the circuit comparison every input wire carries its sign at time zero. Wiring is fixed before the deal, each gate reads at most two earlier values in a tick, and the answer must appear on one output. With unlimited gates in parallel, one output after $d$ ticks still depends on at most $2^d$ input signs. Through tick six, a fair unused sign leaves the parity unpredictable. A balanced product tree, carrying any unpaired value forward, finishes on tick seven. The optimum success is therefore one half at six ticks and one at seven for this circuit model. Both deadlines give the instrument the same full, noiseless input. Counting only the queries in the earlier example would miss this processing limit.

If someone may inspect the freshly dealt cards before the timer starts, a stored parity bit settles the next shift’s question with one query. That changes the inputs available to the reader. Training a reader on independent *earlier* deals does nothing to pick the missing sign on a fresh deal. A secret key illustrates a different restriction. Encode a fair message $H$ as $C=HK$, where $K$ is a fresh, independent fair sign. Every message gives precisely the same law for $C$. The ciphertext alone carries zero Shannon information about the message even with unlimited time. Give the reader $K$ as well and the product $CK$ recovers $H$. This one-bit example has Shannon’s perfect-secrecy property. [\[94\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-shannon-secrecy)

The card scores above follow exactly from the stated preparation. A score estimated from a finite run measures the performance of the reader actually tried and has sampling uncertainty. It takes a separate argument to show that no other permitted reader could do better. Xu and colleagues ask a related question about a specified family of probabilistic predictors. Their predictive $\mathcal V$-information is the reduction in the family’s best *expected logarithmic loss* when it receives the input. The card experiment scores right and wrong answers under a query deadline. A success percentage on that task cannot be read off as a value of predictive $\mathcal V$-information. [\[93\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-usable-info)

[Return to the cards at the bell.](../current_edition_source/content/EPUB/text/ch035.xhtml#reading-deadline)

## Note M · What the spring possesses and what the gauge establishes

[Read this passage in context](../current_edition_source/content/EPUB/text/ch058.xhtml#warrant-along-reader-worldline).

For a claim made at a particular time, first specify the event at which the reader must give its answer. A record acquired by then has a causal history ending at or before that event. A light signal that *could* have arrived establishes only causal opportunity. A detector must have been coupled to the relevant difference, and a surviving physical channel must have carried the evidence used. A reader may also infer a fact about a remote or untested target from independently grounded preparation records, a tested law, or traces of other events. The claim warranted is the one that follows from those premises and records. A common cause may warrant an inference where no signal arrives from the target itself.

For a closed classical case, compare all independently grounded alternatives consistent with the records that were physically available by the deadline. If every surviving alternative gives the same answer, the records entail it in the stated model. If two alternatives give different answers, running a calculator on those same records cannot select the right one with certainty. With noisy or incomplete evidence a reader may have grounds favoring an answer without excluding all rivals. Even when a unique answer follows on paper, a reader may lack the time, memory, energy or implemented procedure to produce it before the deadline. [The reader with a deadline](../current_edition_source/content/EPUB/text/ch035.xhtml#reading-deadline) separates the distinctions a register holds from those its user can recover in time.

For a later answer, take the causal past of the later event on the reader’s worldline. For eventual access, ask whether a signal can reach *any* event along that worldline. In cosmology, the particle horizon concerns the reach of signals since the assumed beginning by a specified epoch. An event horizon, when the spacetime and worldline admit one, concerns eventual causal contact. Neither construction specifies a working instrument or establishes that a record survived. A difference that varies independently of every record available to one reader cannot be settled from those records alone. Another reader may be coupled to it. Whether any reader could register a proposed difference is a further physical claim, separate from the conjecture that physical differences consist in relationships and their constraints. [\[96\]](../current_edition_source/content/EPUB/text/ch061.xhtml#ref-horizons-davis) [Return to the copy in the second workshop.](../current_edition_source/content/EPUB/text/ch037.xhtml#reading-and-causal-horizons)

