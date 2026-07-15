# LLM FastAPI Template

A small production-minded FastAPI template for building HTTP APIs around OpenAI-compatible LLM providers.

## Features

- FastAPI application layout with versioned routes
- Typed settings loaded from environment variables
- Async LLM service using OpenAI-compatible chat completions
- Health and chat endpoints
- Pytest test suite
- Ruff formatting/linting configuration
- Dockerfile and GitHub Actions workflow

## Project Structure

```text
app/
  api/v1/          # HTTP routes
  core/            # settings and app-level config
  schemas/         # request/response models
  services/        # LLM provider integration
tests/             # pytest tests
```

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
```

Edit `.env` and set `LLM_API_KEY`.

Run the API:

```powershell
uvicorn app.main:app --reload
```

Open:

- API docs: <http://127.0.0.1:8000/docs>
- Health check: <http://127.0.0.1:8000/health>

## Chat Request

```powershell
Invoke-RestMethod `
  -Method Post `
  -Uri http://127.0.0.1:8000/api/v1/chat `
  -ContentType "application/json" `
  -Body '{
    "messages": [
      {"role": "system", "content": "You are concise."},
      {"role": "user", "content": "Say hello from FastAPI."}
    ]
  }'
```

## Environment Variables

| Name | Description | Default |
| --- | --- | --- |
| `APP_NAME` | FastAPI application name | `LLM FastAPI` |
| `APP_ENV` | Runtime environment label | `local` |
| `DEBUG` | Enables debug behavior | `false` |
| `API_V1_PREFIX` | API v1 route prefix | `/api/v1` |
| `LLM_API_KEY` | Provider API key | required for chat |
| `LLM_BASE_URL` | OpenAI-compatible API base URL | provider default |
| `LLM_MODEL` | Chat model name | `gpt-4.1-mini` |
| `LLM_TIMEOUT_SECONDS` | LLM request timeout | `60` |

## Quality Checks

```powershell
ruff check .
ruff format --check .
pytest
```

## Docker

```powershell
docker build -t llm-fastapi .
docker run --rm -p 8000:8000 --env-file .env llm-fastapi
```

## GitHub

Initialize and push when ready:

```powershell
git init
git add .
git commit -m "Create LLM FastAPI template"
git branch -M main
git remote add origin https://github.com/<your-user>/<your-repo>.git
git push -u origin main
```
