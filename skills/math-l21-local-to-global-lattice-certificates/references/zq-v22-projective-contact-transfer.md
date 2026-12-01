# V22 projective-contact transfer

## Frozen source claim

The fixed V22 manuscript at commit `eb618fce9aac93acc9eafdafcaa6dd3ead0a3d8f`, SHA-256 `15576881d6ff053ebac0a064820486d3878b67a809837defe18e85dcbc3d7193`, lines 253–339, supplies the contact calculation. It places the five old contacts \(\infty,0,1,2401,-343/32\) in the \(z\)-coordinate and defines

\[
 z(t)=\frac{1127-1568t}{32t+77},\qquad
 t(z)=\frac{1127-77z}{1568+32z}.
\]

Thus their \(t\)-coordinate preimages under \(z(t)\) are \((-77,23,21,-75,51)/32\). Reflecting those \(t\)-contacts in zero gives ten distinct contacts. The source declares

\[
 \Gamma=\{2,3,5,7,11,13,17,19,23,37,41,2399\}.
\]

It further claims that outside \(\Gamma\), denominators and pairwise contact differences are units, so the two reflected five-point sets are disjoint modulo the prime. It defines the contact weight using \(r=(32t)^2\) and \(q=r^5/\prod_{a\in\{77,23,21,75,51\}}(r-a^2)-1\).

## Independent finite check

`scripts/check_projective_contact_transfer.py` does not adopt the source's height inequality or any global Diophantine conclusion. Given an integer matrix \((\alpha,\beta;\gamma,\delta)\), rational old contacts including infinity, a declared exception-prime list, and one rational \(t=m/n\), it forms the exact primitive homogeneous contact rows

\[
 (q\alpha-p\gamma,\;q\beta-p\delta)\quad\text{for }p/q,
 \qquad (\gamma,\delta)\quad\text{for }\infty.
\]

It then verifies by exact integer division, without a factor-search cap, that every prime factor of the Möbius determinant, every raw-row content, and every nonzero pairwise row determinant is among the supplied exceptional primes. It rejects an actual collision, an actual supplied contact, or a remaining factor with concrete row/pair evidence. Therefore its lattice scope is exactly the stated projective separation over \(\mathbb Z_p\) for each prime outside the supplied list.

For the supplied good prime it reports the valuation of each primitive row, the affine/projective transported coordinate when that coordinate is defined, and the valuation of \(t\), including negative valuations. A positive odd primitive-row valuation is a contact flag, not a statement about any radical or global height bound. With `v22_contact_weight: true`, it additionally evaluates the displayed rational \(q\) exactly away from its actual poles.

## Replays

Run from this skill directory:

```bash
python3 -B scripts/check_projective_contact_transfer.py examples/zq-v22-projective-contact-zero.json
python3 -B scripts/check_projective_contact_transfer.py examples/zq-v22-projective-contact-quarter.json
python3 -B scripts/check_projective_contact_transfer.py examples/zq-v22-projective-contact-odd.json
python3 -B scripts/check_projective_contact_transfer.py examples/zq-v22-projective-contact-negative-valuation.json
```

The first two are noncontact checks at \(t=0\) and \(t=1/4\). The third has exactly a visible positive odd row valuation at \(p=73\). The fourth has \(v_{73}(t)=-1\) and no contact row divisible by 73, matching the source's local negative-valuation observation for this concrete setup.
