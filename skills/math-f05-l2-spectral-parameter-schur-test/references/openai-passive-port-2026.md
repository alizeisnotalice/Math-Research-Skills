# Passive port Schur interface

Scoped reference. *Pure-Point Spectrum for the Two-Dimensional Anderson Model
at Every Positive Disorder* (OpenAI, 23 Sep 2026), SHA-256
`17487e3a2720b36fd7970cb6027726d8a21843bded4e1156ba998902ed96c098`,
78 physical pages. The locally checked pages are 5--7. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/paper.pdf).

## Exact finite construct retained here

Physical p.5, Lemma 3.1: for an invertible passive finite matrix `L`, with
`W=-Im L >= YY^T` and `G=L^{-1}`, the port compression obeys
`||Y^T GY|| <= 1`; the stated Schur complements remain passive when their
block is defined. Physical p.6, (3.6): closing a block has the rational
parameterization `S_z=A+T z(1-zB)^{-1}T^T`, with `z=(w+i)/(w-i)` in the
single real closing-value convention. Physical p.7, Lemma 3.3: for one port,
`S_z=A+gamma uu^T`, `gamma=z/(1-zb)`, and the centered real datum has the
exact energy-difference identity displayed in its proof. Conditional averaging
gives `E[Q_{S_z}] <= Q_S+2|E[gamma]|M_a` under its listed non-atomic
exceptional-set condition; the `|b|=1` case is separately zero-error.

`scripts/check_passive_port_averaging.py` is an exact-rational replay of only
the real symmetric two-port, zero-conditional-mean specialization of that
identity. It checks the scattering block and Cayley/closure algebra, but does
not construct `L`, prove passivity/absorption, treat a nonzero mean, or imply
any localization statement.

Use the cited construct only with an explicitly finite port set, stated
absorptions, invertible block, and declared averaging/closing parameters. The
reference supplies no stand-alone localization or pure-point-spectrum
conclusion.
