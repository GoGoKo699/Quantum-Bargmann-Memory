# Scientific account

The imaginary part of an ordered multivariate trace reveals orientation. The full cyclic-permutation measurement accesses it directly. This account determines the price in samples when only a limited number of qubits can move from one arriving state to the next.

1. [Model and theorem](model.md) defines the native input registers, target, allowed operations and resource promises.
2. [Estimators](estimators.md) gives the signed observable, the Clifford projection and the balanced and unequal-budget circuits.
3. [Converse](converse.md) bounds the per-round statistical information for arbitrary adaptive instruments with the two prescribed memory budgets.
4. [Resources and interpretation](resources.md) accounts for input consumption, gates, workspace, measurement, classical decisions and confidence.

The constructive and converse arguments meet at the same resource, the product of the dimensions of the two registers carried across arrivals. In the circuit, sharing a block label makes a cycle visible. The part of the block that fits only the larger gap participates in a joint measurement of two adjacent arrivals. In the converse, a rank restriction from each gap independently limits the surviving signed interference after averaging over the input frame.

The result treats exact ideal gates, independent input triples and a quantum reset at triple boundaries. Fresh hidden common frames within this input family witness the minimax lower bound. The [verification route](../verification/README.md) checks finite matrix identities and circuit scores. The estimator and converse pages give the dimension-independent analytical arguments.
