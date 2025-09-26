PY=poetry run
PORT?=8003

local-db-install:
	bash ./scripts/local/db_setup.sh

install:
	poetry install

run:
	$(PY) uvicorn app.main:app --host 0.0.0.0 --port $(PORT) --reload

test:
	$(PY) pytest -q --cov=app --cov-report=term-missing

lint:
	$(PY) python -m compileall -q app

# Auto-Metrics (manual check targets)
bench-health:
	ab -n 200 -c 20 http://127.0.0.1:8003/api/health

.PHONY: install run test lint bench-health