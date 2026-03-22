# Resume Analyzer

A production-ready FastAPI app structured with clean architecture and Postgres SQLAlchemy support.

## Features
- FastAPI REST API with rate limiting
- Modular structure: routers, services, utils, models, schemas, CRUD
- PostgreSQL support via SQLAlchemy
- Environment config via `.env`
- Rate limiting (2 free analyses per 24h per IP)
- Docker & docker-compose ready
- Clean architecture (layered, separation of concerns)

## Quick Start with Docker

```bash
docker-compose up
```

This starts:
- PostgreSQL database on `localhost:5432`
- FastAPI server on `localhost:8000`
- API docs on `http://localhost:8000/docs`

## Local Development

### Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Setup environment
```bash
cp .env.example .env
# Edit .env with your database credentials
```

### Run server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Docker Build

```bash
# Build image
docker build -t resume-analyzer:latest .

# Run container
docker run -p 8000:8000 \
  -e DATABASE_URL="postgresql+psycopg2://user:pass@host:5432/db" \
  resume-analyzer:latest
```

## API Endpoints

### Resume Management
- `POST /api/v1/resumes/` create resume
- `GET /api/v1/resumes/` list resumes
- `GET /api/v1/resumes/{id}` get resume
- `PUT /api/v1/resumes/{id}` update resume
- `DELETE /api/v1/resumes/{id}` delete resume

### Analysis
- `POST /api/v1/resumes/analyze` analyze PDF (2 per 24h free)
- `POST /api/v1/resumes/upload` upload PDF
- `GET /api/v1/resumes/usage` check rate limit status

### Health
- `GET /` health check
- `GET /docs` Swagger UI documentation

## Database
Set `DATABASE_URL` in `.env`:
`postgresql+psycopg2://<user>:<password>@<host>:<port>/<database>`

## Rate Limiting
- **Free tier:** 2 analyses per 24 hours per IP address
- **Status code 429:** When limit exceeded
- **Extendable:** Easy to add premium tiers

## Clean Architecture
- `app/routers`: HTTP transport layer
- `app/services`: domain business logic
- `app/crud`: data persistence
- `app/models`: database tables
- `app/schemas`: request/response DTOs
- `app/utils`: shared utilities
- `app/core`: configuration
- `app/database`: connection management
