# Rational logarithm bounds

Use `scripts/rational_log_bounds.py` to bound natural logarithms on \([1,2]\), natural logarithms of positive integers, or base-two logarithms of positive rationals. The library returns closed intervals with exact `Fraction` endpoints.

For \(u\in[1,2]\), set \(t=(u-1)/(u+1)\). Then \(\log u=2\sum_{j\ge0} t^{2j+1}/(2j+1)\). With \(N\ge1\) terms the omitted sum is between zero and
\[
\frac{2 t^{2N+1}}{(2N+1)(1-t^2)}.
\]
Use an exact power of two to put a positive argument into \([1,2)\). For a base-two logarithm, divide the normalized natural-log interval by the strictly positive interval for \(\log2\), then add the integer shift. An argument below one is treated by inversion and interval negation. Powers of two have exact singleton intervals.

The earlier Sondow certificate invokes the same natural-log bounds. To use the base-two bounds for a sum with signed rational coefficients, reverse the choice of endpoints for a negative coefficient. Increase \(N\) when the resulting interval intersects a decision threshold.
