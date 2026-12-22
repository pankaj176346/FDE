from fastapi import FastAPI
from employee import router as employee_router

app = FastAPI()

app.include_router(employee_router)


@app.get("/")
def root():
    return {"message": "FastAPI SQLite Connection Successful"}