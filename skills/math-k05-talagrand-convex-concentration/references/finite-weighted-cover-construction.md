# Finite biased-product cover construction

The program implements a finite instance of the high-degree, sampled-pair and residual-union mechanism in physical pp. 3–5, Lemma 2.1 of *Talagrand’s discrete-convexity conjecture*. The finite instance uses caller-chosen parameters to make enumeration possible. The paper uses \(h\ge64\) and its own analytic estimates to bound the cost uniformly. [Source and hypotheses](wave4-combinatorics2-discrete-cover.md)

For a finite uniform edge family \(H\), an event set is in the target when it contains at least \(m\) distinct edges. The cost of a generator \(I\) is \(\rho^{|I|}\). Put every subset with weighted degree above the input threshold into \(C_0\). Any target set avoiding \(C_0\) contains at least \(m\) regular edges. For a regular \(m\)-subset of edges, a chosen ordered pair gives a generator contained in its union. If no pair is chosen, add the full union. This covers the event for every set of pair choices. The set of union generators is deduplicated when evaluating actual cost.

To select pairs deterministically, start with the paper's independent Bernoulli experiment with pair probability \(\pi\). Count every selected ordered pair and every unhit regular \(m\)-subset with multiplicity for a cost upper bound. Each unresolved \(m\)-subset with \(k\) remaining pair decisions contributes its union cost times \((1-\pi)^k\). For the next pair compare the two exact conditional costs and choose the smaller. Their average with weights \(\pi,1-\pi\) equals the current bound. The cover's terminal cost can thus only be smaller than or equal to the initial expected upper bound.

~~~sh
python3 -B scripts/check_weighted_exceptional_cover.py examples/finite-exceptional-cover.json
~~~

The implementation uses exact rational comparisons. It enumerates ordered pairs and regular \(m\)-subsets explicitly and is meant for small edge families. For the full source theorem retain the density, thresholds, weighted-degree estimate and subsequent product-measure argument.
