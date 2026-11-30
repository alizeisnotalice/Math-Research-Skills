# Alternating placement projection gate

Source: *Conditional coordinate sweeps and analytic transfer*, SHA-256
\`50b927834abd484c8602aa21111ad7f2ff161035c8309c41fc39484481cc8adb\`,
physical pp. 4, 6--9. The pinned source is
[the authors' PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026/main.pdf).

This is a finite representation gate, not a generic conditional-kernel
contraction. Let \(M\) be the number of free slots, let \(k\geq1\), and let
\(\lambda\vdash M\) have \(\lambda_1=M-k\). For a proper subset
\(A\subsetneq[k]\), put \(a=|A|\). If the corresponding alternating-kernel
term has been independently shown to factor through the representation on
\(a\)-placements, then its output contains only \(S_M\)-types \(\sigma\)
with \(\sigma_1\geq M-a\). Since \(a<k\),
\[
  \lambda_1=M-k<M-a,
\]
so the central orthogonal projection onto \([\lambda]\) annihilates that
term. Consequently, after projection only the \(A=[k]\) term of the
alternating kernel can survive. For the column case, apply exactly this test
to \(\lambda'\) after the sign twist.

The source uses this at its equation (8), where the proper terms are pullbacks
from \(|A|\)-placement spaces; it then bounds the surviving full term by
\(\lVert Q\rVert_{\mathrm{HS}}\). The script
\`tools/alternating_placement_projection_gate.py\` checks the finite strict
inequalities and requires an explicit attestation that *every* proper subset
(not merely one subset of each cardinality) has the factorization, alongside
coverage of cardinalities \(0,\ldots,k-1\). It cannot verify the pullback
factorization, conditional path law, line-comparison estimate, or the later
analytic transfer.

Example accepted finite boundary certificate:

\`\`\`sh
python3 tools/alternating_placement_projection_gate.py \\
  --free-slots 64 --tracked 5 --channel row --target-boundary 59 \\
  --factor-through-subset-sizes 0,1,2,3,4 \\
  --all-proper-subset-factorizations-verified
\`\`\`

Changing the target boundary, omitting one proper subset cardinality, or
claiming the gate without the external factorization premise must be treated
as a rejection, not as a weakened mixing result.
