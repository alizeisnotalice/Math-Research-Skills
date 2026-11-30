# Sixth-power Foulkes monotonicity

Source: OpenAI, *Foulkes' conjecture for the sixth symmetric power*, SHA-256 `6439c44d77b7de4bd1d9a3425a35e2f2ef2e21036609f77652167f95c8daa94d`, p. 4 Lemma 2.2 and pp. 20--21.

For six-part partition gap vectors `c,d` satisfying `6|w(c),6|w(d)`, the source states that `Q(c)>0` implies `Q(d+c)>=Q(d)`. Thus `Q(d+6e_i)>=Q(d)`, while `F(d+6e_6)=F(d)`. Apply it only after supplying a seed highest-weight occurrence and exact gap/divisibility conventions. It is not a plethysm calculator and does not replace the finite certificate tables or prove the injection theorem.

`scripts/check_foulkes_gap_closure.py` checks the finite input contract for one such
translation: six nonnegative gap coordinates, the two divisibility gates, and an explicitly
caller-supplied positive seed.  It then reports the target gap vector and the conditional
Lemma 2.2 conclusion.  It deliberately does not compute `Q`, `F`, a seed occurrence, or a
Foulkes--Howe injection.  The positive example uses the rectangular seed `6e_1`; the rejected
example fails the degree-divisibility gate.

## 固定来源

- 物理页 4, 20, 21。Lemma 2.2; finite-range completion SHA-256 `6439c44d77b7de4bd1d9a3425a35e2f2ef2e21036609f77652167f95c8daa94d`。[Foulkes' conjecture for the sixth symmetric power](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf)
