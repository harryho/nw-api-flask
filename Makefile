.PHONY: help install install-dev venv clean lint format test test-cov run smoke-test db-migrate db-upgrade db-downgrade docker-build docker-up docker-down

help:
	@echo "Available commands:"
	@echo "  make install       - Install production dependencies"
	@echo "  make install-dev   - Install development dependencies"
	@echo "  make venv          - Create virtual environment"
	@echo "  make clean         - Remove generated files"
	@echo "  make lint          - Run linters (flake8, mypy, bandit)"
	@echo "  make format        - Format code (black, isort)"
	@echo "  make test          - Run tests"
	@echo "  make test-cov      - Run tests with coverage report"
	@echo "  make run           - Run development server"
	@echo "  make smoke-test    - Run smoke tests against running API"
	@echo "  make db-migrate    - Create new migration"
	@echo "  make db-upgrade    - Apply migrations"
	@echo "  make db-downgrade  - Rollback migration"
	@echo "  make docker-build  - Build Docker image"
	@echo "  make docker-up     - Start Docker containers"
	@echo "  make docker-down   - Stop Docker containers"

venv:
	python3 -m venv venv
	@echo "Virtual environment created. Activate with: source venv/bin/activate"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements-dev.txt
	pre-commit install

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	find . -type f -name '*.pyo' -delete
	find . -type f -name '*.coverage' -delete
	rm -rf .pytest_cache .mypy_cache htmlcov build dist *.egg-info

lint:
	flake8 app tests
	mypy app
	bandit -r app

format:
	black app tests
	isort app tests

test:
	pytest

test-cov:
	pytest --cov=app --cov-report=html --cov-report=term

run:
	flask run --reload

smoke-test:
	@echo "Running smoke tests..."
	@./scripts/smoke-test.sh

db-migrate:
	alembic revision --autogenerate -m "$(msg)"

db-upgrade:
	alembic upgrade head

db-downgrade:
	alembic downgrade -1

docker-build:
	docker build -t nw-api-flask .

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down
