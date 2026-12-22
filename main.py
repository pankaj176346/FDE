"""Application entry point for the FastAPI employee service."""

# FastAPI application class and the employee route module.
from fastapi import FastAPI
from employee import router as employee_router

# Create the FastAPI application instance.
app = FastAPI()

# Register all employee routes with the application.
app.include_router(employee_router)


# Return a basic health/status response for the root URL.
@app.get("/")
def root():
    return {"message": "FastAPI SQLite Connection Successful"}