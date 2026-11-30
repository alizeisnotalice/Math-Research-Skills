# Finite action, phase, and word-matrix interfaces

The three manuscripts supply a finite weighted-prefix calculation, a conditional phase criterion, and a normal form for a finite action.

| Preprint | Locally checked PDF SHA-256 | Physical page and adopted finite interface |
|---|---|---|
| *An infinite finitely presented periodic group* (23 Sep 2026) | `df870e288cb454596de6d9fce348203ca573e2c2d22d8b4c728d367fb372e7f8` | p. 22, Lemma 3.5: an explicitly supplied finite label set gives a prefix-state letter automaton whose empty-to-empty block is the chunk sum. |
| *An infinite finitely presented residually finite 2-group* (5 Oct 2026) | `756b9ed247d6d50a90e8d4e2bf138126847cecb25fdfa1147592863ca014de23` | p. 6, Corollary 2.4: after the source's threshold and phase maps have been supplied, incompatible endpoint phases force a zero product. |
| *Simple F∞ overgroups of groups with decidable word problem* (23 Sep 2026) | `2e99bf33c152d2e248c4feeccddfe64a8d83cb6ad61d822bcc427b60ae5e918d` | p. 15, Lemma 3.4: for an acting pair \(V\curvearrowright Z\), the stated oriented rules give nonzero forms \(s_{z_1}\cdots s_{z_a}g t_{w_1}\cdots t_{w_b}\). |

Pinned originals are respectively [periodic group](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf), [residually finite 2-group](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/residually-finite-torsion.pdf), and [simple overgroups](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simple-F-infinity-overgroups-of-groups-with-decidable-word-problem-September-23-2026/paper.pdf).

## Exact finite replay

For Lemma 3.5, use the [scalar prefix-state checker](../scripts/chunk_matrix_automaton_wave4_spectral_1.py) with finite labels and rational weights. It compares the empty-state return with an independent chunk dynamic program on every word up to the declared length. The supplied [fixture](../examples/chunk-automaton-valid-wave4-spectral-1.json) checks 81 words.

`scripts/action_monoid_normal_forms.py` accepts a complete finite group table,
an explicitly checked left permutation action on a finite point set, and a
single word over `s`, `t`, group, and zero letters.  It checks the table,
action law, associativity and inverses by exhaustive finite loops, then applies
the oriented rules exactly.  It reports either zero or one canonical tuple
`(s-list, group-label, t-list)`.  It is a replay of the supplied finite model,
not a decision procedure for an arbitrary presented group or action.

For a concrete accepted trace, run:

```bash
python3 scripts/action_monoid_normal_forms.py examples/action-monoid-normal-form-wave17.json
```

The fixture normalizes to `s=["0","0"]`, no middle group label, and an
empty `t` list.  The zero fixture checks the distinct-label rule
`t_1 s_0=0`.

The preprints' phase maps, threshold, replacement classes, generators, and
relations are not encoded by these toy inputs.  In particular, an observed
finite trace neither proves eventual vanishing, residual finiteness, torsion,
an embedding, nor type \(F_\infty\).
