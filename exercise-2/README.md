# Docker Compose, Redis, and Kubernetes

The Python HTTP handler reads a city from the query string, checks Redis for its cached record and calls the weather provider after a cache miss. The handler caches the returned city record with a TTL and returns the serving instance and minimum and maximum temperatures.

## Compose example

Run from `exercise-2/gam2/`. Supply `WEATHER_API_KEY` in the environment before bringing up the services.

```bash
docker compose up --build
curl 'http://localhost:5000/?city=Tehran'
```

The response fields are `pod`, `name`, `min` and `max`. The values depend on the live provider and the response stored in Redis. The supplied Compose configuration sets the TTL to five minutes. [Compose file](gam2/docker-compose.yml)

## Kubernetes variant

The manifests under [`bakhshe2/`](bakhshe2/) define the application and Redis Deployments and Services and the Redis persistent volume resources. Set the application image and storage for your cluster and provide a Secret named `weather-api` with the key `API_KEY` in the deployment namespace. The ConfigMap supplies regular application settings. The standalone container exercise lives in [`gam1/`](gam1/).
