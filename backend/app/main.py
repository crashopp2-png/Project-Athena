from fastapi import FastAPI

app = FastAPI(
    title="Project Athena API",
    description="AI Support Engineer Backend",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "project": "Project Athena",
        "version": "0.1.0",
        "status": "Running 🚀",
        "message": "Welcome to Project Athena"
    }