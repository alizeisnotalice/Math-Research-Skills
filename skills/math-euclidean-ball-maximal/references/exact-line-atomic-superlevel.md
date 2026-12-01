# Exact strict superlevel set for finite atoms on the line

`scripts/exact_line_atomic_superlevel.py` computes the whole set
\(\{x:M_B^c\mu(x)>\tau/2\}\) for positive rational atoms on \(\mathbb R\).
It first merges coincident positions.  If a witnessing open interval captures
atoms indexed from \(i\) through \(j\) after sorting, those atoms are a
contiguous block.  Writing their mass as \(m_{ij}\), a center works precisely
when

\[
 x_j-m_{ij}/\tau < x < x_i+m_{ij}/\tau .
\]

The program enumerates these \(O(N^2)\) blocks, retains their nonempty open
intervals, and forms their union.  Intervals meeting only at one endpoint are
reported as separate open components because the endpoint itself is absent.
The reported Lebesgue measure and normalized weak quotient are exact rationals.

An optional query list is checked independently.  At a query point the checker
groups atoms at equal distance, includes every atom in a tied distance shell,
and tests the strict inequality for each radial infimum.  A source atom at the
query point is handled using arbitrarily small open balls.

Run the two examples.

```sh
python3 -B scripts/exact_line_atomic_superlevel.py --input examples/exact-line-atomic-superlevel-separated.json
python3 -B scripts/exact_line_atomic_superlevel.py --input examples/exact-line-atomic-superlevel-merged.json
```

The first returns the two components \((-1/2,1/2)\) and \((3/2,5/2)\), and
shows that the equidistant midpoint is excluded when equality holds.  The
second verifies that repeated input positions are merged before block search.

Melas computed the sharp centered Hardy--Littlewood weak constant on the real
line in [*The best constant for the centered Hardy--Littlewood maximal
inequality*, Annals of Mathematics 157 (2003), 647--688](https://doi.org/10.4007/annals.2003.157.647).
This checker independently establishes only the finite atomic interval formula
above.  It neither proves that sharp constant nor applies to arbitrary measures
or higher dimensions.
