# Spark SQL and graph processing

The [notebook](spark-hw%20%282%29.ipynb) brings together the PageRank and shortest-path exercises. The [Python shortest-path example](dijkstra.py) first emits weighted edges in the mapper, then builds the adjacency structure in the reducer. Dijkstra starts from A and returns the minimum distance to each node.

```bash
python dijkstra.py
```

```text
{'A': 0, 'B': 8, 'C': 5, 'D': 9, 'E': 7}
```

![Shortest paths for the included weighted five-node graph](../docs/dijkstra-sample.png)

Use a PySpark runtime for the notebook and [PageRank driver](page%20rank.py). Inspect the notebook's stages to see how adjacency and contributions are represented before each rank update.

## Dataset sources

| Input | Role in the exercise | Source |
| --- | --- | --- |
| `covid.csv` | Spark SQL queries group historical daily case and death counts by country, continent, and date. The notebook schema includes `dateRep`, `countryterritoryCode` and the 14-day cumulative rate field. | [ECDC historical daily worldwide case and death data](https://www.ecdc.europa.eu/en/publications-data/download-todays-data-geographic-distribution-covid-19-cases-worldwide), including its CSV export. Use the course snapshot to reproduce the archived aggregates. |
| `ecoli.txt` | Spark RDD and DataFrame transformations parse an integer count and a pattern per line. | Course-provided text file. |
| [Five-node graph](dijkstra.py) | The standalone shortest-path example uses the weighted edges defined in the Python file. | Bundled example constructed for the exercise. |
