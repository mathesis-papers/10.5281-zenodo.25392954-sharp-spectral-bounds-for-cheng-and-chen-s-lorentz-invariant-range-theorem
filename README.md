# Sharp spectral bounds for Cheng and Chen's Lorentz-invariant range theorem

**Authors:** Haobo Ma, Wenlin Zhang

We extend Cheng and Chen's range theorem (arXiv:2605.19530v3, 25 November 2026, Section 3.3, Theorem 25, p. 15), which settles their Conjecture 24 (arXiv:2605.19530v1, 19 May 2026, and v2, Section 3.3, p. 14 in both versions) that the odd-qubit Lorentz invariant I_rho has range [-1/2,0]. At a fixed spectrum, pairing neighboring eigenvalues in decreasing order maximizes -I_rho, and pairing opposite ends minimizes it. Every intermediate value occurs. At fixed purity P = Tr rho^2 in dimension d, the sharp bounds are max{0,2/d-P} <= -I_rho <= min{P,1-P}.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25392955](https://doi.org/10.5281/zenodo.25392955)
- Concept DOI: [https://doi.org/10.5281/zenodo.25392954](https://doi.org/10.5281/zenodo.25392954)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [cheng-chen-lorentz-invariant-range](https://mathesis-omega-research.apps.chrono-ai.fun/papers/cheng-chen-lorentz-invariant-range?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp spectral bounds for Cheng and Chen's Lorentz-invariant range theorem. Mathesis, version 2. https://doi.org/10.5281/zenodo.25392955

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306) | No public receipt |
| Proposition (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
