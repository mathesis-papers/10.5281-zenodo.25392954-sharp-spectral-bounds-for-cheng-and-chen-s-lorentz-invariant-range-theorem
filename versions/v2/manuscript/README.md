# Sharp spectral bounds for Cheng and Chen's Lorentz-invariant range theorem

Haobo Ma and Wenlin Zhang. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Build the note with `tectonic note.tex` using Tectonic 0.17.0, or run `pdflatex note.tex` twice. The bibliography is included in the source.

The linked Lean declaration gives the unrestricted range equality for odd-qubit positive-semidefinite complex matrices of trace one. The note gives written proofs of the spectral and purity bounds, endpoint descriptions and exact ranges at every rank. [Lean declaration](https://github.com/the-omega-institute/trureturing/blob/d73267bacb7cde6604fdaee3818fa517d9ced843/D5/S3/Quantum/Entanglement/Lorentz/ChengChenLorentzInvariantRange.lean#L306)

Run `python3 verify.py` for exact rational checks on finite families in dimensions 2, 8 and 32. The checks compare direct trace evaluation with eigenbasis overlap and test the spectral endpoints and the purity bounds.
