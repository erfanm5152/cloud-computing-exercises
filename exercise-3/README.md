# Graph processing with PySpark

The [notebook](spark-hw%20%282%29.ipynb) brings together the PageRank and shortest-path exercises. The [Python shortest-path example](dijkstra.py) first emits weighted edges in the mapper, then builds the adjacency structure in the reducer. Dijkstra starts from A and returns the minimum distance to each node.

```bash
python dijkstra.py
```

```text
{'A': 0, 'B': 8, 'C': 5, 'D': 9, 'E': 7}
```

![Shortest paths for the included weighted five-node graph](../docs/dijkstra-sample.png)

Use a PySpark runtime for the notebook and [PageRank driver](page%20rank.py). Inspect the notebook's stages to see how adjacency and contributions are represented before each rank update.
