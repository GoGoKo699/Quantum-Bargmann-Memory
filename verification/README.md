# Reproduce the finite-dimensional checks

From the repository root, use Python 3.10 or newer.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_bargmann_memory.py
```

The script uses a fixed seed for the random instruments and requires no source data, network access, or quantum hardware.

| Check | Scope |
| --- | --- |
| Endpoint scores | The signed Pauli score for zero carryover and the orientation of two buffer controlled swaps. The ordered qubit states $\lvert 0\rangle$, $\lvert +\rangle$, and $\lvert +i\rangle$ give a signed trace of $+1/4$. Conjugating all three states reverses the sign. |
| Projection and twirl | For ambient dimensions 2, 4, and 8, compute the symmetric and asymmetric attenuation coefficients and the rank of the asymmetric pass projection. Check both choices of the smaller-gap endpoint and compare the pinched score with its two-state conditional measurements. At dimensions 2 and 4, evaluate the twirl independently by projecting onto the six permutation operators. |
| Adaptive converse | At ambient dimensions 2, 3, and 4, verify the orientation contrast and the lower spectral bound for the twirled depolarized sources. Exercise complete two-stage adaptive Kraus instruments, subsequent POVMs, the branchwise weighted trace identity, the product bound in both memory dimensions, and the resulting bound on transcript chi-squared divergence. A separate rank-deficient branch exercises the pseudoinverse. |

These finite, floating-point checks test the algebraic and circuit identities used in the analysis. The general parameter ranges and copy-complexity claims follow from the proofs in [science](../science/).
