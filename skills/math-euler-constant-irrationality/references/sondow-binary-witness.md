# R80 exact binary blocks for Todd-scaled Euler-constant approximants

This reference turns the R80 modular observation into a narrowly scoped, exact checker.  It imports the sibling R77 checker for the positive rational remainder interval; it does not reimplement or relax that construction.

## Infinite criterion

Let `T_L`, `A_L`, and `U_L = T_L A_L` be the R77 Todd-scaled approximant, and set

\[
r_L=T_{L+1}/T_L=\prod_{p-1\mid L+1}p,\qquad
K_L=\lceil\log_2 r_L\rceil .
\]

For a rational `U_L=u/d` with `d>0`, reduce `y=u mod d` to `0 <= y < d`.  With nearest integers defined by `Z(x)=floor(x+1/2)`, bit `j` is odd precisely when

\[
d\leq4(2^{j-1}u\bmod d)<3d.
\]

Consequently the block through any exact depth `D` is nonempty precisely when

\[
d\leq2^{D+1}y<(2^{D+1}-1)d.
\]

The left endpoint is included and the right endpoint is excluded.  The checker tests the per-bit rule and this one-shot half-open rule against each other using integer arithmetic.

**Theorem (R80 criterion).** Euler's constant `gamma` is irrational if and only if the block at the variable depth `D=K_L` is nonempty for infinitely many `L`.

For the forward direction, rational `gamma` makes `T_L gamma` integral eventually while the R77 positive error tends to zero fast enough that all relevant rounded bits are even.  Conversely, if the variable blocks are eventually empty, the adjacent rounded integers obey the exact Todd recurrence eventually, hence their quotients by `T_L` stabilize to `gamma`.  This is an infinite-quantifier statement.  Neither a positive nor a negative output at one degree proves irrationality or rationality.

## What a finite positive result certifies

R77 returns strict rational bounds

\[
0< T_L(\gamma-A_L)<E_L.
\]

If bit `j` is odd and the checker verifies `2^(j-1) E_L < 1/4`, then it certifies that `2^(j-1) T_L gamma` is not an integer.  This is a valid finite nonintegrality statement about that *scaled value*.  It must not be relabelled as a proof that `gamma` is irrational: a nonintegral rational number can satisfy it too.

The script recomputes the R77 construction and requires its lower and upper scaled-error bounds to satisfy `0 < lower < upper` before it emits this conditional finite certificate.

## Why the depth must vary

No fixed number of bits can replace the theorem.  For example, with Todd multipliers one can take

\[
x=\sum_{q\geq1}T_{12q}^{-1}.
\]

The multiplier jump across a multiple of 12 contains
`2*3*5*7*13 = 2730`.  The tail estimate gives, for every `L`, a fractional part smaller than `1/[2730(1-2^-12)]`, which is below `2^-11`.  Thus the first ten rounding bits of `T_L x` are all even although `x` is irrational.  The variable depth responds to the changing jump and is essential to the theorem.

## Inputs and examples

`scripts/check_sondow_binary_witness.py` accepts a JSON object with:

* `mode: "sondow_binary_witness"` and `method: "r80_todd_scaled_binary_v1"`;
* `degree` in `40..512` and `start=floor(3*degree^2/20)`;
* optional `bit_depth: "auto"` (the theorem's `K_L`) or a positive exact depth at most `K_L`;
* optional `expected` assertions for regression checks.

The `l96` example is a finite false block and `l98` is a finite true block.  They are intentionally paired: a finite false block does not refute the infinite criterion, and a finite true block does not settle irrationality.

## Source record

The R80 source revision was `66fba9a5214531438de6228d06172c29fc28164a`.  SHA-256 values of the checked source artifacts were:

* `rounds/080.md`: `fdf3e0bfe4e145aed938085abeec931ad56654521d4e7da6f1eba8f3941527e4`
* `proofs/sondow-binary-witness.md`: `78855ca6a46ecaa0eb233a6a6bef2ee8f1a11e27fdc2e99408db61f4c53be616`
* `computation/formal/sondow_binary_witness.py`: `d792cd4db1d374b205dd15da6ae3d2405cf21e99bbf13c41cbf7e7edea2d07f9`
* `computation/formal/sondow_binary_witness.json`: `a5b2ccb055e04fba57ceca7952e92eca132ac19847f037f1b86fd66e167ad496`

The pinned original R80 verifier was executed and its stdout compared byte for byte with the recorded JSON artifact above.  This checker's own self-test covers 10,080 signed rational/depth cases, including explicit inclusion and exclusion at the two half-open endpoints; the two supplied R77-backed examples then exercise one finite false and one finite true block.
