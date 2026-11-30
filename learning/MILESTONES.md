# Learning route

Three unknown states arrive one at a time. The order of their product contains a signed signal, and a receiver has two independently sized memories with which to recover it. The first 14 milestones build the tools for expressing and measuring that signal. The final 16 follow the protocol and its converse through to the sample–memory law. Start with the [Watrous bridge](WATROUS_BRIDGE.md) for textbook references.

## Background and preliminaries

### M01 · The two gaps

**Question.** When does an arriving state consume carryover memory?

**Understanding target.** Draw the arrival sequence A, B, C and its two cuts. At a cut, count every qubit retained from the past, including controls. Distinguish that count from the arriving input and locally initialized workspace available inside a slot. A classical record can cross both cuts.

**Dependencies.** Start here. [Model](../science/model.md)

### M02 · Three states as one product

**Question.** How do three preparations define one state on a larger space?

**Understanding target.** Write the block state as $`\rho_A\otimes\rho_B\otimes\rho_C`$. Each factor acts on a space of dimension $`d=2^n`$. Explain how mixed states and an unknown basis fit this model while the tensor product still determines the joint state in that block.

**Dependencies.** M01. [Model](../science/model.md)

### M03 · Trace as a measurement average

**Question.** How does a Hermitian operator become a random score?

**Understanding target.** For an observable with real eigenvalues and spectral projectors, multiply each eigenvalue by the probability of its projector to obtain its expectation. Use the same construction for the second moment, replacing the observable by its square.

**Dependencies.** M02. [Watrous §2.3](WATROUS_BRIDGE.md)

### M04 · A cycle reads an ordered product

**Question.** Why does permuting the three registers reveal a trace of their product?

**Understanding target.** Track the basis action $`V|a,b,c\rangle=|b,c,a\rangle`$ inside the trace. The basis sum contracts the matrices around a cycle and yields $`\operatorname{Tr}(\rho_A\rho_B\rho_C)`$. Reversing the cycle gives its conjugate.

**Dependencies.** M02, M03. [Model](../science/model.md)

### M05 · The sign records orientation

**Question.** Which part of the cyclic trace changes when the order is reversed?

**Understanding target.** Use $`H=(V-V^\dagger)/(2i)`$ to isolate the imaginary part as a real expectation. For one qubit per arrival, the states $`|0\rangle,|+\rangle,|+i\rangle`$ have signed value $`1/4`$. Interchanging the last two changes the sign. The sign distinguishes these orders even though pairwise overlap magnitudes coincide.

**Dependencies.** M04. [Model](../science/model.md)

### M06 · Reading the cycle with a control

**Question.** How does a single control qubit convert the phase into an outcome?

**Understanding target.** Prepare the control in $`|+\rangle`$, apply the cycle on its one branch, and read Pauli $`Y`$. The control’s off-diagonal entry contains the cyclic trace, and the $`Y`$-outcome average gives its imaginary part with the convention in M04. A Pauli $`X`$ readout instead gives its real part.

**Dependencies.** M03–M05. [Estimators](../science/estimators.md)

### M07 · An instrument sends a state and a label

**Question.** What can the receiver pass to the next arrival after a measurement?

**Understanding target.** Represent a refined instrument outcome by a Kraus map $`K`$. Its unnormalized output is $`K\rho K^\dagger`$, whose trace is the outcome probability. The receiver can keep the outcome label classically and carry a quantum output with dimension constrained at that cut.

**Dependencies.** M01–M03. [Watrous §§2.2–2.3](WATROUS_BRIDGE.md)

### M08 · Adapting during and between blocks

**Question.** Where does a classical record enter the circuit model?

**Understanding target.** Condition a second-slot instrument on the first-slot result and a third-slot measurement on both results. The same classical record can also select the instruments for the next block, after the quantum reset. This describes both the constructive choices and the class optimized over in the converse.

**Dependencies.** M01, M07. [Model](../science/model.md)

### M09 · Projection with a recorded block label

**Question.** How can a qubit measurement compress a state without exposing all its coordinates?

**Understanding target.** Split the register into label and data qubits. Measuring only the label projects onto one subspace, while the data qubits hold the residual state in that subspace. Matched labels across arrivals let later gates act on registers in the same coordinate subspace.

**Dependencies.** M01, M07. [Estimators](../science/estimators.md)

### M10 · A shared random frame

**Question.** Which transformations preserve the target while changing projection statistics?

**Understanding target.** Conjugate all three states by the same unitary. The conjugation cancels inside the cyclic trace, while the projection outcomes change. Distinguish the receiver’s known random Clifford for estimation from the hidden frame used to define hard inputs in the converse.

**Dependencies.** M04, M09. [Watrous §7.2.1](WATROUS_BRIDGE.md)

### M11 · The three-register twirl

**Question.** Which operators can survive averaging over the common frame?

**Understanding target.** Recognize the resulting operator as a linear combination of the six register permutations. The identity and transpositions are real symmetric, and the two opposite cycles have a real symmetric sum and a real skew-symmetric difference. The purely imaginary Hermitian part of this space is the line through $`H`$.

**Dependencies.** M04, M05, M10. [Watrous §§7.1–7.2](WATROUS_BRIDGE.md)

### M12 · Third moments and finite randomness

**Question.** Why can a Clifford sampler implement the averaging in M11?

**Understanding target.** A simultaneous conjugation of three register factors uses the third moment of the unitary distribution. An exact unitary 3-design supplies that moment, so the proof can use Haar integration and the circuit can draw finite Clifford descriptions.

**Dependencies.** M10, M11. [Resources](../science/resources.md)

### M13 · Rare useful outcomes and precision

**Question.** How does rejecting many triples affect estimation?

**Understanding target.** Give rejected triples score zero and include them in the sample count. If the mean of a bounded raw score is attenuated by a known factor and its second moment is small because useful outcomes are rare, rescaling changes both. A bound on the rescaled variance and score range lets Bernstein’s inequality control the accuracy and confidence of the sample mean.

**Dependencies.** M03, M09. [Estimators](../science/estimators.md)

### M14 · Distinguishing two nearby transcript laws

**Question.** What makes a pair of inputs useful for proving a sample lower bound?

**Understanding target.** Choose two target values separated enough that an accurate estimate would classify the input. Quantify how much one observation changes the transcript law using a squared likelihood difference, with the comparison probability in the denominator. Relative entropy lets this comparison extend to conditioned observations from several rounds.

**Dependencies.** M07, M08, M13. [Watrous §3.1](WATROUS_BRIDGE.md) · [Converse](../science/converse.md)

## Narrative and innovation

### M15 · The estimation problem

**Question.** What guarantee must hold across source blocks?

**Understanding target.** Identify the common signed value of independently supplied ordered product triples. The states may vary between triples. The estimator must reach additive error $`\varepsilon`$ with failure probability at most $`\delta`$, using at most $`k_1`$ and $`k_2`$ coherent qubits at the first and second cuts and resetting between triples.

**Dependencies.** M01, M02, M05, M08. [Model](../science/model.md)

### M16 · Compressing all three arrivals

**Question.** How does common randomness turn a blockwise measurement into an estimator of the full trace?

**Understanding target.** Use one common random Clifford for the three states. Accept a block when the projection labels match and average the signed compressed-cycle score across accepted and rejected trials. Identify the averaged signed observable as a scalar multiple of the full-register $`H`$ because of M11.

**Dependencies.** M06, M09–M13, M15. [Estimators](../science/estimators.md)

### M17 · Scheduling the two controlled swaps

**Question.** Can the compressed cycle run with one data register and one control between arrivals?

**Understanding target.** When B arrives, swap A and B on the controlled branch, discharge A, and carry B plus the control. When C arrives, swap B and C on the same branch. Track the registers on both branches to recover the cycle in M04. The discharged A register is never used in the second operation.

**Dependencies.** M01, M04, M06, M16. [Estimators](../science/estimators.md)

### M18 · Why projection costs a square

**Question.** How do the two collision requirements appear in the estimator variance?

**Understanding target.** For a common block dimension $`s\ge 2`$, compare the signed attenuation $`(s^2-1)/(d^2-1)`$ with the worst-case probability of matching all three labels. Both have order $`(s/d)^2`$. Since the scored outcome has bounded magnitude, rescaling gives variance of order $`(d/s)^2`$.

**Dependencies.** M11, M13, M16, M17. [Estimators](../science/estimators.md)

### M19 · The orientation signal with zero carryover

**Question.** What can replace the control when both cuts carry only classical data?

**Understanding target.** Project to two-dimensional blocks and measure the remaining qubit with three distinct Pauli axes in permuted order. The signed product of outcomes keeps the alternating part of the three Bloch components. With the order sign and matching labels, this reads the same signed cycle in expectation.

**Dependencies.** M05, M08, M09, M16. [Estimators](../science/estimators.md) · [Verification](../verification/README.md)

### M20 · Using the larger cut

**Question.** How does the circuit exploit more carryover at one cut without enlarging the other?

**Understanding target.** Factor a compressed block as a $`p`$-dimensional register that can survive both cuts and a $`q`$-dimensional register reserved for the adjacent pair across the larger cut. The third $`q`$ slot acts as a singleton. Its label can be measured and kept classically whether the singleton arrives first or last.

**Dependencies.** M01, M09, M16, M17. [Estimators](../science/estimators.md) · [Resources](../science/resources.md)

### M21 · Pinching the singleton

**Question.** What part of a signed cycle survives measuring the singleton’s label?

**Understanding target.** Measuring the singleton in the computational basis removes matrix elements between different singleton labels. The remaining imaginary entries connect $`|u,v\rangle`$ and $`|v,u\rangle`$ for distinct labels, with opposite signs according to which label matches the singleton. This pinched observable acts on the adjacent pair plus the classical singleton label.

**Dependencies.** M04, M05, M20. [Estimators](../science/estimators.md)

### M22 · Sorting without measuring the order

**Question.** How does an ordinary circuit read the imaginary entry inside a pair of basis states?

**Understanding target.** Compute a comparison bit coherently and conditionally exchange the pair to obtain sorted labels. Sorting preserves the relative phase in the orientation qubit because the two input orders now share the same sorted labels. Measuring that qubit in $`Y`$ reads the imaginary entry. A classical match with the singleton determines the score and its sign.

**Dependencies.** M06, M07, M21. [Estimators](../science/estimators.md) · [Resources](../science/resources.md)

### M23 · Combining the two sizes

**Question.** Why do the two cuts contribute multiplicatively to the sample advantage?

**Understanding target.** The $`p`$ factor supplies a real-cycle score and the $`q`$ factor supplies the pinched imaginary score. Their product is imaginary in the computational basis, so the common twirl retains only the signed cycle. Its attenuation and raw second moment both have order $`p^2q/d^2`$, proportional to the product of the available carryover dimensions up to constants.

**Dependencies.** M11, M13, M20–M22. [Estimators](../science/estimators.md) · [Verification](../verification/README.md)

### M24 · Pricing the circuit

**Question.** Which resources should be counted apart from the number of triples?

**Understanding target.** Count three native inputs for each attempted triple and charge the same random Clifford applied to all three. Track the control and compressed registers across each cut, the comparison ancillas within a slot, the measurements and the classical accumulation of scores. Explain how smaller carryover can save storage even when each arriving register still has $`n`$ qubits.

**Dependencies.** M12, M17, M19, M22, M23. [Resources](../science/resources.md)

### M25 · A hard pair with identical lower moments

**Question.** How can two input families differ in the signed trace while sharing the ordinary overlaps?

**Understanding target.** Start from conjugate qubit templates embedded in dimension $`d`$. Add a common mixed component to bound each block density from below, and draw a fresh hidden common frame. Identity and swap traces agree between the two families. The opposite signed traces give a difference along $`H`$ after twirling.

**Dependencies.** M05, M10, M11, M14. [Converse](../science/converse.md)

### M26 · Turning branch probabilities into an operator bound

**Question.** Why does the lower bound apply to instruments that measure and store at the same time?

**Understanding target.** Refine each of the first two instruments to Kraus outcomes and compose their maps along a transcript branch. Use the full-rank comparison state to lower-bound that branch’s denominator. A weighted Hilbert–Schmidt Cauchy–Schwarz inequality then bounds the squared signed score summed over outcomes of the final measurement.

**Dependencies.** M07, M08, M14, M25. [Converse](../science/converse.md)

### M27 · Where both memory dimensions enter the converse

**Question.** Why does the Kraus bound retain separate information about the two cuts?

**Understanding target.** The first map restricts the first input to a support of rank at most $`2^{k_1}`$. The composite branch has row-space rank at most $`2^{k_2}`$. Cyclic permutation makes a marginal of this row-space projector overlap the support of the first map. Apply instrument completeness at the second and first slots to bound the aggregate information by the product of the two ranks.

**Dependencies.** M04, M07, M25, M26. [Converse](../science/converse.md) · [Verification](../verification/README.md)

### M28 · Extending the converse to an adaptive transcript

**Question.** Why can a strategy with an unlimited classical record still need many triples?

**Understanding target.** Condition on each realized history to fix the next instrument. Fresh hidden frames and quantum reset mean the one-block bound still applies in that conditional experiment. Add the bounds using the chain rule for relative entropy, then threshold the proposed estimate to obtain a binary test with the required confidence.

**Dependencies.** M08, M14, M25–M27. [Converse](../science/converse.md)

### M29 · Reading the matched law

**Question.** What does one additional qubit at either cut buy?

**Understanding target.** Combine the estimator and transcript converse to read the optimal sample count, in triples, as $`\Theta(2^{2n-k_1-k_2}\varepsilon^{-2}\log(1/\delta))`$ in the theorem’s regime. Each extra retained qubit halves the leading scaling factor. The factor depends on the sum of the two budgets, even though the circuit schedules the two memories separately.

**Dependencies.** M18, M19, M23, M24, M28. [Model](../science/model.md) · [Resources](../science/resources.md)

### M30 · Using the result within its scope

**Question.** When does the sample–memory law answer a new experimental question?

**Understanding target.** Specify the ordered arrivals, the invariant they share, what can cross each cut, and how trials reset. Then choose a circuit and read off the sampling and gate resources. Identify where a promise of one persistent hidden frame or coherent storage across triples changes the lower-bound experiment. Use the finite verification checks to inspect signs, dimensions and branch identities, and use the analytical proof to establish the general scaling.

**Dependencies.** M15, M24, M28, M29. [Model](../science/model.md) · [Estimators](../science/estimators.md) · [Converse](../science/converse.md) · [Verification](../verification/README.md)
