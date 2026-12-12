# Task Tracker API

A starter REST API built with Python, FastAPI, Pydantic v2, SQLAlchemy 2, and local PostgreSQL.

## Features

- Create, list, retrieve, update, and delete tasks
- Task status: `PENDING`, `IN_PROGRESS`, `COMPLETED`
- Task priority: `LOW`, `MEDIUM`, `HIGH`
- Search by title
- Filter by status and priority
- Pagination using `skip` and `limit`
- Automatic Swagger UI (`/docs`) and ReDoc (`/redoc`)
- Database health endpoint (`/health/db`)

## Requirements

- Python 3.10+
- PostgreSQL server installed and running

## 1. Create the PostgreSQL database

Open `psql` as your PostgreSQL administrator:

```sql
CREATE USER task_user WITH PASSWORD 'your_strong_password';
CREATE DATABASE task_tracker_db OWNER task_user;
```

If the user already exists, do not run `CREATE USER` again. You can instead run:

```sql
ALTER DATABASE task_tracker_db OWNER TO task_user;
```

## 2. Create and activate a virtual environment

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Ubuntu / Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configure the database URL

Copy `.env.example` to `.env`.

Windows:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Edit `.env` and replace `change_me` with the password you assigned to `task_user`.

```env
DATABASE_URL=postgresql+psycopg://task_user:your_strong_password@localhost:5432/task_tracker_db
```

If your PostgreSQL server uses a different port, update `5432`.

## 5. Run the API

Run this command from the project root (the folder containing `app`):

```bash
python -m uvicorn app.main:app --reload
```

Open:

- API root: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/health
- Database health: http://127.0.0.1:8000/health/db
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

On first startup, SQLAlchemy creates the `tasks` table automatically if it does not exist. This is convenient for learning/local development. For production, use Alembic migrations.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/tasks/` | Create a task |
| GET | `/api/v1/tasks/` | List tasks |
| GET | `/api/v1/tasks/{task_id}` | Get one task |
| PATCH | `/api/v1/tasks/{task_id}` | Partially update a task |
| DELETE | `/api/v1/tasks/{task_id}` | Delete a task |

### Example create request

```json
{
  "title": "Learn FastAPI",
  "description": "Build the Task Tracker backend",
  "status": "IN_PROGRESS",
  "priority": "HIGH",
  "due_date": null
}
```

### List, search, filter, and paginate

```text
GET /api/v1/tasks/?search=FastAPI&status=IN_PROGRESS&priority=HIGH&skip=0&limit=10
```

## Troubleshooting

- `connection refused`: confirm the PostgreSQL service is running and the port is correct.
- `password authentication failed`: check the username/password in `.env`.
- `database does not exist`: create `task_tracker_db`.
- `ModuleNotFoundError`: activate the virtual environment and install `requirements.txt`.
- `pydantic_settings` missing: run `pip install pydantic-settings`.

Do not commit `.env` to Git. It contains your database credentials.
