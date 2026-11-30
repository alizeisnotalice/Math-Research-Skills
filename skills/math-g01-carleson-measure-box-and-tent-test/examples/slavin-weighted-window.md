# Weighted dyadic-window witness

Run:

```sh
python3 scripts/slavin_dyadic_window_witness.py --case balanced-9-over-8
```

The exact output certifies `Q=9/8`, every non-leaf-window `A_2` value is at
most `Q`, and the finite Carleson norm is `8/9`.  The displayed strict
comparison uses `log(9/8)>1/9`; it is a finite witness for the source
normalization, not an instance of a tent embedding theorem.

`--case reject-nonpositive` must exit 2 before an inverse weight is formed.
