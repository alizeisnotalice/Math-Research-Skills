# Terminal one-label surface echoes

OpenAI, *Termination for projective log canonical fourfolds with rational
boundary*, SHA-256
`8ac06a1f5c9a11c5b22ebdae27dd2c0b51d966e0aed19996713f7acafe737f0a`,
physical pp. 8--10, Lemmas 3.1--3.3.

At the generic point of a smooth surface lying in exactly one boundary label
of coefficient \(b\in[0,1)\) on an effective terminal fourfold pair, the
source identifies the exceptional valuations of log discrepancy strictly less
than two with the monomial orders

\[
 v_j(x)=j,\qquad v_j(t)=1,\qquad
 a(v_j;Y,\Theta)=1+j(1-b)<2.
\]

The exact script `check_terminal_surface_echoes.py` enumerates this finite
list and verifies a supplied complete claim. It uses exact rational arithmetic
and rejects a boundary value or a listed order at the threshold two.

```bash
python3 scripts/check_terminal_surface_echoes.py examples/terminal-surface-echoes-positive.json
python3 scripts/check_terminal_surface_echoes.py examples/terminal-surface-echoes-rejected.json
```

The source derives the local chart and exhaustiveness using terminality,
principalization, an SNC resolution, and its zero-error monomial valuation
description. Those geometric facts are supplied attestations here. This
component does not detect terminality, construct a log resolution, find all
centers, establish MMP termination, or cover the finite exceptional list away
from the stated one-label smooth surface locus.

## Fixed source

- Physical pp. 8--10. Lemmas 3.1--3.3 give the SNC discrepancy formula,
  finite low-discrepancy list, and the one-label surface classification. SHA-256
  `8ac06a1f5c9a11c5b22ebdae27dd2c0b51d966e0aed19996713f7acafe737f0a`.
  [Pinned manuscript](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Termination-for-projective-log-canonical-fourfolds-with-rational-boundary-September-24-2026/paper.pdf)
