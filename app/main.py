
from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routers import users, tasks

# Initialize database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ATF Team 98 To-Do App",
    description="A secure task management application.",
    version="0.1.0"
)

app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/")
def home():
    return {
        "message": "ATF Team 98 To-Do App",
        "status": "Application initialized"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
