from fastapi import FastAPI
from routes.system import router as system_router

app = FastAPI(
    title="Linux Command Executor API",
    description="Secure API that runs predefined Linux commands and returns JSON.",
    version="1.0.0"
)

app.include_router(system_router)

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}

@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Linux Command Executor API!",
        "docs": "Visit /docs for interactive API documentation",
        "endpoints": {
            "uptime": "/system/uptime",
            "disk":   "/system/disk",
            "memory": "/system/memory",
            "user":   "/system/user"
        }
    }
