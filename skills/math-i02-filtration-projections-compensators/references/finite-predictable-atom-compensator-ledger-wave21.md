# Finite predictable-atom compensator ledger

Source. Philip Kennerberg, `Stability of compensator integrals and nonlinear
operators under canonical p-th power variation convergence`, arXiv:2605.11783v3,
SHA-256 `f7f35197558f4bf697497bfac3fd9ba41b2cfabe822183f76266901b082f6a25`.
The locally archived v3 has 84 physical pages. Definition 4.1 and Theorem 4.2
are on pp. 8--9, the deterministic-time construction is on pp. 9--11, and
the atomwise split is equation (7.19) on pp. 70--71.

`check_finite_compensator_atom_ledger.py` verifies a finite deterministic
predictable-atom calculation over exact rational data. At every supplied atom
it evaluates

\\[
 (f_n*\\nu_n-f*\\nu)(\\{s\\})
 =((f_n-f)*\\nu)(\\{s\\})+
 (f_n*(\\nu_n-\\nu))(\\{s\\}).
\\]

It also checks caller-certified common filtration, local finite variation,
LG0, LU and JC gates, their finite mark-grid inequalities, and all three
Definition 4.1 tail barycentres. The output is the finite sum of p-th powers
of compensator increments and the two predictable p-energies.

~~~sh
python3 -B scripts/check_finite_compensator_atom_ledger.py \\
  examples/finite-compensator-atom-saturation.json
python3 -B scripts/check_finite_compensator_atom_ledger.py \\
  examples/finite-compensator-atom-split.json
python3 -B scripts/check_finite_compensator_atom_ledger.py \\
  examples/finite-compensator-atom-bep-rejected.json
~~~

The first case follows the finite deterministic-time pattern from the source
with p=3, mark 4 and mass 1/64. Its predictable p-energy is 1, its
compensator p-variation is 1/64, and its BEp inequality is an equality. The
second case exhibits both terms in the displayed split. The third case breaks
BEp.

This check does not construct predictable compensators, verify canonical
p-variation convergence, prove LG0/LU/JC from finite tables, or infer
convergence in probability or a ucp statement. The source theorem retains all
of those process-level hypotheses. [arXiv record](https://arxiv.org/abs/2605.11783v3)
