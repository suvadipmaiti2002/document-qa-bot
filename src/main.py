from fastapi import FastAPI
from src.api.upload import router as upload_router
from src.api.query import router as query_router

app = FastAPI()

app.include_router(upload_router, prefix="/api")
app.include_router(query_router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Document QA Bot"}