from fastapi import FastAPI
from src.api.upload import UploadRouter
from src.api.query import QueryRouter

app = FastAPI()

app.include_router(UploadRouter().router, prefix="/api")
app.include_router(QueryRouter().router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Welcome to the Document QA Bot"}
