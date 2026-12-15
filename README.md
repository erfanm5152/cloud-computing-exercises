# Cloud Computing Exercises

Three coursework exercises from Amirkabir University of Technology, covering asynchronous processing, container deployments and graph analytics.

![Architecture of Django and RabbitMQ, the weather cache and the graph-processing exercise](docs/exercise-architecture.png)

| Exercise | What it demonstrates | Start here |
| --- | --- | --- |
| Registration and verification | Django API, object storage, a RabbitMQ queue and a background verification worker | [Exercise 1](exercise-1/) |
| Weather API with a cache | Python HTTP service, Redis, Docker Compose and Kubernetes deployment manifests | [Exercise 2](exercise-2/) |
| Graph processing | PageRank and weighted shortest paths | [Exercise 3](exercise-3/) |

## Quick sample

Run the bundled five-node shortest-path example without Spark or a cloud account.

```bash
python exercise-3/dijkstra.py
```

The reducer prints the distances `A=0, B=8, C=5, D=9, E=7`. The highlighted edges show the shortest-path tree from A. [Shortest-path sample](exercise-3/README.md)

![Weighted graph showing the shortest routes from A and the resulting distance at each node](docs/dijkstra-sample.png)
