# Northwind Flask API

A production-ready RESTful API built with Flask for the Northwind database, featuring JWT authentication, comprehensive testing, and automated CI/CD deployment to Google Cloud Platform.

## Features

- **RESTful API** with OpenAPI 3.0 documentation
- **JWT Authentication** with role-based access control (Admin, Manager, Viewer)
- **Full CRUD Operations** for Categories, Products, and Suppliers
- **Advanced Filtering, Sorting, and Pagination** on all list endpoints
- **Correlation ID Tracking** for distributed tracing
- **Comprehensive Test Coverage** (87% - unit + E2E tests)
- **Database Migrations** with Alembic
- **Structured JSON Logging** with correlation IDs
- **Health Check Endpoints** (liveness and readiness probes)
- **Automated Smoke Tests** for API validation

## Tech Stack

- **Framework**: Flask 3.0, flask-smorest (OpenAPI)
- **Database**: PostgreSQL 15+ with SQLAlchemy 2.0
- **Authentication**: Flask-JWT-Extended
- **Testing**: pytest with coverage reporting
- **Code Quality**: Black, Flake8, isort, mypy, Bandit
- **Deployment**: Docker, GCP Cloud Run, GitHub Actions

## Prerequisites

- Python 3.11+
- PostgreSQL (running in Docker container `pgsql-infra`)
- Docker (optional, for containerized deployment)
- VS Code with REST Client extension (for testing)

## Quick Start

### 1. Clone and Setup

```bash
git clone <repository-url>
cd nw-api-flask

python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements-dev.txt
```

### 2. Environment Configuration

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
DATABASE_URL=postgresql://postgres:YourStrong%40Passw0rd@localhost:5432/northwind
JWT_SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```


### 3. Database Setup

Start the PostgreSQL container:

```bash
docker start pgsql-infra
```

Run migrations and seed data:

```bash
make db-upgrade
python migrations/seed_data.py
```

### 4. Run the Application

```bash
make run
```

The API will be available at `http://localhost:5000`

- OpenAPI Documentation: `http://localhost:5000/api/docs`
- Health Check: `http://localhost:5000/healthz/ready`



**Pagination Response Format:**

All list endpoints return a paginated envelope:

```json
{
 "page": 1,
 "per_page": 20,
 "total": 77,
 "pages": 4,
 "data": [
  {
   "id": 1,
   "name": "Beverages",
   "description": "Soft drinks, coffees, teas, beers, and ales"
  }
 ]
}
```


## Test Users

The seed data creates three test users:

| Email | Password | Role | Permissions |
|-------|----------|------|-------------|
| <admin@northwind.com> | Admin123! | Admin | Full access (CRUD all resources) |
| <manager@northwind.com> | Manager123! | Manager | Read all, Update Categories/Products/Suppliers |
| <viewer@northwind.com> | Viewer123! | Viewer | Read-only access |

## Testing with REST Client

Open `local-test.http` in VS Code with the REST Client extension installed. The file contains pre-configured requests for all endpoints with different user roles.



## Development

### Running Tests

```bash
# Run all tests
make test

# Run with coverage report (87% coverage)
make test-cov

# Run smoke tests (requires running API)
make smoke-test

# Run specific test file
pytest tests/unit/test_auth.py

# Run specific test
pytest tests/unit/test_auth.py::test_login_success
```

### Code Quality

The project enforces code quality standards:

```bash
# Format code
make format

# Run linters
make lint

# Pre-commit hooks (run automatically on git commit)
pre-commit install
```

## Database Migrations

### Create a New Migration

```bash
make db-migrate msg="Add new field to product"
```

### Apply Migrations

```bash
make db-upgrade
```

### Rollback Migration

```bash
make db-downgrade
```

## Docker Deployment

### Build Image

```bash
make docker-build
```

### Run with Docker Compose

```bash
make docker-up
```

The API will be available at `http://localhost:8080`

### Stop Services

```bash
make docker-down
```


### Database Schema

- **users**: Authentication and authorization
- **categories**: Product categories
- **suppliers**: Product suppliers
- **products**: Products with FK to categories and suppliers

All tables include:
- `id`: Primary key
- `created_at`: Timestamp
- `updated_at`: Timestamp

## Troubleshooting

### Database Connection Issues

**Issue**: `psycopg2.OperationalError: connection refused`

**Solution**: Ensure PostgreSQL container is running:
```bash
docker ps | grep pgsql-infra
docker start pgsql-infra
```

### JWT Token Errors

**Issue**: `401 Unauthorized` or token expired

**Solution**: Get a fresh token via `/api/v1/auth/login`

### Migration Conflicts

**Issue**: Alembic detects existing tables

**Solution**: 
```bash
# Drop all tables and recreate
alembic downgrade base
alembic upgrade head
python migrations/seed_data.py
```

### Import Errors

**Issue**: `ModuleNotFoundError`

**Solution**: Ensure virtual environment is activated and dependencies installed:
```bash
source venv/bin/activate
pip install -r requirements-dev.txt
```

### Test Failures


**Solution**: Use a separate test database:

```env
# .env
FLASK_ENV=testing
DATABASE_URL=postgresql://postgres:YourStrong%40Passw0rd@localhost:5432/northwind_test
```


## Security

- JWT tokens with expiry (1 hour access, 30 days refresh)
- Password hashing with bcrypt
- Role-based access control


### Health Checks

- `/healthz/live`: Returns 200 if application is running
- `/healthz/ready`: Returns 200 if database connection is healthy



## Contributing

1. Create a feature branch
2. Make changes
3. Run tests: `make test`
4. Run linters: `make lint`
5. Format code: `make format`
6. Commit with meaningful message
7. Push and create pull request

## License

MIT License
