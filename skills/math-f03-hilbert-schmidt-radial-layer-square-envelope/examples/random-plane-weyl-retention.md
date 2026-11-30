# Random-plane Weyl-retention: finite exact run

The following run is a local check of the Weyl relative-trace component of the
random-subspace argument:

```sh
python3 tools/random_plane_weyl_retention.py \
  --ambient-dimension 5 --plane-dimension 2 \
  --highest-weight 4,2,1 --slot-budget 9
```

Expected decisive fields are

```json
"ambient_UH_dimension": 700,
"complement_UH_minus_r_dimension": 3,
"relative_trace_factor": {"numerator": 3, "denominator": 700},
"floor_holds": true
```

The result is exact rational arithmetic.  It is not evidence that the source
tensor-sector hypotheses, its random-plane averaging, or its trace-smoothing
theorem hold for another model.
