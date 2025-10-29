# Expense Tracking Project

A small expense tracking application with a FastAPI backend and a Streamlit frontend.

## Project structure

- `backend/` - FastAPI backend and DB helper utilities
  - `server.py` - FastAPI app exposing endpoints for expenses and analytics
  - `db_helper.py` - MySQL database helper (uses `mysql-connector-python`)
  - `logging_setup.py` - Basic logging setup

- `frontend/` - Streamlit UIs
  - `app.py`, `add_update_ui.py`, `analystics_ui.py`, `monthy_analysics.py`

- `test/` - tests (pytest)

## Requirements

Runtime dependencies are listed in `requirements.txt`.

## Setup (Windows / CMD)

1. Create and activate a virtual environment (recommended):

```cmd
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```cmd
pip install -r requirements.txt
```

3. Backend

The backend is a FastAPI app located at `backend/server.py`. Run it with uvicorn from the project root:

```cmd
uvicorn backend.server:app --reload
```

By default, uvicorn serves on http://127.0.0.1:8000. You can access the automatic OpenAPI docs at http://127.0.0.1:8000/docs

4. Frontend

The frontend uses Streamlit. Launch any frontend file (for example, the main `app.py`):

```cmd
streamlit run frontend/app.py
```

The Streamlit app will open in your browser (typically http://localhost:8501).

## Database

`backend/db_helper.py` uses MySQL (`mysql-connector-python`) and expects a MySQL server running with a database named `expense_manager` and a table `expenses`. Connection details are currently hard-coded in `db_helper.py`:

- host: `localhost`
- user: `root`
- password: `Mysql27@2002`
- database: `expense_manager`

Adjust these values or move them to environment variables for production.

## Tests

Run tests from project root:

```cmd
pytest -q
```

## Notes & Next steps

- Consider moving DB credentials to environment variables or a config file.
- Add a simple `docker-compose` for MySQL to make local setup easier.
- Add CI workflow to run tests.

If you want, I can also generate a `dev-requirements.txt` with testing and linting tools (e.g., `pytest`, `black`, `flake8`).
