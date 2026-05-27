from fastapi import FastAPI
from app.api.routes.upload import router as upload 
from app.api.routes.generate import router as generate
from app.api.routes.docs import router as docs

app = FastAPI(title="AI API Doc Generator")

@app.get("/")
def read_root():
    return {"message": "API is running"}

app.include_router(upload, prefix="/api")
app.include_router(generate, prefix="/api")
app.include_router(docs, prefix="/api")



