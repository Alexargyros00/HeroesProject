# Secure Hero Missions API

FastAPI application for managing heroes and missions with JWT authentication, SQLModel, and a SQLite database by default.

## Requirements

- Python 3.12 or newer
- `uv` package manager, recommended because this project includes `uv.lock`

## Setup With uv

From the project root:

```powershell
uv sync
```

This creates or updates the local virtual environment and installs the dependencies from `pyproject.toml` and `uv.lock`.

## Environment Variables

The app works with the default settings in `config.py`, so a `.env` file is optional for local development.

Create `.env` in the project root if you want to override settings:

```env
DATABASE_URL=sqlite:///./database.db
SECRET_KEY=change-me-to-a-secure-random-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
```

The default SQLite database file is `database.db`. It is created automatically when the app starts.

## Run the App

Start the development server:

```powershell
uv run fastapi dev main.py
```

Alternative:

```powershell
uv run uvicorn main:app --reload
```

Open the API in your browser:

- API root: `http://127.0.0.1:8000/`
- Interactive docs: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Authentication Notes

Register a user through `POST /auth/register`, then log in through `POST /auth/login`.

In the Swagger UI at `http://127.0.0.1:8000/docs`, use the `Authorize` button after logging in to call protected endpoints.

For this demo app, registering the username `admin` creates an admin user.

## List of Available Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Health check |
| `POST` | `/auth/register` | Create a user |
| `POST` | `/auth/login` | Get an access token |
| `GET` | `/auth/me` | Get the current authenticated user |
| `GET` | `/heroes` | List heroes |
| `POST` | `/heroes` | Create a hero, requires authentication |
| `GET` | `/heroes/{hero_id}` | Get a hero by ID |
| `PATCH` | `/heroes/{hero_id}` | Update a hero, requires authentication |
| `DELETE` | `/heroes/{hero_id}` | Delete a hero, requires admin authentication |
| `GET` | `/missions` | List missions |
| `POST` | `/missions` | Create a mission, requires authentication |
| `GET` | `/missions/{mission_id}` | Get a mission by ID |
| `PATCH` | `/missions/{mission_id}` | Update a mission, requires authentication |
| `DELETE` | `/missions/{mission_id}` | Delete a mission, requires admin authentication |
