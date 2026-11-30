# Two-endpoint Hall certificate

Source: OpenAI, *The hypercube Ramsey number has linear order*, SHA-256
`7d4b26e897038267bcc6b7a409d803c33fbd8b3d4310d30ebe6bda6a883b1226`,
physical pp. 164--165, Lemma 18.6.

For a finite palette in which every row has two distinct candidate endpoints,
`check_two_endpoint_hall.py` treats the rows as a loop-free endpoint
multigraph. For two-endpoint rows, Hall's condition holds exactly when each
connected component has at most as many edges as vertices. A component with
too many edges is itself a connected Hall obstruction. A valid component is a
tree or a unicyclic multigraph. The checker assigns tree edges to their
non-root endpoints after leaf peeling, then orients the remaining unique
cycle. This also supports a two-edge parallel cycle.

```sh
python3 -B scripts/check_two_endpoint_hall.py examples/two-endpoint-hall-positive.json
python3 -B scripts/check_two_endpoint_hall.py examples/two-endpoint-hall-obstruction.json
```

The first example returns a four-row matching. The second returns the
three-row, two-endpoint connected obstruction and exits with status 1. The
check and matching construction are linear in the supplied endpoint graph.
Their deterministic order is the row and endpoint order in the input file.

The source obtains a positive probability that all of its much larger
palettes meet Hall's condition from endpoint weight estimates, geometric
averaging, and terminal/resampling comparisons. This script checks a finite
endpoint relation only. It does not establish any of those probability
bounds, patch laws, cube embedding, or the hypercube Ramsey theorem.

## 固定来源

- 物理页 164, 165。Lemma 18.6 的 endpoint multigraph、connected
  Hall-obstruction reduction 及 distinct representatives。SHA-256
  `7d4b26e897038267bcc6b7a409d803c33fbd8b3d4310d30ebe6bda6a883b1226`。
  [The hypercube Ramsey number has linear order](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf)
