# Name classification API

REST API that classifies a given name using the [Genderize](https://genderize.io/) service and returns a normalized JSON payload (gender, probability, sample size, confidence flag, and a server-generated timestamp).

*Built for the HNG Backend **Stage 0** exercise; this README documents the service itself, not the assignment brief.*

---

## Base URL & versioning

| | |
|--|--|
| **Production** | `https://<your-project>.vercel.app` — replace with your Vercel deployment URL |
| **OpenAPI** | `GET /docs` and `GET /redoc` on the same host |

**Hosting:** [Vercel](https://vercel.com/)

---

## `GET /api/classify`

Predicts likely gender for a single name.

### Query parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `name` | string | Yes | Name to classify. Must be non-empty after trimming. |

### Success `200 OK`

```json
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-11T12:00:00.000000Z"
  }
}
```

| Field | Description |
|-------|-------------|
| `name` | Echo of the submitted name. |
| `gender` | Value from Genderize (`male`, `female`, or absent in error paths). |
| `probability` | Genderize probability in `[0, 1]`. |
| `sample_size` | Genderize `count` (number of rows used for the estimate). |
| `is_confident` | `true` only if `probability >= 0.7` **and** `sample_size >= 100`; otherwise `false`. |
| `processed_at` | UTC timestamp when this response was built, ISO 8601 with `Z`. |

### Error responses

Errors use a single envelope:

```json
{
  "status": "error",
  "message": "Human-readable explanation"
}
```

| HTTP | When |
|------|------|
| `400` | Missing or empty `name`; or Genderize returned no usable prediction (`gender` null or `count` 0). |
| `422` | `name` is not a string (defensive; normal clients send a string query). |
| `502` | Genderize returned non-success HTTP, or the upstream request failed (network, timeout, etc.). |
| `500` | Unexpected server error. |

Example messages you may see: `Missing or empty name parameter`, `No prediction available for the provided name`, `External API error`, `Failed to connect to external API`, `Internal server error`.

### CORS

The API sends CORS headers based on **`ALLOWED_ORIGINS`**. Use a comma-separated list of origins, or `*` to allow any origin (typical for a public JSON API consumed from browsers).

---

## Other routes

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Short welcome JSON. |

---

## Run locally

**Stack:** Python 3.13+, FastAPI, Uvicorn, httpx, pydantic-settings.

```bash
cp .env.example .env
# Set API_PREFIX=/api, PORT=8000, ALLOWED_ORIGINS as needed

uv sync
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

Interactive docs: `http://localhost:8000/docs`.

### Environment variables

| Variable | Required (local) | Description |
|----------|------------------|-------------|
| `API_PREFIX` | Yes | Path prefix for mounted routes (e.g. `/api` → `/api/classify`). |
| `PORT` | Yes | Port for local Uvicorn (ignored by Vercel; the platform sets the listen port). |
| `ALLOWED_ORIGINS` | No | CORS origins, comma-separated or `*`. |

---

## Repository layout

```
stage-0/
├── main.py
├── app/
│   ├── api_service.py       # Upstream call + response shaping
│   ├── core/config.py
│   └── router/classify_router.py
├── pyproject.toml
├── requirements.txt
└── .env.example
```

---

## Deploying on Vercel

1. Add the same environment variables in **Project → Settings → Environment Variables** (`API_PREFIX`, `ALLOWED_ORIGINS`, etc.).
2. Deploy; production is usually `https://<project>.vercel.app`.
3. Redeploy after changing variables so they apply to new invocations.

---

## Examples (`curl`)

```bash
BASE=https://<your-project>.vercel.app

curl -s "$BASE/api/classify?name=john"
curl -s -i "$BASE/api/classify"
curl -s -I -X OPTIONS "$BASE/api/classify" \
  -H "Origin: https://example.com" \
  -H "Access-Control-Request-Method: GET"
```
