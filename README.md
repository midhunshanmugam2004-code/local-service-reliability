<<<<<<< HEAD
# local-service-reliability
A lightweight Python HTTP service demonstrating containerization with Docker, one-command deployment using Docker Compose, automated health checks, container restart policies, and unit testing. Built to demonstrate local service reliability and operational best practices without cloud dependencies.
=======
# Local Service Reliability

A tiny HTTP service packaged with Docker Compose. It demonstrates a one-command startup, an HTTP health endpoint, automatic container restart policy, and automated tests. It runs entirely on your laptop and needs no cloud account.

## Requirements

- Docker Desktop (or Docker Engine with the Compose plugin)
- Python 3.12+ only if you want to run the tests locally

## Start

```bash
docker compose up --build -d
```

Or, if you have Make installed:

```bash
make up
```

## Check that it is healthy

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{"status": "ok"}
```

The service information endpoint is:

```bash
curl http://localhost:8000/
```

Check container health and status:

```bash
docker compose ps
docker inspect --format='{{.State.Health.Status}}' local-service
```

The container health should become `healthy` after startup.

## Logs and stop

```bash
docker compose logs -f web
docker compose down
```

## Tests

Run the standard-library test suite locally:

```bash
python -m unittest discover -s tests -v
```

The tests cover the health endpoint, root endpoint, and unknown routes.

## Reliability choices

- `restart: unless-stopped` asks Docker to restart the container if its process exits unexpectedly. It does not restart a container merely because its health status becomes unhealthy.
- The Compose health check calls `/health` periodically and marks the container healthy or unhealthy.
- The application handles SIGTERM and SIGINT for orderly shutdown.
- The container runs as a non-root user.
- The application uses Python's standard library, keeping dependencies and the image simple.

## Short runbook

1. **Service unavailable:** run `docker compose ps` and `docker compose logs --tail=100 web`.
2. **Container exited:** inspect the logs, fix the underlying error, then run `docker compose up --build -d`.
3. **Container unhealthy:** run `docker inspect local-service` and check the health-check output; confirm `/health` responds inside the container.
4. **Port already in use:** stop the process using port 8000, or change the host side of the port mapping in `compose.yaml` (for example, `8001:8000`).

## One alert I'd add

Alert when the service remains unhealthy for more than two consecutive health-check intervals. This catches a service that is running as a container but cannot successfully answer its health endpoint. For a real deployment, send this signal to the team's monitoring/alerting system rather than relying on Docker status alone.

## What I'd improve next

For a larger service, I would add structured request metrics, dependency-aware readiness checks, and an integration test that starts the actual Compose stack. I kept this exercise intentionally small and dependency-free.

## Cleanup

```bash
docker compose down --rmi local
```
>>>>>>> 833d6fb (Initial commit)
