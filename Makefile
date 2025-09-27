.PHONY: install run test lint bench-health

PY=poetry run
PORT?=8003



local-db-install:
	bash ./scripts/local/db_setup.sh

local-db-python-log:
	python -c "from app.core.config import get_settings; print(get_settings().POSTGRES_URL)"


run:
	$(PY) uvicorn app.main:app --host 0.0.0.0 --port $(PORT) --reload

test-health:
	$(PY) pytest tests/unit/test_health.py -v

test-test_metrics_router:
	$(PY) pytest tests/unit/test_metrics_router.py -v

test-test_tenants_router:
	$(PY) pytest tests/unit/test_tenants_router.py -v

test-coverage:
	$(PY) coverage run -m pytest
	$(PY) coverage report -m

test-all:
	$(PY) pytest -v

lint:
	$(PY) python -m compileall -q app

# Auto-Metrics (manual check targets)
bench-health:
	ab -n 200 -c 20 http://127.0.0.1:8003/api/health

