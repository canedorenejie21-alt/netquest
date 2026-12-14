
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.routers.auth import router as auth_router

from app.database import engine

# CORS origins from env (comma-separated) or defaults for local dev
cors_origins_env = os.getenv("CORS_ORIGINS", "http://127.0.0.1:5500,http://localhost:5500,http://127.0.0.1:8765,http://localhost:8765")
cors_origins = [o.strip() for o in cors_origins_env.split(",") if o.strip()]

app = FastAPI(
    title="NetQuest API",
    description="Backend API for the NetQuest Networking Learning Simulator",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)

from app.routers.progress import router as progress_router
app.include_router(progress_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to NetQuest API!",
        "status": "running"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "application": "NetQuest"
    }


@app.get("/api/db-check")
def database_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": "Neon PostgreSQL",
            "message": "Database connection successful!"
        }

    except SQLAlchemyError as error:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection failed: {str(error)}"
        )

