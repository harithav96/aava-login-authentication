from fastapi import FastAPI

app = FastAPI(
    title="AAVA Authentication API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "AAVA Authentication Backend"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
