from fastapi import APIRouter, UploadFile, File
import json
from app.storage.file_store import save_upload

router = APIRouter()

@router.post("/upload-swagger")
async def upload_swagger(file: UploadFile = File(...)):
    content = await file.read()
    swagger_json = json.loads(content)

    file_id = save_upload(swagger_json)

    return {
        "message": "Swagger uploaded successfully",
        "file_id": file_id
    }