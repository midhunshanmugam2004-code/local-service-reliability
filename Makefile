.PHONY: up down logs status test clean

up:
	docker compose up --build -d

down:
	docker compose down

logs:
	docker compose logs -f web

status:
	docker compose ps

test:
	python -m unittest discover -s tests -v

clean:
	docker compose down --rmi local
