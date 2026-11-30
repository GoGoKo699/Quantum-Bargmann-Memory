# Ordered triples and retained quantum memory

An experiment receives three unknown quantum states in succession. It estimates the imaginary part of their third-order Bargmann invariant, which changes sign when the order of the three states is reversed. The retained memory at the two arrival boundaries determines the sample cost.

## Input and resource model

Let $`n\ge 1`$ and $`d=2^n`$. Round $`i`$ supplies one register each for $`A_i,B_i,C_i`$, in that order. Each register holds $`n`$ qubits. The source prepares the three registers in the product state $`\rho_{i,A}\otimes\rho_{i,B}\otimes\rho_{i,C}`$. There is an unknown common value

```math
\theta=\operatorname{Im}\operatorname{Tr}(\rho_{i,A}\rho_{i,B}\rho_{i,C})
```

for every round. The density operators can vary across rounds. For example, applying a fresh hidden common unitary to all three density operators in each round preserves $`\theta`$. The source may use independent private preparation choices for the rounds, provided every realized triple has the common invariant. The receiver gets the registers and their order. State descriptions, setting labels, and preparation circuits are unavailable.

At the $`A_i\!\to B_i`$ boundary the receiver retains at most $`k_1`$ qubits. At the $`B_i\!\to C_i`$ boundary it retains at most $`k_2`$ qubits. Write $`r_j=2^{k_j}`$ for the corresponding dimension ceilings. Between those boundaries it may act jointly on the arriving register, the retained quantum system, and fresh ancillas. Arbitrary quantum instruments, classical randomness, and adaptive classical control are allowed. All quantum systems that survive a boundary count toward its ceiling, including controls and any input qubits that remain available. The receiver may keep unlimited classical data throughout.

There is a reset after $`C_i`$ and before $`A_{i+1}`$. Only classical information survives this boundary. In particular, the receiver cannot keep a quantum reference or combine parts of several rounds coherently. The count $`N`$ includes every triple supplied, including rounds that produce a zero score or a reject flag. Peak workspace during an operation and retained width at an arrival boundary are separate resources.

## Cycle convention

Define $`V|a,b,c\rangle=|b,c,a\rangle`$ and $`H=(V-V^\dagger)/(2\mathrm{i})`$ in the ordered register basis. Then

```math
\operatorname{Tr}\bigl[V(\rho_A\otimes\rho_B\otimes\rho_C)\bigr]
=\operatorname{Tr}(\rho_A\rho_B\rho_C),
\qquad
\operatorname{Tr}\bigl[H(\rho_A\otimes\rho_B\otimes\rho_C)\bigr]=\theta.
```

A control prepared in $`|+\rangle`$, controlling $`V`$ on its $`|1\rangle`$ branch and measured in $`Y`$, has expectation $`\theta`$. Reversing the control's cycle reverses the sign of this readout.

## Sample complexity

For integers $`0\le k_1,k_2\le n`$, $`0<\varepsilon\le 1/64`$, and $`0<\delta\le 1/3`$, the minimum fixed budget of triples needed to guarantee $`\Pr(|\widehat\theta-\theta|\le\varepsilon)\ge 1-\delta`$ for every admissible source scales as

```math
N=\Theta\left(\frac{d^2}{r_1r_2\varepsilon^2}\log\frac{1}{\delta}\right).
```

The constants are universal. Each additional qubit retained at either boundary halves the sample scale in this expression. The [lower bound](converse.md) permits arbitrary adaptive instruments under the stated boundary conditions. The [estimator](estimators.md) uses randomized Clifford circuits, computational-basis measurements, and a cyclic-permutation readout on compressed registers.

For the underlying controlled-cycle measurement of ordered state invariants, see [Quek, Kaur and Wilde, *Multivariate trace estimation in constant quantum depth*](https://arxiv.org/abs/2206.15405) and [Wagner et al., *Quantum circuits for measuring weak values, Kirkwood–Dirac quasiprobability distributions, and state spectra*](https://arxiv.org/abs/2302.00705).
