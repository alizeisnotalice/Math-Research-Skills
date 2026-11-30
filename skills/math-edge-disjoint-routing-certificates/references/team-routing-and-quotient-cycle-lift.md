# 分组路由与商图环提升

OpenAI 的 *A linear cycle-and-edge decomposition of every graph*，物理页 5–8 的 Lemma 3.1 使用带标签的路径资源，物理页 24–25 的图 1 与证明给出商图环提升。原件 SHA-256 `4aa44187578ea59b64c78258eb8c5dd3601ee979a1a402ca9ed26696b30b515f`。 [固定原稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026/main.pdf)

## 路由

`mode` 取 `routing`，列出显式唯一的 `vertices`、无向简单 `edges`、正整数 `max_length` 及 `demands`。每个需求给出唯一 `id`、`team`、两个有序 `endpoints` 和可选的 `forbidden`。`routes` 将需求 ID 映到路径顶点，反向给出的路径会转换为端点输入顺序。路径长度以边计。

同一无向边在所有需求中是共享资源。内部顶点使用 \((\text{team},v)\) 资源，因此不同团队可以经过同一个内部点。若别的需求端点也须避开，把相应顶点列入当前需求的禁用集合。给定路径首先核对长度、简单性、邻接和禁用点，再查共享资源。

搜索先在给定长度内枚举每个需求的简单路径。每一步选择剩余路径最少的需求并保留与已占资源兼容的候选。每次搜索状态预算覆盖路径前缀与候选扩展。状态耗尽返回退出码 3，穷尽后无解返回 1，输入或给定证书错误返回 2。搜索时间一般随候选数增长。

```sh
python3 scripts/certify_edge_routing.py examples/routing-cross-teams.json
python3 scripts/certify_edge_routing.py examples/routing-team-conflict.json
python3 scripts/certify_edge_routing.py examples/routing-search-positive.json --search
python3 scripts/certify_edge_routing.py examples/routing-search-infeasible.json --search
```

正例的两条路径共用内部顶点 `x`，分属不同团队。换成同一团队会产生内部资源冲突。

## 商图环提升

`mode` 取 `lift`。`fibres` 将商顶点映到一或两个互异原顶点，纤维之间不交。`retained_edges` 中每条原边对应一个不同的商边。`quotient_cycles` 和可选 `quotient_single_edges` 必须恰好分割这些商边。原图中提供切换路径的 `reservoir_edges` 与保留边分开列出。

每次进出一个纤维时，进端点和出端点相同则直接通过。两个端点不同，则在 `switch_routes` 中以 `周期下标/纤维标签` 为键提供路径，下标从 0 开始。切换路径的内部避开该商环所有原代表边的端点，并在该环内两两内部点不交。全体切换路径边不交。由于不同纤维中用到的原端点互异，按商环顺序连接代表边和切换路径得到简单环。程序复查所有提升部件的边恰好为保留边与已用预留边的并。

```sh
python3 scripts/certify_edge_routing.py examples/quotient-lift-unused-twin.json
python3 scripts/certify_edge_routing.py examples/quotient-lift-forbidden-endpoint.json
```

正例中商环经过纤维 `B` 时只使用 `c`，该纤维未使用的顶点 `d` 可作另一切换路径内部点。程序返回原环 `a,d,b,c,e`，并单列未用预留边。改经原代表端点 `c` 的路径被拒绝。
