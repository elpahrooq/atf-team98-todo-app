
from fastapi import FastAPI

app = FastAPI(
    title="ATF Team 98 To-Do App",
    description="A secure task management application.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "ATF Team 98 To-Do App",
        "status": "Application initialized"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
