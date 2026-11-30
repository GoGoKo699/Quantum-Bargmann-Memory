# Quantum Bargmann Memory

**How many ordered triples of quantum states does a processor need to measure their relative orientation when its coherent memory changes between arrivals?**

For three density operators on $`n`$ qubits, the signed quantity $`\theta=\operatorname{Im}\operatorname{Tr}(\rho_A\rho_B\rho_C)`$ is invariant under a common unitary change of basis. Reversing the order conjugates the trace and flips the sign of $`\theta`$. The order can therefore reveal information that the three pairwise overlaps miss.

## The sample–memory tradeoff

Each round delivers $`A`$, $`B`$ and $`C`$ in that order. The processor can retain $`k_1`$ qubits from $`A`$ to $`B`$ and $`k_2`$ from $`B`$ to $`C`$, with arbitrary classical records. It resets its quantum workspace after every triple. The input triples are independent products and share one value of $`\theta`$. Individual states and their common frame may vary across triples.

For $`n\ge 1`$, $`0\le k_1,k_2\le n`$, absolute error $`0<\epsilon\le 1/64`$ and failure probability $`0<\delta\le 1/3`$, the minimax number of input triples is

```math
N^*=\Theta\!\left(2^{2n-k_1-k_2}\epsilon^{-2}\log(1/\delta)\right).
```

The two gaps enter through the sum of their qubit budgets. One extra qubit in either gap halves the leading sample scale. For instance, on eight-qubit inputs, the allocations $`(k_1,k_2)=(0,8)`$ and $`(4,4)`$ have the same sample scale. Their circuits place the coherent work at different times.

## The circuit

Use one randomly chosen Clifford on all three arriving registers and measure the label of a computational subspace. Triples with mismatched labels receive a zero score. The equal-budget circuit reads a signed cycle by two consecutive controlled swaps on the compressed registers. With unequal budgets, the compressed register is split into two factors. A controlled cycle runs on the part that fits both gaps. A joint measurement of two sorted computational labels uses the extra memory across the larger gap, with a classical sign correction from the singleton arrival. At zero carryover, adaptive Pauli measurements on a common two-dimensional subspace give a signed score.

The lower bound allows arbitrary adaptive instruments at each arrival and arbitrary classical memory across rounds. It bounds how much information about the sign one triple can yield by the product of the two retained Hilbert-space dimensions. This gives the same memory dependence as the circuit. The random-projection and ordinary cycle-test ingredients come from prior work. See [Related work](references/RELATED_WORK.md) for the precise relationship.

## Read and reproduce

- [Scientific account](science/README.md) for the model, circuit, proof and gate costs.
- [Learning route](learning/MILESTONES.md) and [Watrous bridge](learning/WATROUS_BRIDGE.md) for a guided reading sequence.
- [Reproduce the finite checks](verification/README.md) for the command, dependencies and expected results.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
