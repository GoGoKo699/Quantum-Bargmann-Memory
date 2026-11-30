# Sample lower bound

We prove the converse of the [sample complexity theorem](model.md#sample-complexity). The proof gives a hard pair of fresh-frame sources, bounds the information about the sign in one triple, and then adds that bound across the receiver's adaptive classical transcript.

## Two sources with opposite sign

Let $`h=2\varepsilon`$, and select $`\phi\in(0,\pi/2]`$ satisfying $`\sin\phi=32h`$. This is possible for $`0<\varepsilon\le 1/64`$. In the first two basis states of $`\mathbb C^d`$, define

```math
|\psi_A\rangle=|0\rangle,\qquad
|\psi_B\rangle=\frac{|0\rangle+|1\rangle}{\sqrt{2}},\qquad
|\psi_{C,\pm}\rangle=\frac{|0\rangle+e^{\pm \mathrm{i}\phi}|1\rangle}{\sqrt{2}}.
```

For each ket use the depolarized template $`\tau=(|\psi\rangle\langle\psi|+I/d)/2`$. Under hypothesis $`\pm`$, a round draws a fresh hidden Haar unitary $`U`$ on $`\mathbb C^d`$ and conjugates each of $`\tau_A,\tau_B,\tau_{C,\pm}`$ by that same $`U`$. The three registers are prepared independently conditional on the draw. The pure-state triple has cyclic trace $`(1+e^{\pm\mathrm{i}\phi})/4`$. In the depolarized triple, only the term with all three pure-state projectors contributes to the imaginary part. Thus every draw under hypothesis $`\pm`$ has the invariant $`\pm h`$.

Let $`T_\pm`$ denote the resulting average density operators for one round. Each averaged state satisfies $`T_\pm\succeq I/(8d^3)`$ since each template has least eigenvalue at least $`1/(2d)`$. The templates for opposite signs are complex conjugates and so are their averages, by Haar invariance. Thus $`T_+-T_-`$ is Hermitian and purely imaginary.

Here $`V`$ is the cycle in the [model](model.md#cycle-convention), with $`H=(V-V^\dagger)/(2\mathrm{i})`$. Schur–Weyl duality gives that the commutant of $`U^{\otimes 3}`$ is spanned by the six permutation operators. The purely imaginary Hermitian part of this span is the real line through $`H`$. Indeed, one can represent any purely imaginary Hermitian element by taking the imaginary skew part of a complex linear combination of the real permutation matrices. The identity and all transpositions are real symmetric. The two orientations of the 3-cycle are each other's transposes. This argument also applies when $`d=2`$ and the six operators are linearly dependent. As $`\operatorname{Tr}H^2=(d^3-d)/2`$ and $`\operatorname{Tr}[H T_\pm]=\pm h`$, we have

```math
T_+-T_-=\frac{4h}{d(d^2-1)}H.
```

The same averaged states arise if the source draws a fresh uniform Clifford in place of a Haar unitary, since this average uses only the third unitary moment. This gives a finite ensemble of hard inputs on $`n`$ qubits. See [Webb, *The Clifford group forms a unitary 3-design*](https://arxiv.org/abs/1510.02769).

## A three-register test with two width bounds

Fix a receiver's classical history before one triple. Fresh randomness can be included in the outcome record. Refine the first instrument into its Kraus operations $`K:\mathbb C^d\to\mathbb C^{r_1}`$. For each $`K`$, refine the second instrument into Kraus operations $`L:\mathbb C^{r_1}\otimes\mathbb C^d\to\mathbb C^{r_2}`$. Zero-padding permits the same output space dimension for all outcomes. The choice of instrument at the second stage may depend on the observed first-stage outcome. For the refined transcript use that same choice, ignoring any extra Kraus label that the original receiver did not observe. For each refined path $`(K,L)`$, write

```math
M=L(K\otimes I_B),\qquad W=M\otimes I_C,\qquad R=WW^\dagger.
```

The last stage is a POVM $`\{E\}`$ on retained memory and $`C`$, chosen according to the earlier outcomes. Completeness gives $`\sum_K K^\dagger K=I_A`$ and $`\sum_L L^\dagger L=I_{r_1}\otimes I_B`$ for each $`K`$. The refined transcript probabilities are $`p_\pm(K,L,E)=\operatorname{Tr}(EWT_\pm W^\dagger)`$. Tracing out an unobserved Kraus label recovers the original probabilities. It is enough to bound the KL divergence of the refined transcript by data processing.

Take $`G=WVW^\dagger`$. For Hermitian $`E`$, $`\operatorname{Tr}(E G^\dagger)`$ is the complex conjugate of $`\operatorname{Tr}(E G)`$. Thus, by the two properties of $`T_\pm`$ above,

```math
\begin{aligned}
p_-&\ge\frac{\operatorname{Tr}(ER)}{8d^3},\\
|p_+-p_-|&\le \frac{4h}{d(d^2-1)}|\operatorname{Tr}(EG)| .
\end{aligned}
```

Let $`R^+`$ denote the Moore–Penrose inverse. Since the range of $`G`$ is contained in the support of $`R`$, weighted Hilbert–Schmidt Cauchy–Schwarz gives

```math
|\operatorname{Tr}(EG)|^2
=\left|\operatorname{Tr}
   \left[(R^{1/2}E^{1/2})^\dagger (R^+)^{1/2}GE^{1/2}\right]\right|^2
\le\operatorname{Tr}(ER)\operatorname{Tr}(E G^\dagger R^+ G).
```

Terms with $`\operatorname{Tr}(ER)=0`$ have zero probability under both hypotheses and make zero contribution. Therefore

```math
\sum_E \frac{|\operatorname{Tr}(EG)|^2}{\operatorname{Tr}(ER)}
\le \operatorname{Tr}(G^\dagger R^+G).
```

Set $`Z=M^\dagger M`$ and $`P=M^\dagger(MM^\dagger)^+M`$. The latter is the orthogonal projector onto the support of $`Z`$. Its rank is at most $`r_2`$. Both $`Z`$ and $`P`$ are supported on $`S\otimes\mathbb C^d`$, where $`S=\operatorname{supp}(K^\dagger K)`$ has dimension at most $`r_1`$. Substituting $`R^+=(MM^\dagger)^+\otimes I_C`$ in the preceding expression gives

```math
\operatorname{Tr}(G^\dagger R^+G)
=\operatorname{Tr}\big[(Z\otimes I_C)V^\dagger(P\otimes I_C)V\big]
=\operatorname{Tr}\big[(\operatorname{Tr}_A Z)(\operatorname{Tr}_B P)\big].
```

To see the final equality, $`V^\dagger`$ sends the operator $`P`$ from slots $`(A,B)`$ to $`(B,C)`$, leaving identity on $`A`$. Taking the trace contracts the marginal of $`P`$ on its original first slot with the marginal of $`Z`$ on its second slot. With $`\Pi_S`$ the projector onto $`S`$, positivity, $`\operatorname{rank}P\le r_2`$, and the support condition imply $`\operatorname{Tr}_B P\preceq r_2\Pi_S`$. Consequently,

```math
\operatorname{Tr}(G^\dagger R^+G)
\le r_2\operatorname{Tr}\big[Z(I_A\otimes\Pi_S)\big].
```

At fixed $`K`$, completeness of the second instrument gives $`\sum_L Z=K^\dagger K\otimes I_B`$. Summing the inequality over $`L`$ and then over $`K`$ gives

```math
\sum_{K,L}\operatorname{Tr}(G^\dagger R^+G)
\le r_2\sum_K\operatorname{Tr}(K^\dagger K)\dim S
\le r_1r_2d .
```

These expressions are written as sums for countable outcomes. For a general finite-dimensional instrument with continuous outcomes, take a scalar measure given by the trace of its positive Choi matrix measure. The Choi density is positive and admits a measurable Kraus refinement, for instance by reshaping the columns of its positive square root. For the final POVM one can use its trace measure too. The same inequalities apply pointwise to the refined conditional densities. All completeness relations then use integrals, and the bound is unchanged.

Combining these estimates with $`D_{\rm KL}(p_+\Vert p_-)\le\chi^2(p_+\Vert p_-)`$ yields

```math
D_{\rm KL}(p_+\Vert p_-)
\le \frac{128h^2d}{(d^2-1)^2}\,r_1r_2d
\le \frac{2048}{9}\frac{h^2r_1r_2}{d^2},
\qquad d\ge2.
```

The estimate holds for the original transcript as well, uniformly in the classical history and its choice of adaptive instruments.

## From one triple to the estimation guarantee

Under each hypothesis the hidden frame is independent of the history and every triple carries the same signed invariant. The reset boundary leaves the receiver with only a classical transcript at the next round. Conditional on any given history, its quantum starting state can be prepared from that history and fresh randomness, and is therefore part of a new first-stage instrument common to both hypotheses. The KL chain rule now bounds the divergence of the full $`N`$-round transcript by $`(2048/9)Nh^2r_1r_2/d^2`$.

An estimator with error at most $`\varepsilon`$ and failure probability at most $`\delta`$ under each source distinguishes $`+h`$ from $`-h`$ by its sign because $`h=2\varepsilon`$. Any uniform guarantee over deterministic admissible preparations also holds after averaging over the hidden Haar draws. If $`p`$ and $`q`$ are the two probabilities of declaring a positive sign, then $`p\ge 1-\delta`$ and $`q\le\delta`$. Data processing and binary relative entropy give

```math
D_{\rm KL}(p_{\rm full,+}\Vert p_{\rm full,-})
\ge (1-2\delta)\log\frac{1-\delta}{\delta}.
```

For $`0<\delta\le 1/3`$ this is at least a constant times $`\log(1/\delta)`$. Combining the last two bounds proves

```math
N=\Omega\left(\frac{d^2}{r_1r_2\varepsilon^2}\log\frac{1}{\delta}\right)
```

for $`0\le k_1,k_2\le n`$ and $`0<\varepsilon\le1/64`$. The proof allows arbitrary transient ancillas and unlimited classical history. Its information bound depends on the product of the two retained dimensions.

For Schur–Weyl duality and permutation operators, see [Watrous, *The Theory of Quantum Information*, Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf).
