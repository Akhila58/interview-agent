# Interview Agent Backend

This repository contains a simple FastAPI service to handle user signup (and basic login) backed by a PostgreSQL database running in Docker.

## Prerequisites

* Python 3.10+
* Docker (Postgres container)

## Setup

1. **Install dependencies**
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt  # see `pyproject.toml` for deps
   ```

2. **Start PostgreSQL container** (already running on port 5433 in your setup):
   ```powershell
   docker run --name interview-postgres1 -e POSTGRES_USER=admin \
     -e POSTGRES_PASSWORD=admin123 -e POSTGRES_DB=interview_db -p 5433:5432 -d postgres:15
   ```

3. **Environment variable** (optional)
   ```powershell
   $env:DATABASE_URL = "postgresql://admin:admin123@localhost:5433/interview_db"
   ```
   The code defaults to the same connection string if you do not set it.

4. **Run the server**
   ```powershell
   uvicorn main:app --reload
   ```

## Project structure

The source code is organized under the `app/` package:

```
app/
├── __init__.py
├── database.py       # SQLAlchemy engine, Base, and session helper
├── security.py       # password hashing and verification
├── models/
│   └── signup_model.py  # ORM model for signup
├── schemas/
│   └── signup_schema.py # Pydantic request/response schemas
├── controllers/
│   └── signup_controller.py # business logic / CRUD helpers ("controller" layer)
└── routers/
    └── signup_router.py     # API router with signup/login endpoints
```

## API Endpoints

* `POST /signup` – create a new user.  Accepts a JSON body with `user_name`, `password` (6–72 characters), and optional `domain`.
* `POST /login` – (demonstration) validate credentials.

### Example Request

```bash
curl -X POST http://localhost:8000/signup \
  -H "Content-Type: application/json" \
  -d '{"user_name":"alice","password":"secret123"}'
```

---

The database schema mirrors the diagram provided: `signup` table with columns `user_id`, `user_name`, `password`, `domain`, and `created_at`.
