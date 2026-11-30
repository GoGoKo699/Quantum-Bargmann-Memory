# Related work

The main external sources also appear in the [BibTeX bibliography](references.bib).

## Signed cycle readout and subspace projection

Oszmaniec, Brod and Galvão obtain higher-order Bargmann invariants from a controlled cyclic permutation. Their cycle test supplies the full-width signed measurement used here. The time-ordered implementation carries one compressed register and one control across arrivals, with systems discarded when their last gate has finished. See [Measuring relational information between quantum states, and applications](https://arxiv.org/abs/2109.10006).

Liu, Tura and Knörzer use common random projections and same-label postselection to estimate multivariate traces after compression. Their Theorem 1 and Eqs. (15)–(20) include the complex three-state Bargmann invariant, so the equal-subspace estimator and its imaginary reconstruction inherit that method. Their projection width is the dimension used per compressed copy in the collective measurement. The two temporally separated carryover budgets here yield a different optimization problem. The results here add a factorized unequal-budget circuit and a matching information bound over arbitrary streaming instruments. See [Random Projections for Multi-Copy Quantum Algorithms](https://arxiv.org/html/2606.20238v1).

Simonov, Wagner and Galvão give multivariate trace circuits in which a subset of inputs has a classical description. Here the three inputs arrive as native quantum data. All gate choices depend only on the public dimensions, the sampled Clifford or preceding outcomes. See [Estimation of multivariate traces of states given partial classical information](https://doi.org/10.1103/mrpz-xq28).

## Orientation and memory limits

Eggeling and Werner derive the three-system permutation coordinates of the common-unitary twirl. The imaginary cycle direction is one of those coordinates. Their multipartite data-hiding work also uses permutation-invariant states to study which communication patterns reveal an encoded bit. Here the observations are successive arrivals inside one processor, the constrained resources are two coherent memory dimensions, and the converse quantifies the information gained over repeated reset rounds. See [Tripartite unitary symmetry](https://doi.org/10.1103/PhysRevA.63.042111) and [Multipartite data hiding](https://arxiv.org/abs/quant-ph/0203004).

[Quantum Chirality Receiver](https://github.com/GoGoKo699/Quantum-Chirality-Receiver/tree/382503c6593fe82beb3e8bfa3c9554d73eae1356) studies a one-pass handedness decision on three qubits with a calibrated noisy first gap and an exact minimax success probability. The shared ingredient is the signed cycle obtained by rotational averaging. The question here is the high-dimensional estimation cost of two ideal coherent-width caps. For qubit inputs the sample theorem fixes scaling up to constants, leaving the noisy-gap calculation to that work.

[Quantum Holonomy Sampling](https://github.com/GoGoKo699/Quantum-Holonomy-Sampling/tree/6a0412ece9fac9e77e4c34facc0b84a78f78278f) prices the number of specimens used before a reset for a four-state loop with stationary pure sources and a weak-overlap promise. Here each round has exactly three arrivals, the charge is the live width at each internal gap, and the target is an imaginary trace to absolute accuracy.

The Clifford average is exact through third order by the qubit Clifford 3-design theorem. A Clifford can be sampled and compiled with polynomial classical work and a quadratic elementary gate count. See [The Clifford group forms a unitary 3-design](https://arxiv.org/abs/1510.02769) and [A simple method for sampling random Clifford operators](https://arxiv.org/abs/2008.06011).
