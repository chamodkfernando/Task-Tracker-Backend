from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.connection import engine
from app.database.models import Base
from app.routes.task import router as task_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Convenient for local development. Use Alembic migrations in production.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Task Tracker API",
    description="A REST API for creating, tracking, searching, and managing tasks.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(task_router)


@app.get("/", tags=["General"])
def home():
    return {"message": "Welcome to Task Tracker API", "docs": "/docs"}


@app.get("/health", tags=["General"])
def health_check():
    return {"status": "healthy"}


@app.get("/health/db", tags=["General"])
def database_health():
    from sqlalchemy import text
    from sqlalchemy.exc import SQLAlchemyError
    from fastapi import HTTPException
    from app.database.connection import engine

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"database": "connected", "status": "healthy"}
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=503, detail="Database connection failed") from exc
