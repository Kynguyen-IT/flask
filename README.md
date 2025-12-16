# Flask User Service

Quick steps to set up the environment, run migrations, and start the server.

## Prerequisites
- Python 3.12+ (with `python3` and `pip`)
- MySQL running with a valid database/user
- MySQL client build deps (usually present on Linux); if missing, install `libmysqlclient-dev`

## Environment setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Environment variables
Create a `.env` in the project root, for example:
```
DATABASE_URL=mysql+mysqldb://root:Root%40123456@localhost/flask_db
```
Note: if your password has special characters (e.g. `@`), URL-encode them (`@` -> `%40`).

## Database prep
1) Create the database if it does not exist:
```sql
CREATE DATABASE flask_db;
```
2) Ensure your user has privileges on this database.

## Migrations
Activate the venv before running:
```bash
flask db init      # only the first time if migrations/ doesn't exist
flask db migrate -m "Initial migration"
flask db upgrade
```

## Run server
```bash
flask run
# or specify host/port
flask run --host=0.0.0.0 --port=5000
```

## Key structure (users module)
- `app/modules/users/models.py`    : User model
- `app/modules/users/schema.py`    : Marshmallow schema
- `app/modules/users/service.py`   : ORM/service logic
- `app/modules/users/routes.py`    : REST endpoints `/api/users`

