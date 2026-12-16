# Spark SQL and graph processing

The [notebook](spark-hw%20%282%29.ipynb) brings together the PageRank and shortest-path exercises. The [Python shortest-path example](dijkstra.py) first emits weighted edges in the mapper, then builds the adjacency structure in the reducer. Dijkstra starts from A and returns the minimum distance to each node.

```bash
python dijkstra.py
```

```text
{'A': 0, 'B': 8, 'C': 5, 'D': 9, 'E': 7}
```

![Shortest paths for the included weighted five-node graph](../docs/dijkstra-sample.png)

After visiting A, the heap holds tentative distances 10 for B and 5 for C. Visiting C improves B to `5 + 3 = 8` and sets E to `5 + 2 = 7`. Visiting B eventually improves D from 13 to `8 + 1 = 9`. A stale heap entry can remain after an improvement. The implementation skips it when its stored distance is larger than the current best value.

Use a PySpark runtime for the notebook's distributed exercises. The standalone [PageRank driver](page%20rank.py) illustrates the same contribution idea using Python dictionaries. Each page divides its current rank across outgoing neighbors. The reducer scales the incoming contributions by `1 - alpha` and adds `alpha / number_of_pages`. The driver repeats until all updated ranks change by at most its configured tolerance.

## Dataset sources

| Input | Role in the exercise | Source |
| --- | --- | --- |
| `covid.csv` | Spark SQL queries group historical daily case and death counts by country, continent, and date. The notebook schema includes `dateRep`, `countryterritoryCode` and the 14-day cumulative rate field. | [ECDC historical daily worldwide case and death data](https://www.ecdc.europa.eu/en/publications-data/download-todays-data-geographic-distribution-covid-19-cases-worldwide), including its CSV export. Use the course snapshot to reproduce the archived aggregates. |
| `ecoli.txt` | Spark RDD and DataFrame transformations parse an integer count and a pattern per line. | Course-provided text file. |
| [Five-node graph](dijkstra.py) | The standalone shortest-path example uses the weighted edges defined in the Python file. | Bundled example constructed for the exercise. |
