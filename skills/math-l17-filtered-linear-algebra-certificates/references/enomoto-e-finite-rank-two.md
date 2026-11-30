# E-finite rank-two gate

Haruhisa Enomoto, *Characterizations of E-finite algebras and conjectures on brick-finiteness*, Hexagon `2611.01059v1`, 2026-11, local PDF SHA-256 `187e8ddcf4835b3c3c4dc01987e661eef0206ee2f6f4b99d1a8c453cbaff3fc3`. The checked public v1 TeX source contains the audited chain in Section 8: Lemmas 8.1--8.2, Proposition 8.3, and Theorem 8.4. [Author record](https://haruhisa-enomoto.github.io/papers/e-finite-characterizations/) · [fixed version](https://hexagonmath.org/2611.01059v1)

## Audited result and proof boundary

For a finite-dimensional algebra \(\Lambda\) over **any field** with rank
\(n\leq2\), Theorem 8.4 states

\[
 \Lambda\text{ E-finite}\quad\Longleftrightarrow\quad
 \Lambda\text{ brick-finite}\quad\Longleftrightarrow\quad
 \Lambda\text{ \(\tau\)-tilting finite}.
\]

Here rank means the number of isomorphism classes of simple right modules.  It
does not mean vector-space dimension, number of quiver vertices before proving
basicness, or the rank of a Cartan matrix.

The nontrivial rank-two part of the proof is more useful than a bare
equivalence.  Write \(P_1,P_2\) for the indecomposable projectives and, for
two-term complexes, set

\[
 e(V,W)=\dim_k\operatorname{Hom}_{K^b(\operatorname{proj}\Lambda)}(V,W[1]).
\]

For primitive endpoint vectors \(v,w\), let \(\operatorname{SB}_j(v,w)\)
be the Stern--Brocot mediants through depth \(j\): it inserts \(v+w\) and
then recurses on both adjacent sectors.  It has at most \(2^j-1\) vectors.
Proposition 8.3 gives the following finite, reusable admission criterion:

\[
\begin{aligned}
x&=\dim_k\operatorname{Hom}_\Lambda(P_2,P_1),\\
y&=\dim_k\operatorname{Hom}_\Lambda(P_1,P_2),\\
\operatorname{SB}_x([P_1],-[P_2])\cup
\operatorname{SB}_y([P_2],-[P_1])&\subseteq\Sigma(\Lambda)
\quad\Longrightarrow\quad
\Sigma(\Lambda)=K_0(\operatorname{proj}\Lambda)_\mathbb R.
\end{aligned}
\]

Consequently there are at most \(2^x+2^y+2\) basic two-term silting
complexes.  This criterion is a way to establish E-finiteness directly, rather
than an instruction to assume it.  It requires at most \(2^x+2^y-2\)
specified mediant membership checks.

### Exact proof obligations for that criterion

For every required mediant, exhibit a two-term **presilting** complex with the
stated class.  A candidate `g`-vector, a module name, or a numerical fan plot
is not membership in \(\Sigma(\Lambda)\).  For a finite-dimensional presented
algebra, a valid finite certificate gives the two projective terms and
differential and computes exactly
\(\operatorname{Hom}_{K^b}(Z,Z[1])=0\), together with its class.

The checked proof chain is deliberately narrow.

1. Lemma 8.1: if presilting `E,L` have \(e(E,L)=0\),
   \(e(L,E)=j>0\), and a presilting mediant `Z`, then the two child sectors
   retain the forward vanishing and both reverse E-invariants are at most
   \(j-1\).  Its proof uses a universal-extension triangle, then internal
   rigid-terms/pencil lemmas to transfer the inequalities to any mediant
   representative.
2. Lemma 8.2 inducts on `j`; it needs every Stern--Brocot mediant through
   depth `j` to be in \(\Sigma(\Lambda)\).  It returns at most \(2^j\)
   sectors, each inside a silting cone.
3. Proposition 8.3 applies this to the two mixed quadrants.  The positive and
   negative quadrants are the projective and shifted-projective cones.  Thus
   all four quadrants are covered.

For the forward direction of Theorem 8.4, E-finiteness supplies all integral
mediants.  The final conversion from a finite fan to brick-finiteness also
uses the paper's earlier Theorem 3.1 and Corollary 3.2 (each brick is stable at
an integral weight under the `K0-Hom` condition), Proposition 2.3 (the stable
category in a cone face is \(\mathcal J(U)\)), and Lemma 2.1 (that category
has finitely many simples).  The reverse `brick-finite => complete fan` cites
DIJ Theorem 1.4 and Asai's wall result.  These named external/internal inputs
were traced as dependencies; they were not independently reproved here.

## Minimal exact workflow

1. Prove that \(\Lambda\) is finite-dimensional over a specified field and
   list all simple right modules, obtaining rank `1` or `2`.
2. Compute `x,y` by exact linear algebra on projective Hom spaces.
3. Generate the two explicit finite Stern--Brocot lists and, for *every*
   vector on them, check an exact presilting witness with that class.
4. Invoke Proposition 8.3 for fan completeness, hence E-finiteness by the
   definition of \(\Sigma(\Lambda)\); use Theorem 8.4 only after recording
   this proof chain if the desired output is brick- or \(\tau\)-tilting
   finiteness.

Rank zero/one is separate: the proof uses respectively the trivial fan and
the two opposite projective rays.  Rank three or above, an infinite-dimensional
algebra, approximate Hom dimensions, or an incomplete mediant list is outside
this gate.  The planar-sector remark following Theorem 8.4 explicitly does
not supply the strict decrease needed to cover higher-dimensional fans.

## Exact \(\mathbb Q A_2\) witness

Take \(\Lambda=\mathbb Q Q\) for \(Q:1\to2\), with right projectives
\(P_1,P_2\).  Exact path-basis calculation gives
\(x=\dim\operatorname{Hom}(P_2,P_1)=1\) and
\(y=\dim\operatorname{Hom}(P_1,P_2)=0\).  The only required mediant is
\([P_1]-[P_2]=(1,-1)\).  The complex
\(Z=(P_2\xrightarrow{a}P_1)\), in degrees \((-1,0)\), has that class.
The exact Hom-complex quotient is one-dimensional modulo the span of its two
endpoint scalar actions, hence `e(Z,Z)=0`.  Proposition 8.3 therefore covers
the fan and bounds the number of basic two-term silting complexes by
\(2^1+2^0+2=5\).  This is checked using only rational arithmetic by

```sh
python3 scripts/check_enomoto_a2_rank_two.py
```

It certifies this displayed finite \(A_2\) calculation only; it is not a
general quiver or \(\tau\)-tilting decision procedure.
