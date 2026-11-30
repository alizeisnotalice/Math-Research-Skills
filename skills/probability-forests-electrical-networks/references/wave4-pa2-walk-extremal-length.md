# Finite walk extremal length and traffic

Source: OpenAI, *Spectral convergence for critical FK--Ising planar maps*, SHA-256 `eeb5895c7058765f47abbbd62b52201464e8e6caad49ff88e49efec059ef48f4`, p. 20, (4.1)--(4.2), Lemma 4.1.

For a finite undirected multigraph and nonempty family `F` of finite walks, with edge traffic `tau_mu(e)=E_mu N_e(pi)`, the source states `EL_G(F)=inf_mu sum_e tau_mu(e)^2`, with finite-support laws sufficient. For walks between disjoint ports `A,B`, it states `EL_G(F_G(A,B))=R_eff^G(A,B)=(inf_{u|A=0,u|B=1} sum_e (d_eu)^2)^(-1)`. Keep edge occurrences, loops, port wiring, and the empty/disconnected conventions explicit; this does not imply spectral convergence.

The executable finite specialization is `scripts/certify_walk_extremal_length.py`.  Its JSON input names all vertices, unit-conductance edge occurrences (parallel edges and loops allowed), and disjoint nonempty port sets.  It solves the exact rational Dirichlet system and returns the source's
\[
 E^0_G(u)=\sum_e(d_eu)^2,\qquad R_{\rm eff}=1/E^0_G(u),
\]
with no factor `1/2`.  If the ports connect, it orients each nonzero unit-voltage current from lower to higher potential, decomposes the resulting acyclic flow into rational `A`--`B` paths, and verifies that the paths' aggregated edge traffic has squared sum `R_eff`.  If the ports are separated it returns energy `0` and resistance `infinity`, as in Lemma 4.1.

**Generator conversion.** For the degree-stationary simple walk on a multigraph with `n=|E|` edge occurrences, `mu(x)=deg(x)/(2n)` and `G_n=n(I-P)`, the companion FK walk convention gives
\[
 \langle u,G_nu\rangle_{L^2(\mu)}=\tfrac12\sum_e(d_eu)^2.
\]
Thus the present source's `E^0_G` equals `2\langle u,G_nu\rangle`; using `G_n` without this factor would double the claimed resistance.

## 固定来源

- 物理页 20。Definitions (4.1)--(4.2); Lemma 4.1 SHA-256 `eeb5895c7058765f47abbbd62b52201464e8e6caad49ff88e49efec059ef48f4`。[Spectral convergence for critical FK–Ising planar maps](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf)
