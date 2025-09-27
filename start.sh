#!/usr/bin/env sh
set -e

# подождём БД на случай долгого старта
python - <<'PY'
import os, time
import psycopg2
from urllib.parse import urlparse

url = os.environ["DATABASE_URL"].replace("+psycopg2","")
p = urlparse(url)
dsn = f"dbname={p.path.lstrip('/')} user={p.username} password={p.password} host={p.hostname} port={p.port}"
for i in range(30):
    try:
        psycopg2.connect(dsn).close()
        break
    except Exception as e:
        time.sleep(1)
else:
    raise SystemExit("DB is not ready")
PY

# создаём таблицы и сидим данные (idempotent)
python -m seed.create_db

# запускаем gunicorn
exec gunicorn -w 2 -k gthread -b 0.0.0.0:5000 app:app
