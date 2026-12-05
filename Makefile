.PHONY: up down logs test smoke backup restore
up:
	docker compose up --build -d
down:
	docker compose down
logs:
	docker compose logs -f --tail=100
test:
	python -m pytest -q
smoke:
	python scripts/smoke.py
backup:
	mkdir -p backups
	docker compose exec -T db pg_dump -U queueforge queueforge | gzip > backups/queueforge-$$(date +%Y%m%d-%H%M%S).sql.gz
restore:
	@test -n "$(FILE)" || (echo 'Usage: make restore FILE=backups/file.sql.gz' && exit 1)
	gunzip -c $(FILE) | docker compose exec -T db psql -U queueforge queueforge
