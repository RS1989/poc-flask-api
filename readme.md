# POC Flask API

A minimal example of a **Flask + SQLAlchemy + PostgreSQL** service with JWT authentication and Swagger-UI.  
The project runs in Docker and comes with pytest tests.

## 📦 Stack

- Python 3.13
- Flask 3
- SQLAlchemy 2
- PostgreSQL 16 (docker-compose)
- Flask-JWT-Extended
- Flasgger (Swagger UI)
- Pytest (tests)

## 🗂️ Project Structure

```
poc-flask-api/
├── app.py # Flask application
├── db.py # SQLAlchemy engine + SessionLocal
├── models/ # SQLAlchemy models
├── repository/ # Data access layer
├── logic/ # Business logic layer
├── seed/ # Scripts for create_db / seeding
├── tests/
│ ├── conftest.py # pytest fixtures
│ └── api/test_auth.py # API tests (Flask test client)
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── .env.docker.example

```

## ⚙️ Setup

1. Install Python 3.13 and virtualenv.
2. Copy `.env.example` to `.env` and adjust values.
3. Create a virtual environment and install dependencies:

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

## ▶️ Run Locally

```bash
# start Postgres
docker compose up -d db

# create tables & seed data
python -m seed.create_db

# run Flask (dev mode)
python app.py --port 5050

# access Swagger UI at http://localhost:5050/apidocs/
```
## ▶️ Run with Docker
Copy .env.docker.example to .env.docker and fill in real values.
```bash
docker compose up --build
```
The API will be available at http://127.0.0.1:5050

## 🔑 Using JWT in Swagger-UI

- Call /auth/login in Swagger-UI to get an access_token.
- Click Authorize (lock icon in the top right) and paste:
```Bearer <access_token>```
- Now you can call protected endpoints.

## 🧪 Run Tests

Tests use SQLite in-memory, so you don’t need to run Postgres.

```bash
pytest -v
```
or inside the API container:

```bash
docker compose exec api pytest -v
```

It checks:
- /health
- /auth/login + /auth/verify
- protection of /users
- listing users

## 📝 License
MIT License