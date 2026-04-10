# 🚀 Stage 0 (Backend) API Integration & Data Processing

## 📌 Overview
This project implements a production-ready FastAPI backend service that classifies a given name using the Genderize API, processes the response, and returns structured, validated output.

The API follows strict validation, error handling, and performance requirements as specified in the assessment brief.

---

## 🌐 Live API
**Base URL:**
https://your-deployed-url.com

**Endpoint:**
GET /api/classify?name=<name>

---

## ⚙️ Tech Stack
- FastAPI – Backend framework
- httpx – Async HTTP client
- Uvicorn – ASGI server
- Railway / Render – Deployment platform

---

## 📥 Request

### Endpoint
GET /api/classify

### Query Parameters

| Parameter | Type   | Required | Description      |
|----------|--------|----------|------------------|
| name     | string | Yes      | Name to classify |

### Example Request
/api/classify?name=John

---

## 📤 Response Format

### ✅ Success Response
```json
{
  "status": "success",
  "data": {
    "name": "John",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-01T12:00:00Z"
  }
}