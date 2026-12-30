"""Application entry point for the FastAPI employee service."""

# FastAPI application class and the employee route module.
from fastapi import FastAPI
from employee import router as employee_router

# Create the FastAPI application instance.
app = FastAPI()

# Existing API for backward compatibility
app.include_router(employee_router)

# Version 1 API
app.include_router(
    employee_router,
    prefix="/api/v1",
    tags=["API v1"]
)


# Return a basic health/status response for the root URL.
@app.get("/")
def root():
    return {"message": "FastAPI SQLite Connection Successful"}