# Estimators for two memory cuts

An ordered triple $`\rho,\sigma,\tau`$ arrives one register at a time, each on $`n\ge1`$ qubits. Write $`d=2^n`$ and $`r_i=2^{k_i}`$, where $`0\le k_i\le n`$. After processing the first and second slots, at most $`k_1`$ and $`k_2`$ qubits, respectively, may remain coherent. The circuit may retain classical outcomes and use fresh local work qubits during any slot. It resets all coherent workspace at the end of the triple. Each triple is a product input and the target $`\theta=\operatorname{Im}\operatorname{Tr}(\rho\sigma\tau)`$ is common to all triples. The states may change between triples. Take $`0<\varepsilon\le1/64`$ and $`0<\delta\le1/3`$.

For dimension $`h`$, define the left cyclic permutation $`V_h|a,b,c\rangle=|b,c,a\rangle`$ and its two Hermitian components

```math
R_h=\frac{V_h+V_h^\dagger}{2},\qquad H_h=\frac{V_h-V_h^\dagger}{2i}.
```

Then $`\operatorname{Tr}[H_d(\rho\otimes\sigma\otimes\tau)]=\theta`$. A Hadamard test prepares a control in $`|+\rangle`$, applies a register SWAP between slots 1 and 2 controlled on $`|1\rangle`$, discards the first register, and carries the second register and the control into slot 3. It applies another controlled SWAP between the carried register and slot 3. The controlled branch implements $`V_h`$. Measuring $`X`$ on the control gives $`R_h`$ and measuring $`Y`$ gives $`H_h`$. Discarding the retired register after the first SWAP commutes with all later operations.

## Common random partition

At the start of a triple, sample one uniform $`n`$-qubit Clifford and apply the same circuit to each arriving input. To retain a block of dimension $`g`$, measure the upper $`n-\log_2 g`$ qubits of each register in the computational basis. Give the triple score zero unless all three labels agree. At each slot the decision to continue can use all labels already recorded. The product state in a matching block is left unnormalized in the expectation, so the estimator counts all incoming triples, including rejected ones.

Let $`\Omega_g`$ be the Clifford twirl of the projector onto all three labels agreeing. The Clifford group is an exact unitary 3-design, so its action on these three registers agrees with the Haar twirl. By Schur–Weyl duality the twirl of the matching-label projector is scalar in each of the symmetric, mixed, and antisymmetric $`S_3`$ sectors. Its eigenvalues are the corresponding ratios of the dimensions at $`g`$ and $`d`$, times the number $`d/g`$ of blocks. The symmetric sector has the largest ratio. Consequently

```math
\|\Omega_g\|_\infty=\frac{(g+1)(g+2)}{(d+1)(d+2)}.
```

This is an upper bound on the probability that all labels agree for every product input. The mixed-sector ratio, including the $`d/g`$ blocks, is $`(g^2-1)/(d^2-1)`$. Only the mixed sector contributes to $`H_d`$.

Random subspace projection and selection on equal labels are due to [Liu, Tura, and Knörzer](https://arxiv.org/html/2606.20238v1). The two carryover constraints determine which measurement we perform on a matching block.

## Equal caps with coherent carryover

If $`k_1=k_2=k\ge2`$, use a block of dimension $`g=2^{k-1}`$ and run the $`H_g`$ Hadamard test. The carried register has $`k-1`$ qubits and the control adds one. Give a matching triple its raw $`Y`$ outcome and every other triple zero. Divide by $`\gamma=(g^2-1)/(d^2-1)`$ to obtain the estimate from a single triple. The mixed-sector ratio gives $`\mathbb E[\text{raw score}]=\gamma\theta`$.

For the normalized score $`W`$, $`|W|\le(4/3)d^2/g^2`$ and $`\mathbb E[W^2]\le(16/3)d^2/g^2`$. These follow from $`\gamma\ge 3g^2/(4d^2)`$ and $`\|\Omega_g\|_\infty\le 3g^2/d^2`$ for $`g\ge2`$.

## Equal caps of zero or one qubit

Use $`g=2`$ and sample uniformly from the six permutations of the Pauli axes $`X,Y,Z`$. Measure the surviving qubit in each slot in the corresponding Pauli basis, independently of the other quantum registers. Use raw score $`3/2`$ times the sign of the axis permutation times the product of the three $`\pm1`$ Pauli outcomes if the three projection labels match. The Pauli expansion of $`H_2`$ is

```math
H_2=\frac14\sum_{a,b,c\in\{X,Y,Z\}}\epsilon_{abc}\,a\otimes b\otimes c.
```

This uses no coherent carryover. Normalize by $`3/(d^2-1)`$, the mixed-sector ratio for $`g=2`$. The normalized score satisfies $`|W|\le d^2/2`$ and $`\mathbb E[W^2]\le 3d^2`$.

## Unequal cuts

Let $`r_{\min}=\min(r_1,r_2)`$ and $`r_{\max}=\max(r_1,r_2)`$. Factor the matching block into subsystems of power-of-two dimensions $`p`$ and $`q`$, with $`g=pq`$. If $`r_{\min}\le2`$, use $`p=1`$ and $`q=r_{\max}`$. Otherwise use $`p=r_{\min}/2`$ and $`q=r_{\max}/r_{\min}`$. In both cases $`q\ge2`$ and $`g\le d`$.

- On the $`p`$ subsystem of every slot, run the $`R_p`$ Hadamard test. Denote its $`X`$ outcome by $`x`$. If $`p=1`$, take $`x=1`$ with no control or gates.
- For the $`q`$ subsystem choose the adjacent pair separated by the larger cut. The singleton is slot 1 if the larger cut is between slots 2 and 3, and slot 3 if the larger cut is between slots 1 and 2. Measure the singleton in the computational basis and retain its label $`a`$ classically.
- Retain the first $`q`$ register of the pair until the other register arrives. With a reversible comparator, compute an orientation bit with value 1 for descending order and 0 for ascending or equal labels. Swap the registers controlled by this bit. Measuring the two sorted registers returns $`u\le v`$. Measure the orientation bit in the $`Y`$ basis to get $`y`$. When $`u=v`$ the score is zero. Otherwise, use raw score

```math
\frac{x y}{2}\bigl(\mathbf{1}_{a=v}-\mathbf{1}_{a=u}\bigr)
```

if the three projection labels agree, and zero otherwise. The pair measurement is the same for all singleton labels, so the singleton may arrive after the pair has already been measured.

At fixed $`u<v``, the comparator and controlled swap map $`|u,v\rangle`$ and $`|v,u\rangle`$ to the same sorted labels and orientation states $`|0\rangle`$ and $`|1\rangle`$. In this orientation basis, projecting the singleton of $`H_q`$ onto $`|a\rangle`$ restricts the pair observable to $`-Y/2`$ for $`a=u`$, $`+Y/2`$ for $`a=v`$, and zero otherwise. This sign applies whether the singleton is slot 1 or slot 3, using the left-cycle convention above. Thus the raw observable inside a matching block is $`O=R_p\otimes D(H_q)`$, where $`D`$ is computational-basis dephasing on the singleton of the $`q`$ subsystem.

The small cut retains only the $`p`$ subsystem and its control when $`p>1`$. The large cut also retains one $`q`$ subsystem. If $`p=1`$, these two retention dimensions are $`1`$ and $`q`$. Otherwise, they are $`2p`$ and $`2pq`$, respectively. Both choices satisfy the given memory limits. Temporary comparator qubits are used entirely within one slot.

### Normalization

The block observable is Hermitian and changes sign under transpose in the computational basis. The Clifford twirl of the direct sum of these observables over matching blocks is in the permutation algebra, and it still changes sign under transpose because the equivalent Haar twirl commutes with transpose. The only such direction in the Hermitian permutation algebra for three slots is $`H_d`$. Its coefficient is therefore the Hilbert–Schmidt overlap divided by $`\operatorname{Tr}(H_d^2)`$.

Use $`H_{pq}=H_p\otimes R_q+R_p\otimes H_q`$, $`\operatorname{Tr}(H_pR_p)=0`$, and

```math
\operatorname{Tr}(R_p^2)=\frac{p^3+p}{2},\qquad
\operatorname{Tr}\bigl[D(H_q)^2\bigr]=\frac{q(q-1)}{2},\qquad
\operatorname{Tr}(H_d^2)=\frac{d(d^2-1)}{2}.
```

For the middle identity, each unordered pair $`u<v`$ contributes two singleton choices and a two-dimensional pair subspace on which the eigenvalues are $`\pm1/2`$. The resulting normalization is

```math
\gamma_{p,q}=\frac{(d/pq)\operatorname{Tr}(H_{pq}O)}{\operatorname{Tr}(H_d^2)}
=\frac{(p^2+1)(q-1)}{2(d^2-1)}.
```

The expectation of the raw score is $`\gamma_{p,q}\theta`$.

### Variance

The asymmetric score is nonzero only on the matching projection blocks and on the sorted-label subspaces with distinct labels and the singleton equal to one of them. In each matching block the support projector has rank $`2p^3q(q-1)`$. Over all matching blocks it has rank $`2dp^2(q-1)`$. For a positive operator $`T`$, its Haar twirl satisfies $`\|\mathrm{Twirl}(T)\|_\infty\le\operatorname{Tr}(T)/m_d`$, where $`m_d`$ is the smallest nonzero multiplicity space dimension for the irreducible $`S_3`$ blocks, or equivalently the smallest dimension of an appearing irreducible $`U(d)`$ representation in the tensor cube. In each block the twirl is identity on that space tensored with the partial trace divided by the dimension, and the norm of a positive matrix is bounded by its trace. The dimensions are $`d(d+1)(d+2)/6`$, $`d(d^2-1)/3`$, and $`d(d-1)(d-2)/6`$, omitting the last one for $`d=2`$. For $`d=2^n\ge2`$ each nonzero dimension is at least $`d^3/16`$.

The probability of nonzero score is at most $`32p^2(q-1)/d^2`$. Dividing the raw score, whose absolute value is at most $`1/2`$, by $`\gamma_{p,q}`$ gives $`|W|\le 2d^2/(p^2q)`$ and $`\mathbb E[W^2]\le64d^2/(p^2q)`$.

## Combining triples

Put $`D=d^2/(r_1r_2)`$. The three estimators satisfy $`\mathbb E[W]=\theta`$, $`|W|\le8D`$, and $`\mathbb E[W^2]\le256D`$. In the asymmetric case use $`p^2q\ge r_1r_2/4`$. Fresh independent Clifford and Pauli choices give the same conditional expectation and second-moment bounds for each triple even if the inputs vary between rounds, provided the current inputs are independent of the fresh measurement randomness conditional on the past. With $`|W-\theta|\le9D`$, the bounded-increment Bernstein inequality applied to the average gives error at most $`\varepsilon`$ with probability at least $`1-\delta`$ when

```math
N=\left\lceil520D\,\varepsilon^{-2}\log(2/\delta)\right\rceil
```

triples are consumed. The circuit and its cost are detailed in [Resources](resources.md).
