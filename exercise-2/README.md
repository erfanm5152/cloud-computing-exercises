# Docker Compose, Redis, and Kubernetes

The Python HTTP handler reads a city from the query string, checks Redis for its cached record and calls the weather provider after a cache miss. The handler caches the returned city record with a TTL and returns the serving instance and minimum and maximum temperatures.

## Compose example

Run from `exercise-2/gam2/`. Supply `WEATHER_API_KEY` in the environment before bringing up the services.

```bash
docker compose up --build
curl 'http://localhost:5000/?city=Tehran'
```

The response fields are `pod`, `name`, `min` and `max`. Try the same spelling of a city twice. The first request after an empty or expired cache entry calls the provider and saves the returned record. With the default Compose configuration, the second request within five minutes returns that saved JSON, including the hostname of the application instance that populated the entry. The `count` key increments for both requests. [HTTP handler](gam2/main.py) · [Compose file](gam2/docker-compose.yml)

```mermaid
sequenceDiagram
    participant Client
    participant App as HTTP service
    participant Cache as Redis
    participant Weather as Weather API
    Client->>App: First GET for a city
    App->>Cache: Look up city
    Cache-->>App: Cache miss
    App->>Weather: Request observations
    Weather-->>App: Return temperatures
    App->>Cache: Store record for five minutes
    App-->>Client: Return record
    Client->>App: Repeat GET before expiration
    App->>Cache: Look up same city
    Cache-->>App: Cached record
    App-->>Client: Return cached record
```

## Kubernetes variant

The manifests under [`bakhshe2/`](bakhshe2/) define the application and Redis Deployments and Services and the Redis persistent volume resources. Set the application image and storage for your cluster and provide a Secret named `weather-api` with the key `API_KEY` in the deployment namespace. The ConfigMap supplies regular application settings. The standalone container exercise lives in [`gam1/`](gam1/).
