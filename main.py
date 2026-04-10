import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.router import classify_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up the application...")
    yield
    print("Shutting down the application...")


app = FastAPI(
    title="HNG INTERNSHIP TASK #1",
    description="BACKEND TASK",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(classify_router.router, prefix=settings.API_PREFIX)


@app.get("/")
async def root():
    return {
        "message": "Welcome to the HNG Internship Task #1 API!"
    }


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.PORT
    )
