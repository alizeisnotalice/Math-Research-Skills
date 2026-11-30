# Truncated local tensor vanishing

The source is OpenAI, *Global Arthur Enhancements of Cuspidal Excursion Parameters*, 5 October 2026, pinned at `openai/math@3344da59991ed94f9ba711217b29c1d760badfa6`. The local original has SHA-256 `98c8561d3049c5b9ec55f39e980e1ec3a3b8b76adc1392ec4e5c3e71e83a50d4` and 69 physical pages. Lemma 8.4 and its proof are on physical p. 64.

For the finite model, let
\[
S=\mathbb Q[\varepsilon]/(\varepsilon^N),\qquad K=S^r,
\]
and let each `v_i` be multiplication by \(\varepsilon^{e_i}\), where \(1\le e_i<N\). The unique residue field is \(\mathbb Q\), and every `v_i` becomes zero after base change to it. Starting at `a`, the product through `b` is multiplication by \(\varepsilon^{e_a+\cdots+e_b}\). It is zero exactly when that exponent is at least `N`.

`certify_truncated_local_tensor_vanishing.py` checks this statement with exact integers and reports the first such `b` in the supplied finite list. It also checks that the preceding product is nonzero, so a claimed first zero is meaningful.

The source lemma works over a general noetherian ring with pseudo-coherent derived sources and bounded coherent targets. This checker only treats free modules over the stated Artinian principal local ring. It gives no effective bound for the source theorem, no global Arthur conclusion, and no test for the source's derived hypotheses outside this finite model.

Run it with:

```sh
python3 -B scripts/certify_truncated_local_tensor_vanishing.py \
  examples/truncated-local-tensor-vanishing-positive.json
```
