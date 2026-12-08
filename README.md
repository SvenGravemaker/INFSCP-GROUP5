# CargoHUB API

## Requirements

- Python 3.13
- Docker Desktop with Docker Compose
- PostgreSQL 16, included in Docker Compose
- Dependencies: `pytest`, `fastapi[standard]`, `uvicorn[standard]`, `psycopg[binary]`, `pydantic`, `sqlalchemy`

No .NET SDK is required.

## Build and Run with Docker

From the repository root:

```powershell
docker compose up --build
```

The API runs at `http://localhost:8000`. Swagger is available at `http://localhost:8000/docs`.

Stop the application:

```powershell
docker compose down
```

## Run Locally

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

docker compose up db

cd src
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

## Database

PostgreSQL 16 is created by Docker Compose with:

- Host: `localhost`
- Port: `5432`
- Database: `database`
- User: `pguser`
- Password: `example`

Start PostgreSQL first. When `src/main.py` starts, `Base.metadata.create_all(engine)` automatically creates the registered SQLAlchemy tables.

There is currently no database migration or seed script. The JSON files in `data/` are not automatically inserted into PostgreSQL.

## Tests

```powershell
python -m pytest -q
```
